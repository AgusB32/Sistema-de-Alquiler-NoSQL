from flask import Flask, jsonify, request, render_template
from redis import Redis

app = Flask(__name__)
r = Redis(host='localhost', port=6379, decode_responses=True)

def get_chapter_status(chapter_id):
    # Verificamos si existe la clave de estado temporal
    status = r.get(f"status:{chapter_id}")
    return status if status else "available"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chapters', methods=['GET'])
def list_chapters():
    chapter_keys = r.keys("chapter:*")
    results = []
    for key in chapter_keys:
        chapter_data = r.hgetall(key)
        chapter_id = chapter_data['id']
        chapter_data['status'] = get_chapter_status(chapter_id)
        results.append(chapter_data)
    
    # Ordenar por ID numérico
    results.sort(key=lambda x: int(x['id']))
    return jsonify(results)

@app.route('/chapters/<id>/rent', methods=['POST'])
def rent_chapter(id):
    if get_chapter_status(id) != "available":
        return jsonify({"error": "Capítulo no disponible"}), 400
    
    # SETEX: Setea 'reserved' con TTL de 240 segundos (4 min)
    r.setex(f"status:{id}", 240, "reserved")
    return jsonify({"message": f"Capítulo {id} reservado por 4 minutos"})

@app.route('/chapters/<id>/confirm', methods=['POST'])
def confirm_rent(id):
    status = get_chapter_status(id)
    if status != "reserved":
        return jsonify({"error": "No hay una reserva activa para confirmar"}), 400
    
    data = request.json
    price = data.get('price')
    
    # SETEX: Setea 'rented' con TTL de 86400 segundos (24 horas)
    r.setex(f"status:{id}", 86400, "rented")
    
    # Registramos el pago en un log (Opcional: Listas de Redis)
    r.lpush("rentals:log", f"Capítulo {id} alquilado por ${price}")
    
    return jsonify({"message": f"Pago confirmado. Alquiler válido por 24hs"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)