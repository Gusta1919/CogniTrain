import json
import os

def is_password_valid(password: str) -> bool:
    '''Check if a password is valid.'''
    if len(password) < 8:
        return False

    upper_case = 0
    lower_case = 0
    digits = 0
    special_chars = 0

    for char in password:
        if char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/":
            special_chars += 1
        elif char.isupper():
            upper_case += 1
        elif char.islower():
            lower_case += 1
        elif char.isdigit():
            digits += 1
    
    if upper_case == 0 or lower_case == 0 or digits == 0 or special_chars == 0:
        return False
        
    project_root = os.path.dirname(os.path.dirname(__file__))
    json_file_path = os.path.join(project_root, 'data', 'weekpassdata.json')

    with open(json_file_path, 'r') as file:
        weak_passwords = json.load(file)

        for item in weak_passwords:
            if password == str(item["password"]):
                return False

    return True