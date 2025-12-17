def create_student_table():
    return """
    CREATE TABLE students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(100),
        age INT,
        city VARCHAR(100)
    );
    """

# Function to select field types for a table
def select_field_types_to_a_table():
    user_selected_fields = {}
    most_used = [
    "INT",
    "BIGINT",
    "VARCHAR",
    "TEXT",
    "BOOLEAN",
    "DATE",
    "DATETIME",
    "TIMESTAMP",
    "DECIMAL",
    "JSON"
        ]
    while True:
        field_name = input("Enter field name (or 'done' to finish): ")
        if field_name.lower() == 'done':
            break
        print("Select data type for the field:")
        for idx, dtype in enumerate(most_used, start=1):
            print(f"{idx}. {dtype}")
        try:
            choice = int(input("Enter choice number: "))
            if 1 <= choice <= len(most_used):
                user_selected_fields[field_name] = most_used[choice - 1]
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Please enter a valid number.")
    return user_selected_fields

def create_dynamic_table():
    table_name = input("Enter table name: ")
    fields = select_field_types_to_a_table()
    field_definitions = ",\n    ".join([f"{name} {dtype}" for name, dtype in fields.items()])
    create_table_query = f"CREATE TABLE {table_name} (\n    {field_definitions}\n);"
    print("Generated SQL Query:")
    print(create_table_query)
    return create_table_query

def collect_field_data(fields):
    field_values = {}
    for field in fields:
        value = input(f"Enter value for {field}: ")
        field_values[field] = value
    return field_values

def insert_data_dynamically(table_name,fields=None):
    if fields is None:
        fields = select_field_types_to_a_table()
    field_names = list(fields.keys())
    field_values = collect_field_data(field_names)
    columns = ", ".join(field_names)
    values = ", ".join([f"'{value}'" for value in field_values.values()])
    insert_query = f"INSERT INTO {table_name} ({columns}) VALUES ({values});"
    return insert_query


def insert_students():
    return """
    INSERT INTO students (id, name, age, city) VALUES
    (1,'Alice', 21, 'New York'),
    (2,'Bob', 19, 'Los Angeles'),
    (3,'Charlie', 22, 'Chicago'),
    (4,'David', 20, 'Houston'),
    (5,'Eva', 23, 'Phoenix'),
    (6,'Frank', 18, 'Philadelphia'),
    (7,'Grace', 24, 'San Antonio'),
    (8,'Hannah', 21, 'San Diego'),
    (9,'Ian', 22, 'Dallas'),
    (10,'Rahul', 22, 'San Jose');
    """

from validators import validate_name, validate_age, InvalidNameError, InvalidAgeError

def add_name():
    while True:
        try:
            name = input("Enter name: ")
            validate_name(name)
            return name
        except InvalidNameError as e:
            print("error :",e)
        except Exception as e:
            print(" Please try again.")

def enter_age():
    while True:
        try:
            age = int(input("Enter age: "))
            validate_age(age)
            return age
        except ValueError:
            print("Invalid input. Please enter a valid age.")

def enter_city():
    while True:
        try:
            city = input("enter city name:")
            validate_name(city)
            return city
        except Exception as e:
            print("Name cannot be empty. Please try again.")

def insert_single_student_data():
    try:
        name = add_name()
        age = enter_age()
        city = enter_city()
    except Exception as e:
        print("Invalid input:", e)
        return None
    return f"INSERT INTO students (name, age, city) VALUES ('{name}', {age}, '{city}');"

def select_all_data(table_name="students"):
    return f"SELECT * FROM {table_name};"

def select_students_age_greater_than_20():
    return "SELECT * FROM students WHERE age > 20 ORDER BY name;"

def multiple_filters_quesry_consturctor(query,columns):
    condition = input("What condition do you want to add? (AND/OR): ").strip().upper()
    query += condition + " "
    print("Available columns:")
    for col in range(len(columns)):
        print(col+1, columns[col][1])
    column_choice = int(input("Select a column by number: ")) - 1
    field_name = columns[column_choice][1]
    condition = input("Enter condition (e.g., =, >, <): ")
    value = input("Enter value: ")
    query += f"{field_name} {condition} '{value}'"
    return query

def multiple_filters_query(cursor):
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    print("Available tables:")
    for table in range(len(tables)):
        print(table+1, tables[table][0])

    table_choice = int(input("Select a table by number: ")) - 1
    table_name = tables[table_choice][0]
    cursor.execute(f"PRAGMA table_info({table_name});")
    columns = cursor.fetchall()
    print("Available columns:")
    for col in range(len(columns)):
        print(col+1, columns[col][1])

    column_choice = int(input("Select a column by number: ")) - 1
    field_name = columns[column_choice][1]

    condition = input("Enter condition (e.g., =, >, <): ")
    value = input("Enter value: ")

    is_need_more_filters = input("Do you want to add more filters? (yes/no): ").strip().lower()
    query = f"SELECT * FROM {table_name} WHERE {field_name} {condition} '{value}'"
    while is_need_more_filters == 'yes':
        query = multiple_filters_quesry_consturctor(query,columns)
        is_need_more_filters = input("Do you want to add more filters? (yes/no): ").strip().lower()
        if is_need_more_filters != 'yes':
            break
    if not query.endswith(";"):
        query += ";"
    print(query)
    return query

def select_top_3_oldest_students():
    return "SELECT name AS student_name FROM students ORDER BY age DESC LIMIT 3;"

def is_even(number):
    return number % 2 == 0

def get_grade_score(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'Fail'

def format_user(name, city):
    return f"{name} from {city}"

