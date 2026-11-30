from pydantic import BaseModel, ConfigDict

class EmployeeCreate(BaseModel):
    id: int
    name: str
    age: int
    dept: str
    


class EmployeeResponse(BaseModel):
    id: int
    name: str
    age: int
    dept: str


    model_config = ConfigDict(from_attributes=True)