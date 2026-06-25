import requests
import json

URL = 'http://127.0.0.1:8000/api/student/'

data = {'id':100 , 'name':'TOM', 'age':14 , 'grade' : 'A' , 'marks' : 88}

json_data = json.dumps(data)

response = requests.post(url=URL , data = json_data)

print(response)
