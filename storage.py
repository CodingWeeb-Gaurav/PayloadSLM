# storage.py

from config import FIELDS
from validator import validate_field


class FieldStorage:

    def __init__(self, required_fields):

        self.required_fields = required_fields
        self.data = {field: None for field in required_fields}

        self.logs = []

    def update_field(self, field, value):

        if field not in self.required_fields:
            return False, "Field not required"

        if value is None:
            return False, "Empty value"

        field_config = FIELDS[field]

        # convert numbers
        if field_config.get("type") == "number":
            try:
                value = float(value)
            except ValueError:
                return False, "Invalid number"

        is_valid = validate_field(field, value, field_config)

        if not is_valid:
            self.logs.append(f"Validation failed for {field}: {value}")
            return False, "Validation failed"

        self.data[field] = value

        self.logs.append(f"Field updated: {field} = {value}")

        return True, "Updated"

    def get_missing_fields(self):

        return [f for f, v in self.data.items() if v is None]

    def is_complete(self):

        return all(v is not None for v in self.data.values())

    def get_data(self):

        return self.data

    def get_logs(self):

        return self.logs