import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from modelobd import db,Estudiantes
from sqlalchemy import text

load_dotenv()

app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)

# Configuración DB
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'UMG')  # base de datos 

if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
    raise RuntimeError("Faltan variables de entorno en .env.")

app.config['SQLALCHEMY_DATABASE_URI'] = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

# Ruta para servir index.html
@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

# Rutas API
@app.route('/estudiantes', methods=['GET'])
def get_estudiantes():
    estudiantes = Estudiantes.query.order_by(Estudiantes.id).all()
    return jsonify([e.to_dict() for e in estudiantes])

@app.route('/estudiantes/<int:id>', methods=['GET'])
def get_estudiante(id):
    estudiante = Estudiantes.query.get_or_404(id)
    return jsonify(estudiante.to_dict())

@app.route('/estudiantes', methods=['POST'])
def add_estudiante():
    data = request.json
    if not data:
        return jsonify({"error": "Datos no enviados"}), 400

    # Buscar el primer ID disponible
    result = db.session.execute(text('SELECT id FROM "Estudiantes" ORDER BY id'))
    ids = [row[0] for row in result]
    new_id = 1
    while new_id in ids:
        new_id += 1

    nuevo = Estudiantes(
        id=new_id,
        nombre=data.get('nombre'),
        apellido=data.get('apellido'),
        edad=data.get('edad'),
        carrera=data.get('carrera'),
        carnet=data.get('carnet'),
        universidad=data.get('universidad')
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify(nuevo.to_dict()), 201

@app.route('/estudiantes/<int:id>', methods=['PUT'])
def update_estudiante(id):
    estudiante = Estudiantes.query.get_or_404(id)
    data = request.json
    if not data:
        return jsonify({"error": "Datos no enviados"}), 400

    estudiante.nombre = data.get('nombre', estudiante.nombre)
    estudiante.apellido = data.get('apellido', estudiante.apellido)
    estudiante.edad = data.get('edad', estudiante.edad)
    estudiante.carrera = data.get('carrera', estudiante.carrera)
    estudiante.carnet = data.get('carnet', estudiante.carnet)
    estudiante.universidad = data.get('universidad', estudiante.universidad)
    db.session.commit()
    return jsonify(estudiante.to_dict())

@app.route('/estudiantes/<int:id>', methods=['DELETE'])
def eliminar_estudiante(id):
    estudiante = Estudiantes.query.get(id)
    if not estudiante:
        return jsonify({"error": "Estudiante no encontrado"}), 404

    db.session.delete(estudiante)

    # Reordenar IDs
    estudiantes_a_reordenar = Estudiantes.query.filter(Estudiantes.id > id).order_by(Estudiantes.id).all()
    for e in estudiantes_a_reordenar:
        e.id -= 1

    db.session.commit()
    return jsonify({"mensaje": "Estudiante eliminado y IDs reordenados correctamente"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
