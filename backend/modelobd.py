from flask_sqlalchemy import SQLAlchemy

# Inicializar la instancia de SQLAlchemy
db = SQLAlchemy()

class Estudiantes(db.Model):
    __tablename__ = 'Estudiantes'  # nombre exacto de tu tabla en PostgreSQL
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    apellido = db.Column(db.String(50), nullable=False)
    edad = db.Column(db.Integer, nullable=False)
    carrera = db.Column(db.String(100), nullable=False)
    carnet = db.Column(db.String(50), nullable=False)
    universidad = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "edad": self.edad,
            "carrera": self.carrera,
            "carnet": self.carnet,
            "universidad": self.universidad
        }
