# tools.py

def update_field_tool(storage, field, value):

    success, msg = storage.update_field(field, value)

    return {
        "success": success,
        "message": msg,
        "field": field,
        "value": value
    }


def execute_api_tool(api_name, data):

    return {
        "status": "success",
        "api": api_name,
        "payload": data
    }