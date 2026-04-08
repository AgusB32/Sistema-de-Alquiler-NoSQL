
from redis import Redis

r = Redis(host='localhost', port=6379, decode_responses=True)

chapters = [
    # Temporada 1
    (1, 1, "El mandaloriano"), (2, 1, "El niño"), (3, 1, "El pecado"), (4, 1, "Santuario"),
    (5, 1, "El pistolero"), (6, 1, "El prisionero"), (7, 1, "El ajuste de cuentas"), (8, 1, "Redención"),
    # Temporada 2
    (9, 2, "El mariscal"), (10, 2, "La pasajera"), (11, 2, "La heredera"), (12, 2, "El asedio"),
    (13, 2, "La Jedi"), (14, 2, "La tragedia"), (15, 2, "El creyente"), (16, 2, "El rescate"),
    # Temporada 3
    (17, 3, "El apóstata"), (18, 3, "Las minas de Mandalore"), (19, 3, "El converso"), (20, 3, "El huérfano"),
    (21, 3, "El pirata"), (22, 3, "Pistoleros a sueldo"), (23, 3, "Los espías"), (24, 3, "El regreso")
]

def init_db():
    r.flushdb() # Limpiar base para pruebas
    for id, season, title in chapters:
        r.hset(f"chapter:{id}", mapping={
            "id": id,
            "season": season,
            "title": title
        })
    print("Base de datos inicializada con éxito.")

if __name__ == "__main__":
    init_db()