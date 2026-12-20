from fastapi.testclient import TestClient
from unittest.mock import patch 
from main import app
from MLmodel import model

client =TestClient(app)

def test_predict_with_mock():
    # patch is used to represtnt the ML model
    with patch('model.predict') as mock_predict:
        # we are hardcoding for the sake for testing
        mock_predict.return_value=[99]
        reponse=client.post('/predict',
                            # this is the input we are giving to our endpoint
                            json={'SepalLengthCm':5.5,'SepalWidthCm': 2.1,'PetalLengthCm': 4.1,'PetalWidthCm':1.25}
                        )
        assert  response.status_code==200
        assert response.json()=={'prediction':99}
        
        # with called once we are saying that we are testing for once
        mock_predict.assert_called_once([[5.5,2.3,4.3,1,25]])
        
        
        
        
        

