from flask import Blueprint
import controllers

product_category = Blueprint("product_category", __name__)

@product_category.route("/product/category/<product_id>/<category_id>", methods=["POST"])
def create_product_category(product_id, category_id):
    return controllers.product_category_controller.create_product_category(product_id, category_id)

@product_category.route("/product/category/<product_id>/<category_id>", methods=["DELETE"])
def delete_product_category(product_id, category_id):
    return controllers.product_category_controller.delete_product_category(product_id, category_id)
