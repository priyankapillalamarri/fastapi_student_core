from fastapi import FastAPI, Request
from schema import CreateStudentSchema, StudentPatchSchema, StudentPutSchema
from exceptions import ValidPasswordError, MisMatchedPassword
from fastapi.responses import JSONResponse
from repo import insert_vals,update_student, patch_student, delete_student, read_all, read_one

app = FastAPI()

@app.exception_handler(ValidPasswordError)
async def ValidPasswor_Exception_Handler(request: Request, exec : ValidPasswordError):
    return JSONResponse(
        status_code = 400,
        content = {"message":f"{exec.message}"}
    )

@app.exception_handler(MisMatchedPassword)
async def ValidPasswor_Exception_Handler(request: Request, exec : MisMatchedPassword):
    return JSONResponse(
        status_code = 400,
        content = {"message":f"{exec.message}"}
    )

@app.get('/student')
def get_all_students():
    return read_all()

@app.get('/student/{id}')
def get_one_student(id: int):
    return read_one(id)

@app.post('/student')
def create_student(student: CreateStudentSchema):
    return insert_vals(
        student.name,
        student.age,
        student.email,
        student.alt_email,
        student.password,
        student.confirm_password,
        student.course,
        student.fees
    )

@app.put('/student/{id}')
def update_stud_details(id: int, student: CreateStudentSchema):
    return update_student(
        id,
        student.model_dump(exclude_unset=True)
    )

@app.patch('/student/{id}')
def create_student(id:int, student: CreateStudentSchema):
    return patch_student(
        id,
        student.model_dump(exclude_unset=True)
    )

@app.delete('/student/{id}')
def delete_student_details(id:int):
    return delete_student(id)