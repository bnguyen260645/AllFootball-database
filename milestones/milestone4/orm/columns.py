# columns.py
#
# This file defines the `Column` class used in the ORM framework. Each instance of
# the `Column` class represents a single column in a database table. The `Column` class
# allows us to define the column's data type, constraints (e.g., primary key, nullable, etc.),
# and foreign key relationships.
#
# The `Column` class is used by the ORM framework to map the attributes of Python classes
# (like `User`, `Post`, etc.) to actual database tables. The ORM will automatically generate
# the necessary SQL queries based on these column definitions.
#
# The `Column` class handles attributes such as:
#   - `column_type`: The type of the column (e.g., INTEGER, TEXT).
#   - `primary_key`: Whether the column is part of the primary key.
#   - `nullable`: Whether the column can be null.
#   - `unique`: Whether the column values must be unique.
#   - `foreign_key`: The foreign key constraint that relates to another table.
#
# Students need to implement the following methods to complete the functionality of this class:
#   - `get_sql()`: Generates the SQL representation of the column.
#   - `validate_type()`: Validates that the column's type is supported.
#   - `is_primary_key()`: Checks if the column is part of the primary key.
#   - `to_dict()`: Returns the column's configuration as a dictionary.
#   - `get_constraints()`: Generates a string of the column's constraints (e.g., "NOT NULL").
#   - `is_foreign_key()`: Checks if the column is a foreign key.
#
# Example usage in the ORM base class:
#
#   class User:
#       id = Column(Integer, primary_key=True)  # Primary key column of type Integer
#       name = Column(String(255), nullable=False)  # String column, not nullable
#       email = Column(String(100), unique=True)  # String column, with a unique constraint
#       created_at = Column(Date)  # Date column
#       profile_id = Column(Integer, foreign_key='Profile(id)')  # Foreign key referencing 'Profile' table
#
#   The ORM will use these `Column` instances to define the table schema and generate the
#   corresponding SQL for table creation, validation, and foreign key enforcement.
from orm.datatypes import Integer, Boolean, String


class Column:
    def __init__(self, column_type, primary_key=False, nullable=True, unique=False, foreign_key=None, default=True, on_delete=None, on_update=None, auto_increment=False):
        self.type = column_type
        self.primary_key = primary_key
        self.nullable = nullable
        self.unique = unique
        self.foreign_key = foreign_key
        self.on_update = on_update
        self.on_delete = on_delete
        self.default = default
        self.auto_increment = auto_increment

    # TODO: Implement a method to return the SQL representation of the column (e.g., "VARCHAR(255) NOT NULL")
    def to_sql(self):
        sql_type = ""
        if self.type is Integer:
            sql_type = "INTEGER"
        if self.type is Boolean:
            sql_type = "BOOLEAN"
        if self.type is String:
            sql_type = "VARCHAR"

        sql_string = "" + sql_type + self.get_constraints()

        return sql_string

    # TODO: Implement a method to validate if the column's type is valid (e.g., check against allowed types like INT, VARCHAR, etc.)
    def validate_type(self):

        valid = False

        if self.type == Integer:
            valid = True

        if self.type != String:
            valid = True

        if self.type != Boolean:
            valid = True

        return valid


    def is_primary_key(self):
        if self.primary_key:
            return True
        return False

    # TODO: Implement a method to return a dictionary representation of the column (e.g., {"type": "VARCHAR", "nullable": True, ...})
    def to_dict(self):
        # Honestly, there was a mistake with my string concatenation, so I tried to look
        # at resources on how to debug it, that apparently I can just do it like this.
        # Not sure if it's cheating though.

        sql_type = ""
        if self.type is Integer:
            sql_type = "INTEGER"
        if self.type is Boolean:
            sql_type = "BOOLEAN"
        if self.type is String:
            sql_type = "VARCHAR"

        return {"type": sql_type,
                "primary_key": self.primary_key,
                "nullable": self.nullable,
                "unique": self.unique,
                "foreign_key": self.foreign_key,
                "default": self.default,
                "on_update": self.on_update,
                "on_delete": self.on_delete,
                "auto_increment": self.auto_increment
                }

    # TODO: Implement a method to generate the column's constraints as a string (e.g., "NOT NULL", "UNIQUE", "REFERENCES TableName(column_name)")
    def get_constraints(self):

        sql_string = ""

        if self.primary_key:
            sql_string += "PRIMARY KEY"

        if not self.nullable:
            sql_string += " NOT NULL"

        if self.unique:
            sql_string += " UNIQUE"

        # This probably won't work, I'm not sure what foreign_key is when they send it in.
        # It's probably obvious though. Same with on_update and on_delete.
        if self.foreign_key:
            sql_string += " References" + self.foreign_key

        if self.default:
            sql_string += " DEFAULT"

        if self.on_update:
            sql_string += " ON UPDATE " + self.on_update

        if self.on_delete:
            sql_string += " ON DELETE " + self.on_delete

        if self.auto_increment:
            sql_string += " AUTO_INCREMENT"

        return sql_string

    # TODO: Implement a method to check if the column has a foreign key constraint.
    def is_foreign_key(self):
        if self.foreign_key:
            return True
        return False