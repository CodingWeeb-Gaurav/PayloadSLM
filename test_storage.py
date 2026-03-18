# test_storage.py

from storage import FieldStorage
from config import APIS

api = "Create Order"

storage = FieldStorage(APIS[api])

print("Missing:", storage.get_missing_fields())

print(storage.update_field("email", "test@gmail.com"))
print(storage.update_field("phone", "1234567890"))

print("Data:", storage.get_data())
print("Missing:", storage.get_missing_fields())