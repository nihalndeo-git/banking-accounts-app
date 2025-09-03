import json
from app import create_app

def client():
    app = create_app()
    app.testing = True
    return app.test_client()

def test_crud_flow():
    c = client()

    # Create
    rv = c.post('/accounts', json={'name':'Alice','email':'alice@example.com','balance':500})
    assert rv.status_code == 201
    body = rv.get_json()
    acc_id = body['id']

    # Read
    rv = c.get(f'/accounts/{acc_id}')
    assert rv.status_code == 200
    assert rv.get_json()['name'] == 'Alice'

    # List
    rv = c.get('/accounts')
    assert rv.status_code == 200
    assert isinstance(rv.get_json(), list)
    assert len(rv.get_json()) >= 1

    # Update
    rv = c.put(f'/accounts/{acc_id}', json={'balance': 750})
    assert rv.status_code == 200
    assert rv.get_json()['balance'] == 750

    # Delete
    rv = c.delete(f'/accounts/{acc_id}')
    assert rv.status_code == 200
    assert rv.get_json()['deleted'] == acc_id

    # Confirm not found
    rv = c.get(f'/accounts/{acc_id}')
    assert rv.status_code == 404
