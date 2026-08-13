from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, EmailStr


class BaseResponse(BaseModel):
    status_code:int 
    message:str
    data:Optional[Any] = None
    errors:Optional[Any] = None
    time_stamp:str
    path:str


class CreateStudent(BaseModel):
    student_code: str
    full_name: str
    email: EmailStr
    class_id: int

class ClassroomResponse(BaseModel):
    class_code:str
    class_name:str

    model_config = ConfigDict(from_attributes=True)

class StudentResponse(BaseModel):
    id:int
    student_code:str
    full_name:str
    email:str
    classroom: ClassroomResponse

    model_config = ConfigDict(from_attributes=True)
