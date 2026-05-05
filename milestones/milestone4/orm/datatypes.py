# datatypes.py
#
# This file defines the data types used in the ORM framework. Each class represents
# a specific column type that can be used in the database schema. These types
# are then used by the ORM's base class to define columns in database tables.
#
# The `Column` class in the ORM will reference these data types to configure the
# column's behavior, such as validating values, determining the SQL representation,
# and enforcing constraints.
#
# For example,
#   - The `Integer` class represents an INTEGER column type in SQL.
#   - The `String` class represents a TEXT column type with an optional length constraint.
#   - The `Boolean` class represents a BOOLEAN column type.
#
# Students should implement the missing methods for each type (e.g., `get_sql`, `validate`)
# to ensure proper integration with the ORM and the generation of valid SQL queries.
#
# Example usage in the ORM base class:
#
#   class User:
#       id = Column(Integer, primary_key=True)   # An INTEGER primary key column
#       name = Column(String(255), nullable=False)  # A TEXT column with a length of 255, not nullable
#       is_active = Column(Boolean, default=True)  # A BOOLEAN column with a default value of True
#       created_at = Column(Date)  # A DATE column
#
#   This would represent a "User" table with columns: "id", "name", "is_active", and "created_at".
#   The ORM will use the data types (Integer, String, Boolean, Date) to validate values and generate
#   SQL queries when interacting with the database.

import re
from datetime import datetime

class Integer:
    def __init__(self, type="INTEGER", length=None):
        self.type = type
        self.length = length

    def validate(self, value):
        if value is None:
            return True
        if not isinstance(value, int):
            raise ValueError("Value must be an integer")

    def to_sql(self):
        if self.length:
            return f"{self.type}({self.length})"
        return self.type


class String:
    def __init__(self, type='TEXT', length=None):
        self.type = type
        self.length = length

    def validate(self, value):
        if value is None:
            return True

        if not isinstance(value, str):
            raise ValueError("Value must be a string")

        if self.length is not None:
            if not isinstance(self.length, int) or self.length <= 0:
                raise ValueError("Length must be a positive integer")

        return True

    def to_sql(self):
        if self.length:
            return f"VARCHAR({self.length})"
        return self.type


class Float:
    def __init__(self, type='FLOAT'):
        self.type = type

    # TODO: Implement a method to validate if the float type fits the allowed precision for the database (e.g., not exceeding maximum limits)
    def validate(self, value):
        if value is None:
            return True
        if not isinstance(value, float):
            raise ValueError("Value must be a float")
        return True

    # TODO: Implement a method to get the SQL representation of the float type (e.g., "REAL")
    def to_sql(self):
        self.type

class Boolean:
    def __init__(self):
        self.type = "BOOLEAN"

    # TODO: Implement a method to validate if the boolean type is correctly represented (should only allow True, False, or NULL)
    def validate(self, value):
        if value is None:
            return True
        if not isinstance(value, bool):
            raise ValueError("Value must be a boolean")
        return True

    # TODO: Implement a method to get the SQL representation of the boolean type (e.g., "BOOLEAN")
    def to_sql(self):
        return self.type

class Date:
    def __init__(self, type='DATE'):
        self.type = type

    def validate(self, value):
        if value is None:
            return True

        if not isinstance(value, str):
            raise ValueError("Date must be a string in YYYY-MM-DD format")

        # Simple format check
        try:
            datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid date format, expected YYYY-MM-DD")

        return True

    def to_sql(self):
        return self.type


class Blob:
    def __init__(self):
        self.type = "BLOB"

    # TODO: Implement a method to validate if the BLOB type is appropriately used for binary data storage
    def validate(self, value):
        if value is None:
            return True
        if not isinstance(value, bytes):
            raise ValueError("Value must be a bytes object")
        return True

    # TODO Implement a method to get the SQL representation of the BLOB type (e.g., "BLOB")
    def to_sql(self):
        return self.type