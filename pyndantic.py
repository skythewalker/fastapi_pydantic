from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title="name of the patient", description="write a name of the patient. only 50 characters allowed")]
    age: int = Field(gt=0, lt=120)
    linkedIn_url: AnyUrl
    weight: float = Field(gt=0)
    height: float = Field(gt=0)
    single: bool = False
    allergies: Optional[List[str]] = Field(default=None, max_length=5)
    contact: Dict[str, str]
    

    @field_validator('name')
    @classmethod
    def transport_name(cls, value):
        return value.upper()
    
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model
    
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height**2))
        return bmi


    


patient_info = {'name': 'Akash',  'age': 33, 'linkedIn_url': 'http://dsd', 'weight': 66, 'height': 1.6764, 'single': False, 'allergies': ['dust', 'pollen'], 'contact': {'phone': '44568009', 'emergency': '453243242'}}

patient1 = Patient(**patient_info)

def insert_Patient_data(patient: Patient):
    print(patient.name, patient.age, patient.linkedIn_url, patient.weight, patient.single, patient.allergies, patient.contact, patient.bmi)
    print('Inserted')

def updated_patient_data(patient:  Patient):
    print(patient.name, patient.age, patient.linkedIn_url, patient.weight, patient.single, patient.allergies, patient.contact, patient.bmi)
    print('Updated')


insert_Patient_data(patient1); 
updated_patient_data(patient1)



