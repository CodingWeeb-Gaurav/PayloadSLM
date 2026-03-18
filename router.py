# router.py

from tools import update_field_tool, execute_api_tool


class ToolRouter:

    def __init__(self, storage, api_name):

        self.storage = storage
        self.api_name = api_name

    def handle_fields(self, fields):

        results = []

        for field, value in fields.items():

            result = update_field_tool(self.storage, field, value)

            results.append(result)

        return results

    def maybe_execute_api(self):

        if self.storage.is_complete():

            data = self.storage.get_data()

            return execute_api_tool(self.api_name, data)

        return None