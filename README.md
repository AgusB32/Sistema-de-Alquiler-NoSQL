# MandoRent: Sistema de Alquiler NoSQL 🌌

Este proyecto consiste en un sistema de gestión de alquiler de capítulos de la serie *The Mandalorian*, desarrollado para la materia **Bases de Datos NoSQL** de la **Licenciatura en Sistemas de Información** (**UADER - FCYT**).

## 📋 Requerimientos de la Práctica
El sistema cumple con los siguientes puntos solicitados en la **Práctica #2**:
* **Listado de capítulos**: Una ruta que genera la lista de capítulos indicando si están disponibles, alquilados o reservados.
* **Lógica de Reserva**: Al alquilar un capítulo, este queda reservado por un tiempo de **4 minutos**.
* **Expiración Automática**: De no confirmarse el pago en el tiempo estipulado, el capítulo vuelve a estar disponible automáticamente.
* **Confirmación de Pago**: Una ruta que recibe el número de capítulo y el precio para confirmar el pago y registrar el alquiler por **24 horas**.
* **Interfaz Gráfica**: El sistema cuenta con componentes gráficos y estilos para una visualización profesional.

## 🛠️ Stack Tecnológico
* **Base de Datos**: Redis (corriendo en contenedor Docker).
* **Lenguaje**: Python con la librería `redis`.
* **Framework Web**: Flask para el manejo de rutas HTTP.
* **Frontend**: HTML5, JavaScript (Fetch API) y Bootstrap para los estilos.

## 🚀 Instrucciones de Configuración

### 1. Iniciar Redis (Docker)
Asegurarse de tener el contenedor de Redis corriendo con el puerto 6379 mapeado:
```bash
docker run -d --name redis-db -p 6379:6379 redis
```

### 2. Instalar dependencias
```bash
pip install flask redis
```

### 3. Cargar datos iniciales
Ejecutar el script de carga para registrar los capítulos de las 3 temporadas:
```bash
python seed_db.py
```

### 4. Ejecutar la aplicación
Levantar el servidor de Flask:
```bash
python app.py
```
Acceder a la interfaz en el navegador: `http://127.0.0.1:5000`

## 🧠 Lógica NoSQL Implementada
* **Hashes**: Se utilizan para almacenar la información de los capítulos (`chapter:{id}`) de forma estructurada.
* **TTL (Time To Live)**: Se utiliza el comando `SETEX` de Redis para manejar los estados temporales. Esto permite que la "inteligencia" de la expiración recaiga sobre la base de datos y no sobre el código de la aplicación.

---
*"This is the way."*