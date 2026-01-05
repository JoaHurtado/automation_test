import pytest
from back.utils.api_client import APIClient
import requests

client = APIClient()

# -------------------------
# CASOS EXITOSOS
# -------------------------

def test_create_pet_exitoso():
    pet_data = {"id": 3001, "name": "PetExitoso1", "photoUrls": [], "status": "available"}
    response = client.add_pet(pet_data)
    assert response.status_code == 200
    assert response.json()["name"] == "PetExitoso1"

def test_get_pet_exitoso():
    pet_id = 3001
    response = client.get_pet_by_id(pet_id)
    assert response.status_code == 200
    assert response.json()["id"] == pet_id

def test_update_pet_exitoso():
    pet_data = {"id": 3001, "name": "PetExitosoUpdated", "photoUrls": [], "status": "pending"}
    response = client.update_pet(pet_data)
    assert response.status_code == 200
    assert response.json()["name"] == "PetExitosoUpdated"

def test_get_pet_post_update_exitoso():
    pet_id = 3001
    response = client.get_pet_by_id(pet_id)
    assert response.status_code == 200
    assert response.json()["status"] == "pending"

def test_delete_pet_exitoso():
    pet_id = 3001
    response = client.delete_pet(pet_id)
    assert response.status_code == 200

def test_get_pet_post_delete_exitoso():
    pet_id = 3001
    response = client.get_pet_by_id(pet_id)
    assert response.status_code == 404

# -------------------------
# CASOS FALLIDOS
# -------------------------

def test_create_pet_fallido():
    pet_data = {"id": 3002}  # faltan campos requeridos
    response = client.add_pet(pet_data)
    assert response.status_code != 200

def test_get_pet_inexistente_fallido():
    pet_id = 999999
    response = client.get_pet_by_id(pet_id)
    assert response.status_code == 404

def test_update_pet_inexistente_fallido():
    pet_data = {"id": 999999, "name": "NoExist", "status": "available"}
    response = client.update_pet(pet_data)
    assert response.status_code == 404

def test_delete_pet_inexistente_fallido():
    pet_id = 999999
    response = client.delete_pet(pet_id)
    assert response.status_code == 404

def test_create_pet_sin_body_fallido():
    response = requests.post("https://petstore.swagger.io/v2/pet", json={})
    assert response.status_code != 200

def test_update_pet_datos_invalidos_fallido():
    pet_data = {"id": "invalido", "name": 123, "status": None}
    response = client.update_pet(pet_data)
    assert response.status_code != 200