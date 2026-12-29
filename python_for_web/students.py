from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from database import db

router = APIRouter(prefix='/api/v1/students', tags=['students'])


class Student(BaseModel):
    name: str = Field(min_length=1)
    country: str
    city: str
    birth_year: int = Field(ge=1900, le=2100)
    skills: list[str] = []
    bio: str = ''


def to_json(document):
    """Change the MongoDB _id into an ordinary text id."""
    document['id'] = str(document.pop('_id'))
    return document


def make_query(student_id):
    """Build a query from the id in the address."""
    if not ObjectId.is_valid(student_id):
        raise HTTPException(status_code=404, detail='Student not found')
    return {'_id': ObjectId(student_id)}


@router.get('')
def list_students(city: str | None = None, limit: int = Query(20, ge=1, le=100)):
    query = {'city': city} if city else {}
    return [to_json(document) for document in db.students.find(query).limit(limit)]


@router.get('/{student_id}')
def get_student(student_id: str):
    document = db.students.find_one(make_query(student_id))
    if document is None:
        raise HTTPException(status_code=404, detail='Student not found')
    return to_json(document)


@router.post('', status_code=201)
def create_student(student: Student):
    document = student.model_dump()
    document['created_at'] = datetime.now(timezone.utc)
    db.students.insert_one(document)
    return to_json(document)


@router.put('/{student_id}')
def update_student(student_id: str, student: Student):
    query = make_query(student_id)
    result = db.students.update_one(query, {'$set': student.model_dump()})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail='Student not found')
    return to_json(db.students.find_one(query))


@router.delete('/{student_id}')
def delete_student(student_id: str):
    result = db.students.delete_one(make_query(student_id))
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail='Student not found')
    return {'result': 'student deleted'}
