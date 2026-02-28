import app
import pytest

@pytest.fixture
def client():
    app.app.config['TESTING'] = True
    with app.app.test_client() as client:
        yield client

def test_hello(client):
    rv = client.get('/')
    assert b'Hello DevOps World!' in rv.data
