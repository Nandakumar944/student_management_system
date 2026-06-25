import requests

URL = 'http://127.0.0.1:8000/api/student/'



students = requests.get(url=URL).json()

for student in students:
    print(student)

