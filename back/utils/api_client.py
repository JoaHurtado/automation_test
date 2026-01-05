import requests

class APIClient:

    BASE_URL = "https://petstore.swagger.io/v2"

    def get_pet_by_id(self, pet_id):
        url = f"{self.BASE_URL}/pet/{pet_id}"
        response = requests.get(url)
        return response

    def add_pet(self, pet_data):
        url = f"{self.BASE_URL}/pet"
        response = requests.post(url, json=pet_data)
        return response

    def update_pet(self, pet_data):
        url = f"{self.BASE_URL}/pet"
        response = requests.put(url, json=pet_data)
        return response

    def delete_pet(self, pet_id):
        url = f"{self.BASE_URL}/pet/{pet_id}"
        response = requests.delete(url)
        return response