# Khởi tạo và thu thập dữ liệu
patient_name = input("Hãy nhập tên bệnh nhân: ")
patient_id = input("Hãy nhập mã bệnh nhân: ")
body_temperature = input("Hãy nhập nhiệt độ cơ thể: ")
heart_rate = input("Hãy nhập nhịp tim bênh nhân: ")
body_weight = input("Hãy nhập cân nặng bệnh nhân: ")
phone_number = input("Hãy nhập số điện thoại: ")

# Ép kiểu dữ liệu
patient_name_type = str(patient_name)
patient_id_type = str(patient_id)
body_temperature_type = float(body_temperature)
heart_rate_type = int(heart_rate)
body_weight_type = float(body_weight)
phone_number_type = str(phone_number)

# Hiển thị
print(f"""
------------ Phiếu khám bệnh -----------
Họ và tên: {patient_name_type}
Mã bệnh nhân: {patient_id_type}
Nhiệt độ cơ thể: {body_temperature_type} độ C
Nhịp tim: {heart_rate_type} nhịp/phút
Cân nặng: {body_weight_type} kg
Số điện thoại: {phone_number_type}
----------------------------------------

 - Kiểu dữ liệu
"patient_name"    : {type(patient_name_type)}
"patient_id"      : {type(patient_id_type)}
"body_temperature": {type(body_temperature_type)}
"heart_rate"      : {type(heart_rate_type)}
"body_weight"     : {type(body_weight_type)}
"phone_number"    : {type(phone_number_type)}
""")