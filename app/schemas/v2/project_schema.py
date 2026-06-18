from pydantic import BaseModel

class ProjectCreate(BaseModel):
    student_id: str
    professional_id: str
    title: str
    total_price: int