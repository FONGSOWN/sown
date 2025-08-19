from flask import Blueprint, jsonify

clinic_bp = Blueprint('clinic', __name__)

@clinic_bp.route('/clinics', methods=['GET'])
def get_clinics():
    """
    Lấy danh sách các phòng khám
    ---
    tags:
      - Clinic & Service
    responses:
      200:
        description: Trả về danh sách phòng khám
    """
    return jsonify({"message": "Danh sách phòng khám"}), 200

# Thêm các endpoint còn lại của Clinic & Service tại đây