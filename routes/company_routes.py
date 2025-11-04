from flask import Blueprint
from controllers import company_controller

company = Blueprint('company', __name__)

# CREATE
@company.route('/company', methods=['POST'])
def create_company():
    return company_controller.create_company()

# READ ALL
@company.route('/company', methods=['GET'])
def get_all_companies():
    return company_controller.get_all_companies()

# READ BY ID
@company.route('/company/<company_id>', methods=['GET'])
def get_company_by_id(company_id):
    return company_controller.get_company_by_id(company_id)

# UPDATE
@company.route('/company/<company_id>', methods=['PUT'])
def update_company_by_id(company_id):
    return company_controller.update_company_by_id(company_id)

# DELETE
@company.route('/company/<company_id>', methods=['DELETE'])
def delete_company_by_id(company_id):
    return company_controller.delete_company_by_id(company_id)
