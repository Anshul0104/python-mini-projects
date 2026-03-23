"""
Student Database CRUD Operations Script.

This module connects to PostgreSQL and allows
updating student records.
"""
# pylint: disable=line-too-long
import psycopg2

# def create_connection():
#     conn = psycopg2.connect(
#               dbname="studentdb", user="postgres", password="1234", host="localhost", port="5432")
#     cur = conn.cursor()


def create_table():
    "Create table"
    conn = psycopg2.connect(
        dbname="studentdb", user="postgres", password="1234", host="localhost", port="5432")
    cur = conn.cursor()
    cur.execute("create table students(student_id serial primary key, name text, address text, age int, number text);")
    print("Table created successfully")
    conn.commit()
    conn.close()


def insert_data():
    "insert data"
    # code to accept data from user
    name = input("Enter Name: ")
    address = input("Enter Address: ")
    age = input("Enter Age: ")
    number = input("Enter Number: ")
    conn = psycopg2.connect(dbname="studentdb", user="postgres", password="1234", host="localhost", port="5432")
    cur = conn.cursor()
    cur.execute("insert into students(name, address, age, number) values(%s,%s,%s,%s)",(name, address, age, number))
    print("Data inserted successfully")
    conn.commit()
    conn.close()


def read_data():
    "Display data"
    conn = psycopg2.connect(dbname="studentdb", user="postgres", password="1234", host="localhost", port="5432")
    cur = conn.cursor()
    cur.execute("Select * from students;")
    students = cur.fetchall()
    for student in students:
        print(f"ID: {student[0]}, Name: {student[1]}, Address: {student[2]}, Age: {student[3]}, Number: {student[4]}")
    # print(students)
    conn.commit()
    conn.close()

def delete_data():
    "Delete data"
    student_id = input("Enter student id you wish to delete")
    conn = psycopg2.connect(dbname="studentdb", user="postgres", password="1234", host="localhost", port="5432")
    cur = conn.cursor()
    cur.execute("Select * from students where student_id = %s",(student_id,))
    student = cur.fetchone()
    if student:
        print(f"Student to be deleted {student}")
        choice = input("Are you sure? yes/no")
        if choice.lower() == 'yes':
            cur.execute("Delete from students where student_id=%s",(student_id,))
            print("Student record deleted successfully")
        else:
            print("Student record not deleted")

    conn.commit()
    conn.close()


def update_date():
    "update data"
    conn = psycopg2.connect(dbname="studentdb", user="postgres", password="1234", host="localhost", port="5432")
    cur = conn.cursor()
    student_id = input("Enter id of the student to be updated: ")
    fields = {
        "1" : ("name", "Enter new name"),
        "2" : ("address", "Enter new name"),
        "3" : ("age", "Enter new age"),
        "4" : ("number", "Enter new number")
    }
    print("Which field would you like to update")

    field_choice = input("Enter the number of fields you want to update")

    if field_choice in fields:
        field_name, prompt = fields[field_choice]
        print(field_name, prompt)
        new_value = input(prompt)
        sql = f"update students set {field_name}=%s where student_id=%s"
        cur.execute(sql,(new_value, student_id))
        print(f"Field {field_name} for student with student Id {student_id} got updated successfully")
    else:
        print("Invalid choice")
    conn.commit()
    conn.close()



while True:
    print("\n Welcome to student database management system")
    choice = input("Enter the operation you need to perform :\n1) Create Table \n2) Insert date \n3) Read Data \n4) Update Data \n5) Delete Data \n6) Exit\n")
    if choice == '1':
        create_table()
    elif choice == '2':
        insert_data()
    elif choice == '3':
        read_data()
    elif choice == '4':
        update_date()
    elif choice == '5':
        delete_data()
    elif choice == '6':
        break
    else:
        print("Invalid choice please enter again")
