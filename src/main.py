# Create student table
#       students(id, name, age, city) and insert 10 rows.
#       Output: SELECT * FROM students; shows all rows.
# Filtering & sorting
#       Query students with age > 20 ordered by name.
#       Sample output:
#       Alice 21, Rahul 22
# LIMIT & aliases
#       Get top 3 oldest students with alias student_name.
from validators import validate_name, validate_age, InvalidNameError, InvalidAgeError, validate_marks

from utils import create_dynamic_table, create_student_table, insert_data_dynamically, insert_students, select_all_data, select_students_age_greater_than_20, select_top_3_oldest_students,insert_single_student_data,multiple_filters_query

def student_greeting():
    """Greet student after validating name and age to Exit enter non number for age or empty name"""
    while True:
        try:
            name = input("enter name :")
            validate_name(name)
            age = int(input("enter age :"))
            validate_age(age)
            print(f"Hello {name}, you are {age} years old, welcome to Python world!")
        except InvalidAgeError as e:
            print(e)
        except InvalidNameError as f:
            print(f)
        except Exception as e:
            print("error :" ,e)
            return None


def Simple_calculator():
    "to exit from calculator enter 5 from menu or non number input"
    temp=None
    pre_cmd = None
    while True:
        try:
            if temp is None:
                temp=int(input(">>> enter a number to start calculation :"))
            else:
                if pre_cmd==1:
                    print(f"{temp} +")
                    num=int(input(">>> enter a number to start calculation :"))
                    temp = temp + num
                if pre_cmd==2:
                    print(f"{temp} - ")
                    num=int(input(">>> enter a number to start calculation :"))
                    temp = temp - num
                if pre_cmd==3:
                    print(f"{temp} * ")
                    num=int(input(">>> enter a number to start calculation :"))
                    temp = temp * num
                if pre_cmd==4:
                    print(f"{temp} / ")
                    num=int(input(">>> enter a number to start calculation :"))
                    temp = temp / num
        except:
            print("Enter number only!")
            continue
        
        print("** Simple Calculator Menu ** \n\t 1.add \n\t2.sub \n\t 3.mul \n\t4.div \n\t 5.exit \n choose one option from above")
        try:
            if not temp is None:
                print(">>> Result :",temp)
            cmd = int(input("chose one from above to start calculation :"))
        except ValueError as e:
            print('Invalid input entered !')
            return None
        if cmd==1:
            pre_cmd = 1
            
        elif cmd==2:
            pre_cmd = 2
        elif cmd==3:
            pre_cmd = 3
        elif cmd==4:
            pre_cmd = 4
        elif cmd==5:
            break
        else:
            print("Invalid Input Entered !")
            return temp
# Simple_calculator()
    
def List_dict_playground():
    temp_list = []
    while True:
        print("** Main menu ** \t \n 1.add marks \t\n 2.calculate \t\n 3.reset data \t\n 4.exit \n choose option from above")
        try:
            cmd = int(input(">>>"))
        except:
            print('Invalid Input entered')
            continue
        if cmd==1:
            if len(temp_list) : print("marks Data",temp_list)
            try:
                ele = int(input(">>> enter marks to add to data : "))
                validate_marks(ele)
            except ValueError as e:
                print("error : ",e)
                continue
            temp_list.append(ele)
        elif cmd==2:
            if len(temp_list) : print("marks Data",temp_list)
            print({'avg': sum(temp_list)/len(temp_list), 'max': max(temp_list), 'min': min(temp_list)})
        elif cmd == 3:
            temp_list=[]
        elif cmd==4:
            return None
        else:
            print("Ivalid Input :")
# List_dict_playground()


import sqlite3
def student_data_handle_in_db():
    "cereate student table and insert data ,sorting and filtering"
    conn = sqlite3.connect("sql/student.db")
    cursor = conn.cursor()
    while True:
        print("** Student Data Menu ** \n\t 1.Create Student Table (static) \n\t 11.Create Dynamic Table \n\t 2.Insert 10 Students Data(static) \n\t 22.Insert Data Dynamically \n\t 3.Select All Table Data \n\t 4.multiple_filters_query \n\t 6.Select Top 3 Oldest Students \n\t 7.Exit")
        try:
            cmd = int(input("cli>>>"))
        except Exception as e:
            print(e)
            continue
        if cmd == 1:
            try:
                cursor.execute(create_student_table())
                conn.commit()
                print("Student table created successfully!")
            except Exception as e:
                print("❌Error creating table:", e)
        elif cmd == 11:
            try:
                cursor.execute(create_dynamic_table())
                conn.commit()
                print("Dynamic table created successfully!")
            except Exception as e:
                print("❌Error creating table:", e)
    
        elif cmd == 2:
            try:
                cursor.execute(insert_students())
                conn.commit()
                print("10 Student records inserted successfully!")
            except Exception as e:
                print("❌Error inserting data:", e)
        elif cmd == 22:
            try:
                table = input("Enter table name: ")
                fields = cursor.execute(f"PRAGMA table_info({table});").fetchall()
                field_dict = {field[1]: field[2] for field in fields}
                cursor.execute(insert_data_dynamically(table_name=table, fields=field_dict))
                conn.commit()
                print(f"{table} record inserted successfully!")
            except Exception as e:
                print("❌Error inserting data:", e)
        elif cmd == 3:
            try:
                table_name = input("Enter table name to fetch all data: ")
                cursor.execute(select_all_data(table_name=table_name))
                rows = cursor.fetchall()
            except Exception as e:
                print("❌Error fetching data:", e)
                continue
            for row in rows:
                print(row)
        # elif cmd == 4:
        #     try:
        #         cursor.execute(select_students_age_greater_than_20())
        #         rows = cursor.fetchall()
        #     except Exception as e:
        #         print("❌Error fetching data:", e)
        #         continue
        #     for row in rows:
        #         print(row)
        elif cmd == 4:
            try:
                cursor.execute(multiple_filters_query(cursor))
                rows = cursor.fetchall()
            except Exception as e:
                print("❌Error fetching data:", e)
                continue
            if not rows:
                print("No records found matching the criteria.")
            for row in rows:
                print(row)
        # elif cmd==5:
        #     try:
        #         cursor.execute(insert_single_student_data())
        #         conn.commit()
        #         print("Student record inserted successfully!")
        #     except Exception as e:
        #         print("❌Error inserting data:", e)
        elif cmd == 6:
            try:
                cursor.execute(select_top_3_oldest_students())
                rows = cursor.fetchall()
            except Exception as e:
                print("❌Error fetching data:", e)
                continue
            for row in rows:
                print(row)
        elif cmd == 7:
            break
        else:
            print('Entered Invalid Input ')
            continue
        print("\n")

def run_cli():
    while True:
        print("** Main Menu ** \n\t 1.Student Greeting \n\t 2.Simple Calculator \n\t 3.List and Dict Playground \n\t 4.student_data_handle_in_db\n\t 5.Exit \n Select one option from menu")
        try:
            cmd = int(input("cli>>>"))
        except Exception as e:
            print(e)
            continue

        if cmd == 1:
            student_greeting()
        elif cmd == 2:
            Simple_calculator()
        elif cmd==3:
            List_dict_playground()
        elif cmd==4:
            student_data_handle_in_db()
        elif cmd==5:
            break
        else:
            print('Entered Invalid Input ')
            continue
        print("\n")



if __name__ == '__main__':
    run_cli()




















# data = []


# def check_name_format(name):
#     "name should not contain numbers or special charecters"
#     if not name.isalpha():
#         return False
#         # return "name should not contain numbers and special charecters"
#     return True

# def add_student():
#     try:
#         name = input("enter student name to add :")
#     except :
#         print('Enter valid name')
#     if not check_name_format(name):
#         print("name should not contain numbers and special charecters")
#     data.append(name)
#     print(f"{name} added successfully!")

# def list_of_students():
#     if not len(data):
#         print("Students data is empty!")
#     else:
#         print('** List of students')
#         for i in range(len(data)):
#             print(f"{i} . {data[i]}")

# def search_sudent():
#     try:
#         search_name = input("enter student name to search :")
#         if not check_name_format(search_name):
#             print("name should not contain numbers and special charecters")
#     except:
#         print("name ")
    
#     if search_name not in data:
#         print(f"{search_name} not found !")
#     else:
#         print(f"{search_name} existed in Data")

# def run_cli():
    
#     while True:
#         print(f"** main menu ** \n \t 1.Add student \n \t 2.List Students \n \t 3.search student \n \t 4.exit\n Select one option from menu")

#         try:
#             cmd = int(input("cli>>>"))
#         except Exception as e:
#             print(e)
#             continue

#         if cmd == 1:
#             add_student()
#         elif cmd == 2:
#             list_of_students()
#         elif cmd==3:
#             search_sudent()
#         elif cmd==4:
#             break
#         else:
#             print('Entered Invalid Input ')
#             continue
#         print("\n")
    

# if __name__ == '__main__':
#     run_cli()