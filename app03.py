from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///libreria.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

libro_genero = db.Table(
    'libro_genero',
    db.Column('libro_id', db.Integer, db.ForeignKey('libro.id'),primary_key=True),
    db.Column('genero_id',db.Integer,db.ForeignKey('genero.id'),primary_key=True)
)


class Autor(db.Model):
    __tablename__ = 'autor'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100), nullable=False)

    libros = db.relationship('Libro', backref='autor', cascade='all, delete',lazy=True
    )

    def __repr__(self):
        return f"Autor({self.nombre})"


class Libro(db.Model):
    __tablename__ = 'libro'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    anio = db.Column(db.Integer, nullable=False)

    autor_id = db.Column(db.Integer, db.ForeignKey('autor.id'),nullable=False)

    generos = db.relationship('Genero',secondary=libro_genero,back_populates='libros')

    def __repr__(self):
        return f"Libro({self.titulo})"


class Genero(db.Model):
    __tablename__ = 'genero'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)

    libros = db.relationship('Libro',secondary=libro_genero,back_populates='generos')

    def __repr__(self):
        return f"Genero({self.nombre})"


def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada")


def insert_data():
    with app.app_context():
        #### crear autores
        a1 = Autor(nombre="Mario Vazquez",nacionalidad="Chileno")
        a2 = Autor(nombre="Maria Fernanda",nacionalidad="Española")
        a3 = Autor(nombre="Moises Llallagua",nacionalidad="Británica")

        #### crear generos
        g1 = Genero(nombre="Drama")
        g2 = Genero(nombre="ciencia")
        g3 = Genero(nombre="historia")
        g4 = Genero(nombre="ficcion")

        ## crear libros
        l1 = Libro(titulo="un año, una eternidad",anio=1990,autor=a1)
        l2 = Libro(titulo="algebra",anio=1995,autor=a2)
        l3 = Libro(titulo="fisica 2",anio=1991,autor=a2)
        l4 = Libro(titulo="el hombre lobo",anio=2000,autor=a1)
        l5 = Libro(titulo="la primera guerra",anio=1950,autor=a3)

      ### vinculamos
        l1.generos.append(g1)
        l2.generos.extend([g2,g3])
        l3.generos.extend([g2,g3])
        l4.generos.extend([g1,g4])
        l5.generos.append(g3)
   
        db.session.add_all([a1,a2,a3,g1,g2,g3,g4,l1,l2,l3,l4,l5])
        db.session.commit()
        print("Datos insertados correctamente")

#####consultar datos
def consult():
    with app.app_context():
        print("\n autores y sus obras")
        autores = Autor.query.all()
        for autor in autores:
            print(f"\nAutor: {autor.nombre}")
            for libro in autor.libros:
                print(f" {libro.titulo}")
                
        print("\nGeneros")
        generos = Genero.query.all()
        for genero in generos:
            print(f"\nGénero: {genero.nombre}")
            for libro in genero.libros:
                print(f" {libro.titulo}")
###actualizar datos
def update():
    with app.app_context():
        libro = Libro.query.filter_by(titulo="algebra").first()
        if libro:
            libro.titulo = "calculo"
            db.session.commit()
            print("Libro actualizado correctamente")
        else:
            print("no se encuentra el libro")
###eliminar datos
def remove():
    with app.app_context():
        autor = Autor.query.filter_by(nombre="Moises Llallagua").first()
        if autor:
            db.session.delete(autor)
            db.session.commit()

            print("Autor eliminado ")
            print("libros eliminados")

if __name__ == "__main__":
    #init_db()
    #insert_data()
    #consult()
    #update()
    remove()
    
