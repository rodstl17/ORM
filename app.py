from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///producto.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Product(db.Model):
    __tablename__ = "Productos"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    
    def __repr__(self):
        return f"<Product id={self.id} name={self.name} price={self.price} stock={self.stock}>"

def init_db():
    with app.app_context():
        db.create_all()
        print("Se ha creado la tabla exitosamente")

#Insercion de productos
def insert_products():
    with app.app_context():
        product1 = Product(name="Calculadora", price=185, stock=15)
        product2 = Product(name="Engrapadora", price=35, stock=30)
        product3 = Product(name="Perforadora", price=38, stock=15)

        db.session.add(product1)
        db.session.add(product2)
        db.session.add(product3)

        db.session.commit()
        print("Productos insertados")

#Consultas de productos
def query_products():
    with app.app_context():
        all = Product.query.all()

        filter = Product.query.filter(Product.id>=2).all()

        prod = Product.query.filter_by(id=1).first()

        if all:
            print(all)

#Actualizacion de productos
def update_products():
    with app.app_context():
        prod = Product.query.filter_by(id=3).first()

        if prod:
            prod.name = "Perforadora Madison"
            prod.price = 40
            prod.stock = 20

            db.session.commit()
            print("Producto actualizado")

#Eliminacion de productos
def delete_products():
    with app.app_context():
        prod = Product.query.filter_by(id=3).first()

        if prod:
            db.session.delete(prod)

            db.session.commit()
            print("Producto eliminado")

if __name__ == "__main__":
    init_db()
    insert_products()
    query_products()
    update_products()
    query_products()
    delete_products()
    query_products()
