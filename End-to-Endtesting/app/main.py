from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Applicant(BaseModel):
    income:float
    age:int
    employbility_status:str
    
    

@app.post('/loan-eligibility')
def check_eligibilility(applicant:Applicant):
    if (applicant.income >=50000) and (applicant.age >=21) and (applicant.employbility_status=='employed'):
        return {'eligibility':True}
    else:
        return {'eligibility':False}
    
    

    
    


    