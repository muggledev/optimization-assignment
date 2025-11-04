from flask import jsonify, request
from db import db
from models.product import Products, product_schema, products_schema
from models.category import Categories
from util.reflection import populate_object

# CREATE
def create_product():
    post_data = request.form if request.form else request.get_json()

    # Create a blank product instance (using your helper)
    new_product = Products.new_product_obj()

    # Populate fields from incoming data
    populate_object(new_product, post_data)

    db.session.add(new_product)
    db.session.commit()

    return jsonify({
        "message": "Product created successfully",
        "results": product_schema.dump(new_product)
    }), 201



# READ (Get All)
def get_all_products():
    products = db.session.query(Products).all()
    return jsonify({
        "message": "Products retrieved successfully",
        "results": products_schema.dump(products)
    }), 200


# READ (Get by ID)
def get_product_by_id(product_id):
    product = db.session.query(Products).filter(Products.product_id == product_id).first()

    if not product:
        return jsonify({"message": "Product not found"}), 404

    return jsonify({
        "message": "Product retrieved successfully",
        "results": product_schema.dump(product)
    }), 200



# UPDATE

def update_product_by_id(product_id):
    product_query = db.session.query(Products).filter(Products.product_id == product_id).first()
    post_data = request.form if request.form else request.get_json()

    if product_query:
        populate_object(product_query, post_data)

        db.session.commit()
   
        return jsonify({"message": "product found", "results": product_schema.dump(product_query)}), 200
    
    return jsonify({"message": "unable to update record"}), 400

# DELETE
def delete_product_by_id(product_id):
    product = db.session.query(Products).filter(Products.product_id == product_id).first()

    if not product:
        return jsonify({"message": "Product not found"}), 404

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "Product deleted successfully"}), 200