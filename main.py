from itertools import product

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///D:\\ИСП.23.1А\\МДК.01.01\\Шумовы\\API\\ShumovVlad.db'
db = SQLAlchemy(app)

class Product(db.Model):
    __tablename__ =  "Product"
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    Name = db.Column(db.String(80), nullable=False)
    Product_group = db.Column(db.String(120), nullable=False)
    Price_purchase = db.Column(db.Numeric, nullable=False)
    Price_sale = db.Column(db.Numeric, nullable=False)


    def __repr__(self):
        return f'<Product {self.Name}>'



@app.route('/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    result = []
    for product in products:
        product_data = {
            'id': product.id,
            'Name': product.Name,
            'Product_group': product.Product_group,
            'Price_purchase': product.Price_purchase,
            'Price_sale': product.Price_sale
        }
        result.append(product_data)
    return jsonify(result)

@app.route('/products/<int:product_id>', methods=['GET'])
def get_product_by_id(product_id):
    product = Product.query.get_or_404(product_id)
    product_data = {
        'id': product.id,
        'Name': product.Name,
        'Product_group': product.Product_group,
        'Price_purchase': product.Price_purchase,
        'Price_sale': product.Price_sale
    }
    return jsonify(product_data)


if __name__ == '__main__':
    app.run(debug=True)


