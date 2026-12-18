from fastapi import FastAPI
from pydantic import BaseModel
from loan.logic import is_eligible_for_loan

# since we are ding the integration Testing we need the main.py

app=FastAPI()

class Applicant(BaseModel):
    income:float
    age:int
    employement_status :str
    
    

@app.post('/loan-eligibility')
def check_eligibility(applicant:Applicant):
    eligibility=is_eligible_for_loan(income=applicant.income,age=applicant.age,employment_status=applicant.employement_status)
    return {'eligible':eligibility}


    
