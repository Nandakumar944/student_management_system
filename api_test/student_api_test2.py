import requests

id = int(input("Enter the id :"))
URL = f'http://127.0.0.1:8000/api/student/{id}'

student = requests.get(url=URL).json()

print(student)