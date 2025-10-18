from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
TOKEN = 'super-secret-token'

def test_add_and_search():
    resp = client.post('/add_note', json={'patient_id':'P001','note':'fever and cough'}, headers={'x-api-token': TOKEN})
    assert resp.status_code == 200

    resp = client.get('/search_notes', params={'q':'cough'}, headers={'x-api-token': TOKEN})
    assert resp.status_code == 200
    data = resp.json()
    assert 'matches' in data
