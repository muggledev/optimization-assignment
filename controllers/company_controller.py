from flask import jsonify, request
from db import db
from models.company import Companies, company_shcema, companies_schema
from util.reflection import populate_object



# CREATE

def create_company():
    post_data = request.form if request.form else request.get_json()

    if not post_data or not post_data.get('company_name'):
        return jsonify({"message": "Missing required field: company_name"}), 400

    existing_company = db.session.query(Companies).filter(
        Companies.company_name == post_data.get('company_name')
    ).first()

    if existing_company:
        return jsonify({"message": "Company with that name already exists"}), 409

    new_company = Companies(company_name=post_data.get('company_name'))

    db.session.add(new_company)
    db.session.commit()

    return jsonify({
        "message": "Company created successfully",
        "results": company_shcema.dump(new_company)
    }), 201



# READ (Get All)

def get_all_companies():
    companies = db.session.query(Companies).all()
    return jsonify({
        "message": "Companies retrieved successfully",
        "results": companies_schema.dump(companies)
    }), 200



# READ (Get by ID)

def get_company_by_id(company_id):
    company = db.session.query(Companies).filter(Companies.company_id == company_id).first()

    if not company:
        return jsonify({"message": "Company not found"}), 404

    return jsonify({
        "message": "Company retrieved successfully",
        "results": company_shcema.dump(company)
    }), 200



# UPDATE

def update_company_by_id(company_id):
    company = db.session.query(Companies).filter(Companies.company_id == company_id).first()
    post_data = request.form if request.form else request.get_json()

    if not company:
        return jsonify({"message": "Company not found"}), 404

    populate_object(company, post_data)
    db.session.commit()

    return jsonify({
        "message": "Company updated successfully",
        "results": company_shcema.dump(company)
    }), 200



# DELETE

def delete_company_by_id(company_id):
    company = db.session.query(Companies).filter(Companies.company_id == company_id).first()

    if not company:
        return jsonify({"message": "Company not found"}), 404

    db.session.delete(company)
    db.session.commit()

    return jsonify({"message": "Company deleted successfully"}), 200
