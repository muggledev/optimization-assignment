from flask import jsonify, request
from db import db
from models.warranty import Warranties, warranty_schema, warranties_schema
from util.reflection import populate_object


# CREATE
def create_warranty():
    post_data = request.form if request.form else request.get_json()

    if not post_data or not post_data.get("warranty_name") or not post_data.get("duration_months"):
        return jsonify({"message": "Missing required fields: warranty_name, duration_months"}), 400

    existing = db.session.query(Warranties).filter(
        Warranties.warranty_name == post_data.get("warranty_name")
    ).first()

    if existing:
        return jsonify({"message": "Warranty already exists"}), 409

    new_warranty = Warranties(
        warranty_name=post_data.get("warranty_name"),
        duration_months=post_data.get("duration_months"),
        description=post_data.get("description")
    )

    db.session.add(new_warranty)
    db.session.commit()

    return jsonify({
        "message": "Warranty created successfully",
        "results": warranty_schema.dump(new_warranty)
    }), 201


# READ ALL
def get_all_warranties():
    warranties = db.session.query(Warranties).all()
    return jsonify({
        "message": "Warranties retrieved successfully",
        "results": warranties_schema.dump(warranties)
    }), 200


# READ ONE
def get_warranty_by_id(warranty_id):
    warranty = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()
    if not warranty:
        return jsonify({"message": "Warranty not found"}), 404
    return jsonify({
        "message": "Warranty retrieved successfully",
        "results": warranty_schema.dump(warranty)
    }), 200


# UPDATE
def update_warranty_by_id(warranty_id):
    warranty = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()
    post_data = request.form if request.form else request.get_json()

    if not warranty:
        return jsonify({"message": "Warranty not found"}), 404

    populate_object(warranty, post_data)
    db.session.commit()

    return jsonify({
        "message": "Warranty updated successfully",
        "results": warranty_schema.dump(warranty)
    }), 200


# DELETE
def delete_warranty_by_id(warranty_id):
    warranty = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()
    if not warranty:
        return jsonify({"message": "Warranty not found"}), 404

    db.session.delete(warranty)
    db.session.commit()

    return jsonify({"message": "Warranty deleted successfully"}), 200
