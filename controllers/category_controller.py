from flask import jsonify, request
from db import db
from models.category import Categories, category_schema, categories_schema
from util.reflection import populate_object


# CREATE
def create_category():
    post_data = request.form if request.form else request.get_json()

    if not post_data or not post_data.get("category_name"):
        return jsonify({"message": "Missing required field: category_name"}), 400

    existing = db.session.query(Categories).filter(
        Categories.category_name == post_data.get("category_name")
    ).first()

    if existing:
        return jsonify({"message": "Category already exists"}), 409

    new_category = Categories(
        category_name=post_data.get("category_name"),
        description=post_data.get("description")
    )

    db.session.add(new_category)
    db.session.commit()

    return jsonify({
        "message": "Category created successfully",
        "results": category_schema.dump(new_category)
    }), 201


# READ ALL
def get_all_categories():
    categories = db.session.query(Categories).all()
    return jsonify({
        "message": "Categories retrieved successfully",
        "results": categories_schema.dump(categories)
    }), 200


# READ ONE
def get_category_by_id(category_id):
    category = db.session.query(Categories).filter(Categories.category_id == category_id).first()
    if not category:
        return jsonify({"message": "Category not found"}), 404
    return jsonify({
        "message": "Category retrieved successfully",
        "results": category_schema.dump(category)
    }), 200


# UPDATE
def update_category_by_id(category_id):
    category = db.session.query(Categories).filter(Categories.category_id == category_id).first()
    post_data = request.form if request.form else request.get_json()

    if not category:
        return jsonify({"message": "Category not found"}), 404

    populate_object(category, post_data)
    db.session.commit()

    return jsonify({
        "message": "Category updated successfully",
        "results": category_schema.dump(category)
    }), 200


# DELETE
def delete_category_by_id(category_id):
    category = db.session.query(Categories).filter(Categories.category_id == category_id).first()
    if not category:
        return jsonify({"message": "Category not found"}), 404

    db.session.delete(category)
    db.session.commit()

    return jsonify({"message": "Category deleted successfully"}), 200
