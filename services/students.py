from models.classroom import ClassroomModel
from models.students import StudentModel
from schemas.students import CreateStudent
from sqlalchemy.orm import Session


def get_all_students(db:Session):
    return db.query(StudentModel).all()

def create_students(student:CreateStudent,db:Session):
    class_room = db.query(ClassroomModel).filter(ClassroomModel.id == student.class_id).first()
    if not class_room:
        return 'Classroom not exits'
    students = db.query(StudentModel).filter(StudentModel.student_code == student.student_code).first()
    if students:
        return 'Student code is exits'
    new_student = StudentModel(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

