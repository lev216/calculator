import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_add(client):
    response = client.get('/add?first=1&second=2')
    assert response.status_code == 200
    assert response.json['sum'] == 3

def test_subtract(client):
    response = client.get('/subtract?first=1&second=2')
    assert response.status_code == 200
    assert response.json['dif'] == -1

def test_multiply(client):
    response = client.get('/multiply?first=1&second=2')
    assert response.status_code == 200
    assert response.json['mult'] == 2

def test_divide(client):
    response = client.get('/divide?first=1&second=2')
    assert response.status_code == 200
    assert response.json['div'] == 0.5

def test_divide_by_zero(client):
    response = client.get('/divide?first=1&second=0')
    assert response.status_code == 400
    assert response.json['error'] == "The second number shouldn't be zero!"

def test_add_invalid_number(client):
    response = client.get('/add?first=one&second=2')
    assert response.status_code == 400
    assert response.json['error'] == "Numbers should be provided!"

def test_subtract_invalid_number(client):
    response = client.get('/subtract?first=one&second=2')
    assert response.status_code == 400
    assert response.json['error'] == "Numbers should be provided!"

def test_multiply_invalid_number(client):
    response = client.get('/multiply?first=one&second=2')
    assert response.status_code == 400
    assert response.json['error'] == "Numbers should be provided!"

def test_divide_invalid_number(client):
    response = client.get('/divide?first=one&second=2')
    assert response.status_code == 400
    assert response.json['error'] == "Numbers should be provided!"