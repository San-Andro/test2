import requests
import pprint

class Baserequest:
    def __init__(self, base_url):
        self.base_url = base_url

    def _request(self, url, request_type, data=None, expected_error=False):
        if request_type == "GET":
            response = requests.get(url)
        elif request_type == "POST":
            response = requests.post(url, json=data)
        elif request_type == "PUT":
            response = requests.put(url, json=data)
        elif request_type == "DELETE":
            response = requests.delete(url)
        else:
            raise ValueError(f"Unknown request type {request_type}")
        
        pprint.pprint(f"{request_type} {url}")
        pprint.pprint(response.status_code)
        pprint.pprint(response.reason)
        try:
            pprint.pprint(response.json())
        except Exception:
            pprint.pprint(response.text)
        pprint.pprint("-------------------")
        return response
    
    def get(self, endpoint, endpoint_id="", expected_error=False):
        url = f"{self.base_url}/{endpoint}"
        if endpoint_id:
            url = f"{url}/{endpoint_id}"
        return self._request(url, "GET", expected_error=expected_error)
    
    def post(self, endpoint, endpoint_id="", body=None):
        url = f"{self.base_url}/{endpoint}"
        if endpoint_id:
            url = f"{url}/{endpoint_id}"
        return self._request(url, "POST", data=body)
    
    def put(self, endpoint, endpoint_id="", body=None):
        url = f"{self.base_url}/{endpoint}"
        if endpoint_id:
            url = f"{url}/{endpoint_id}"
        return self._request(url, "PUT", data=body)
    
    def delete(self, endpoint, endpoint_id=""):   
        url = f"{self.base_url}/{endpoint}"
        if endpoint_id:
            url = f"{url}/{endpoint_id}"
        return self._request(url, "DELETE")

BASE_URL_PETSTORE = "https://petstore.swagger.io/v2"
base_request = Baserequest(BASE_URL_PETSTORE)

username = "dar1a"

user_payload = {
    "id": 1,
    "username": username,
    "firstName": "Test",
    "lastName": "User",
    "email": "example@gmail.com",
    "password": "12345",
    "phone": "+712345",
    "userStatus": 1
}

base_request.post("user", body=user_payload)

base_request.get("user", username)

updated_user_payload = {
    "id": 1,
    "username": username,
    "firstName": "Updated",
    "lastName": "User",
    "email": "daria@gmail.com",
    "password": "12345678910",
    "phone": "+7123456",
    "userStatus": 2
}
base_request.put("user", username, body=updated_user_payload)

base_request.delete("user", username)

order_payload = {
    "id": 123,
    "petId": 1,
    "quantity": 2,
    "shipDate": "2025-10-10",
    "status": "placed",
    "complete": True
}

base_request.post("store/order", body=order_payload)

base_request.get("store/order", "123")

base_request.get("store/inventory")

base_request.delete("store/order", "123")
