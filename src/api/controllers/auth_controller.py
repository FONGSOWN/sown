from flask import Blueprint, jsonify

dentist_bp = Blueprint('dentist', __name__)

@dentist_bp.route('/dentists', methods=['GET'])
def get_dentists():
    """
    Lấy danh sách các nha sĩ
    ---
    tags:
      - Dentist & Appointment
    responses:
      200:
        description: Trả về danh sách nha sĩ
    """
    return jsonify({"message": "Danh sách nha sĩ"}), 200

@dentist_bp.route('/dentists/<int:dentist_id>/availability', methods=['POST'])
def check_availability(dentist_id):
    """
    Kiểm tra lịch rảnh của nha sĩ
    ---
    tags:
      - Dentist & Appointment
    responses:
      200:
        description: Trả về lịch rảnh của nha sĩ
    """
    return jsonify({"message": "Lịch rảnh của nha sĩ"}), 200

@dentist_bp.route('/appointments', methods=['POST'])
def create_appointment():
    """
    Đặt lịch hẹn
    ---
    tags:
      - Dentist & Appointment
    responses:
      201:
        description: Đặt lịch hẹn thành công
    """
    return jsonify({"message": "Đặt lịch hẹn thành công"}), 201

@dentist_bp.route('/appointments/<int:appointment_id>', methods=['PUT'])
def update_appointment(appointment_id):
    """
    Cập nhật lịch hẹn
    ---
    tags:
      - Dentist & Appointment
    responses:
      200:
        description: Cập nhật lịch hẹn thành công
    """
    return jsonify({"message": f"Cập nhật lịch hẹn {appointment_id}"}), 200

@dentist_bp.route('/appointments/<int:appointment_id>/result', methods=['PUT'])
def update_result(appointment_id):
    """
    Cập nhật kết quả khám
    ---
    tags:
      - Dentist & Appointment
    responses:
      200:
        description: Cập nhật kết quả khám thành công
    """
    return jsonify({"message": f"Cập nhật kết quả khám cho lịch hẹn {appointment_id}"}), 200