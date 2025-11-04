from flask import Blueprint
from controllers import warranty_controller

warranties = Blueprint("warranties", __name__)

# CREATE
@warranties.route("/warranty", methods=["POST"])
def create_warranty():
    return warranty_controller.create_warranty()

# READ ALL
@warranties.route("/warranty", methods=["GET"])
def get_all_warranties():
    return warranty_controller.get_all_warranties()

# READ BY ID
@warranties.route("/warranty/<warranty_id>", methods=["GET"])
def get_warranty_by_id(warranty_id):
    return warranty_controller.get_warranty_by_id(warranty_id)

# UPDATE
@warranties.route("/warranty/<warranty_id>", methods=["PUT"])
def update_warranty_by_id(warranty_id):
    return warranty_controller.update_warranty_by_id(warranty_id)

# DELETE
@warranties.route("/warranty/<warranty_id>", methods=["DELETE"])
def delete_warranty_by_id(warranty_id):
    return warranty_controller.delete_warranty_by_id(warranty_id)
