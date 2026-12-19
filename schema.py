from pydantic import BaseModel, Field, EmailStr, field_validator, model_validator
from uuid import UUID, uuid4
from typing import Annotated, Optional
from exceptions import ValidPasswordError, MisMatchedPassword

ref_id = Annotated[UUID, Field(default_factory=uuid4)]
ref_name = Annotated[str, Field(min_length=4)]
ref_age = Annotated[int, Field(ge=18, le=35)]
ref_fees = Annotated[int, Field(gt=0)]

class CreateStudentSchema(BaseModel):
    id : ref_id
    name : ref_name
    age : ref_age
    email : EmailStr
    alt_email : Optional[str] = None
    password : str
    confirm_password :str
    course : str
    fees : ref_fees

    @model_validator(mode="after")
    def password_checker(self):
        if self.password != self.confirm_password:
            raise MisMatchedPassword("password and confirrm password aremismatched")
        return self 

    @field_validator("password")
    @classmethod
    def validate_password(cls, password):
        if len(password) < 8:
            raise ValidPasswordError("Password should contain atleast 8 characters")

        if not any([True if char.isupper() else False for char in password]):
            raise ValidPasswordError("Password should contain atleast 1 uppercase characters")

        if not any([True if char.islower() else False for char in password]):
            raise ValidPasswordError("Password should contain atleast 1 lowercase characters")

        if not any([True if char.isdigit() else False for char in password]):
            raise ValidPasswordError("Password should contain atleast 1 digit characters")

        if not any([True if not (char.isupper() or char.islower() or char.isdigit()) else False for char in password]):
            raise ValidPasswordError("Password should contain atleast 1 special characters")

        return password

class StudentPutSchema(BaseModel):
    name : ref_name
    age : ref_age
    email : EmailStr
    alt_email : Optional[str] = None
    password : str
    course : str
    fees : ref_fees

    @field_validator("password")
    @classmethod
    def validate_password(cls, password):
            if len(password) < 8:
                raise ValidPasswordError("Password should contain atleast 8 characters")
        
            if not any([True if char.isupper() else False for char in password]):
                raise ValidPasswordError("Password should contain atleast 1 uppercase characters")
        
            if not any([True if char.islower() else False for char in password]):
                raise ValidPasswordError("Password should contain atleast 1 lowercase characters")
        
            if not any([True if char.isdigit() else False for char in password]):
                raise ValidPasswordError("Password should contain atleast 1 digit characters")
        
            if not any([True if not (char.isupper() or char.islower() or char.isdigit()) else False for char in password]):
                raise ValidPasswordError("Password should contain atleast 1 special characters")
        
            return password

class StudentPatchSchema(BaseModel):
    name : Optional[str] = None
    age : Optional[int] = None
    email : Optional[EmailStr] = None
    alt_email : Optional[EmailStr] = None
    password : Optional[str] = None 
    course : Optional[str] = None
    fees : Optional[str] = None
    
    @field_validator("password")
    @classmethod
    def validate_password(cls, password):
                if len(password) < 8:
                    raise ValidPasswordError("Password should contain atleast 6 characters")
            
                if not any([True if char.isupper() else False for char in password]):
                    raise ValidPasswordError("Password should contain atleast 1 uppercase characters")
            
                if not any([True if char.islower() else False for char in password]):
                    raise ValidPasswordError("Password should contain atleast 1 lowercase characters")
            
                if not any([True if char.isdigit() else False for char in password]):
                    raise ValidPasswordError("Password should contain atleast 1 digit characters")
            
                if not any([True if not (char.isupper() or char.islower() or char.isdigit()) else False for char in password]):
                    raise ValidPasswordError("Password should contain atleast 1 special characters")
            
                return password
                


    