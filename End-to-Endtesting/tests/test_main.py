from fastapi.testclient import TestClient
from app.main import app

client=TestClient(app)


def test_eligibility_pass():
    #technical terms for the data is called payload
    
    payload = {
        'income':60000,
        'age':25,
        'employement_status':'employed'
    }
    # we are sending the data on this endpoint with the client app.
    response= client.post('/loan-eligibility', json=payload)
    #response will come with the status code and data
    assert response.status_code==200
    assert response.json()=={'eligible':True}
    
    
    
    

#simirly  we can doo for too many endpomits bcs its ene to end testing