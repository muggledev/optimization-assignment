from flask import Blueprint
from controllers import category_controller

categories = Blueprint("categories", __name__)

# CREATE
@categories.route("/category", methods=["POST"])
def create_category():
    return category_controller.create_category()

# READ ALL
@categories.route("/category", methods=["GET"])
def get_all_categories():
    return category_controller.get_all_categories()

# READ BY ID
@categories.route("/category/<category_id>", methods=["GET"])
def get_category_by_id(category_id):
    return category_controller.get_category_by_id(category_id)

# UPDATE
@categories.route("/category/<category_id>", methods=["PUT"])
def update_category_by_id(category_id):
    return category_controller.update_category_by_id(category_id)

# DELETE
@categories.route("/category/<category_id>", methods=["DELETE"])
def delete_category_by_id(category_id):
    return category_controller.delete_category_by_id(category_id)
