from pydantic import BaseModel, EmailStr


class EmailRequest(BaseModel):
    sender: str
    subject: str
    body: str
