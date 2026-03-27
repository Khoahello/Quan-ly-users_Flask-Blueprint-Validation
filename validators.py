import re

def validate_user_data(data, is_update=False):
    if not data:
        return "Dữ liệu không hợp lệ hoặc trống!"

    if not is_update:
        if 'name' not in data or 'email' not in data:
            return "Dữ liệu không hợp lệ, cần có name và email!"

    if 'name' in data:
        name = str(data['name']).strip()
        if not name:
            return "Tên không được để trống!"

    if 'email' in data:
        email = str(data['email']).strip()
        if not email:
            return "Email không được để trống!"
        
        pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        if not re.match(pattern, email):
            return "Định dạng email không hợp lệ!"

    return None
