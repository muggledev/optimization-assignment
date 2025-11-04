from flask import request, jsonify
from db import db
from models.product_category_xref import ProductCategoryXref

def create_product_category(product_id, category_id):
    existing = db.session.query(ProductCategoryXref).filter_by(
        product_id=product_id,
        category_id=category_id
    ).first()

    if existing:
        return jsonify({"message": "Association already exists"}), 400

    association = ProductCategoryXref(product_id=product_id, category_id=category_id)
    db.session.add(association)
    db.session.commit()

    return jsonify({"message": "Association created"}), 201


def delete_product_category(product_id, category_id):
    association = db.session.query(ProductCategoryXref).filter_by(
        product_id=product_id,
        category_id=category_id
    ).first()

    if association:
        db.session.delete(association)
        db.session.commit()
        return jsonify({"message": "Association deleted"}), 200

    return jsonify({"message": "Association not found"}), 404
