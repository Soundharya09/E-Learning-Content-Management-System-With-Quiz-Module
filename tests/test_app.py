import os
os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
import pytest


from app import create_app, db

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()

def test_landing_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"Enrich your mind" in response.data

def test_login_page(client):
    response = client.get('/auth/login')
    assert response.status_code == 200
    assert b"Sign in" in response.data

def test_health_check(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {'status': 'ok'}

def test_404_error(client):
    response = client.get('/this_route_does_not_exist')
    assert response.status_code == 404
    assert b"Oops! Page not found." in response.data
