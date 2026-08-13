from database import get_db
from fastapi import APIRouter, Depends, FastAPI, HTTPException, Request, status
from fastapi.responses import JSONResponse
from schemas.students import (
    BaseResponse,
    ClassroomResponse,
    CreateStudent,
    StudentResponse,
)
from services.response import create_response
from services.students import create_students, get_all_students
from sqlalchemy.orm import Session

router = APIRouter(
    prefix='/students'
)

@router.get('')
def get_student(request:Request,db:Session = Depends(get_db)):
    students = get_all_students(db)
    student_response = [StudentResponse.model_validate(student) for student in students ]
    return create_response(
        request,
        status.HTTP_200_OK,
        'Lấy thông tin thành công',
        student_response
    )

@router.post('',status_code=status.HTTP_201_CREATED)
def create_student(request:Request,student:CreateStudent,db:Session = Depends(get_db)):
    new_student = create_students(student,db)
    if new_student == 'Classroom not exits':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                'message':"Lớp học không tồn tại trong CSDL",
                'error':"ERR CLASS 01"
            }
        )
    if new_student == 'Student code is exits':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                'message':"Mã sinh viên đã tồn tại",
                'error':'ERR STUDENT 01'
            }
        )
    new_student_re = StudentResponse.model_validate(new_student)
    return create_response(
        request,
        status.HTTP_201_CREATED,
        'Thêm mới sinh viên thành công',
        new_student_re
    )