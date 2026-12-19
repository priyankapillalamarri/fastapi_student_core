from sqlalchemy import insert, select, update, delete
from conn import student, engine

def insert_vals(name, age, email, alt_email, password, confirm_password, course, fees):
    stmt = insert(student).values(
        name = name, 
        age = age,
        email = email,
        alt_email = alt_email,
        password = password,
        confirm_password = confirm_password,
        course = course,
        fees = fees
    )

    with engine.begin() as connection:
        connection.execute(stmt)

    return{"message": "student added successfully"}

def update_student(id, student_data):
    stmt = (
        update(student).where(student.c.id == id).values(**student_data)
    )

    with engine.begin() as connection:
        result = connection.execute(stmt)
        if result.rowcount == 0:
            return {"message": "student not found"}

    return {"message": "student updated successfully"}


def patch_student(id, student_data):
    stmt = (
        update(student)
        .where(student.c.id == id)
        .values(**student_data)
    )

    with engine.begin() as connection:
        result = connection.execute(stmt)

        if result.rowcount == 0:
            return {"message": "student not found"}

    return {"message": "student partially updated successfully"}

def delete_student(id):
    stmt = delete(student).where(student.c.id == id)

    with engine.begin() as connection:
        result = connection.execute(stmt)

        if result.rowcount == 0:
            return {"message": "student not found"}

        return {"message": "student deleted successfully"}

def read_all():
    stmt = select(student)
    with engine.begin() as connection:
        data = connection.execute(stmt)
        rows = data.fetchall()

    result = []
    for row in rows:
        result.append({
            "student_id":row[0],
            "student_name":row[1],
            "student_age":row[2],
            "student_email":row[3],
            "student_alt_email":row[4],
            "student_course":row[7],
            "student_fees":row[8]
        })
    return result

def read_one(id):
    stmt = select(student).where(student.c.id==id)
    with engine.begin() as connection:
        data = connection.execute(stmt)
        stu = data.fetchone()

    if stu is None:
        return {"message": "student not found"}

    return {
        "student_id": stu[0],
        "student_name": stu[1],
        "student_age": stu[2],
        "student_email": stu[3],
        "student_alt_email": stu[4],
        "student_course": stu[7],
        "student_fees": stu[8],
    }