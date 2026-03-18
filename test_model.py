from config import APIS
from storage import FieldStorage
from prompts import build_system_prompt
from model import SLMModel


api = "Create Order"

fields = APIS[api]

storage = FieldStorage(fields)

model = SLMModel()

prompt = build_system_prompt(fields)

model.set_system_prompt(prompt)


while True:

    user = input("User: ")

    response = model.chat(user)

    print("Model reply:", response["reply"])

    for f,v in response["fields"].items():

        print("Updating:", f, v)

        storage.update_field(f,v)

    print("Current Storage:", storage.get_data())

    if storage.is_complete():

        print("All fields collected!")
        break