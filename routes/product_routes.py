from flask import Blueprint, request
from controllers import product_controller

product = Blueprint('product', __name__)

# CREATE
@product.route('/product', methods=['POST'])
def create_product():
    return product_controller.create_product()

# READ ALL
@product.route('/product', methods=['GET'])
def get_all_products():
    return product_controller.get_all_products()

# READ BY ID
@product.route('/product/<product_id>', methods=['GET'])
def get_product_by_id(product_id):
    return product_controller.get_product_by_id(product_id)

# UPDATE
@product.route('/product/<product_id>', methods=['PUT'])
def update_product_by_id(product_id):
    return product_controller.update_product_by_id(product_id)

# DELETE
@product.route('/product/<product_id>', methods=['DELETE'])
def delete_product_by_id(product_id):
    return product_controller.delete_product_by_id(product_id)
