import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

# Validate status code
assert response.status_code == 200

data = response.json()

# Validate content
assert data["id"] == 1

print("API Test Passed")