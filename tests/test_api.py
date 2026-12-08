import pytest
from fastapi.testclient import TestClient

from src.backend.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv('DB_PATH', str(tmp_path / 'test.db'))
    with TestClient(app) as test:
        yield test


def test_reads(client):
    assert client.get('/').status_code == 200
    assert client.get('/health').json()['status'] == 'ok'
    rows = client.get('/tracts').json()
    assert len(rows) == 9
    assert len(client.get('/tracts?county=Clayton').json()) == 2
    assert client.get('/counties').json() == ['Clayton', 'DeKalb', 'Fulton']
    assert client.get('/statistics').json()['count'] == 9
    assert client.get('/rankings').json()[0]['loan_score'] == 66
    assert client.get('/tracts/' + rows[0]['tract_id']).json() == rows[0]
    assert client.get('/tracts/missing').status_code == 404


def test_crud(client):
    row = client.get('/tracts').json()[0]
    assert client.post('/tracts', json=row).status_code == 409
    row['tract_id'] = '99999999999'
    assert client.post('/tracts', json=row).status_code == 201
    url = '/tracts/' + row['tract_id']
    row['loan_score'] = 80
    assert client.put(url, json=row).status_code == 200
    assert client.get(url).json()['loan_score'] == 80
    assert client.put('/tracts/other', json=row).status_code == 400
    assert client.delete(url).status_code == 200
    assert client.delete(url).status_code == 404
    assert client.put(url, json=row).status_code == 404
    row['loan_score'] = 101
    assert client.post('/tracts', json=row).status_code == 422
    row['loan_score'] = 50
    row['name'] = 'private'
    assert client.post('/tracts', json=row).status_code == 422


def test_empty(client):
    for row in client.get('/tracts').json():
        client.delete('/tracts/' + row['tract_id'])
    assert client.get('/statistics').json()['tract_mean'] is None
