from django.shortcuts import render
from django.http import JsonResponse 
import json
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
students = [
        {'id': 1, 'name': 'Student1', 'age': 18, 'grade': 'A', 'marks': 91},
        {'id': 2, 'name': 'Student2', 'age': 19, 'grade': 'B', 'marks': 82},
        {'id': 3, 'name': 'Student3', 'age': 20, 'grade': 'A', 'marks': 95},
        {'id': 4, 'name': 'Student4', 'age': 18, 'grade': 'C', 'marks': 71},
        {'id': 5, 'name': 'Student5', 'age': 19, 'grade': 'B', 'marks': 84},
        {'id': 6, 'name': 'Student6', 'age': 20, 'grade': 'A', 'marks': 93},
        {'id': 7, 'name': 'Student7', 'age': 18, 'grade': 'B', 'marks': 88},
        {'id': 8, 'name': 'Student8', 'age': 19, 'grade': 'C', 'marks': 69},
        {'id': 9, 'name': 'Student9', 'age': 20, 'grade': 'A', 'marks': 97},
        {'id': 10, 'name': 'Student10', 'age': 18, 'grade': 'B', 'marks': 80},
        {'id': 11, 'name': 'Student11', 'age': 19, 'grade': 'A', 'marks': 92},
        {'id': 12, 'name': 'Student12', 'age': 20, 'grade': 'C', 'marks': 70},
        {'id': 13, 'name': 'Student13', 'age': 18, 'grade': 'B', 'marks': 83},
        {'id': 14, 'name': 'Student14', 'age': 19, 'grade': 'A', 'marks': 96},
        {'id': 15, 'name': 'Student15', 'age': 20, 'grade': 'B', 'marks': 87},
        {'id': 16, 'name': 'Student16', 'age': 18, 'grade': 'C', 'marks': 68},
        {'id': 17, 'name': 'Student17', 'age': 19, 'grade': 'A', 'marks': 94},
        {'id': 18, 'name': 'Student18', 'age': 20, 'grade': 'B', 'marks': 81},
        {'id': 19, 'name': 'Student19', 'age': 18, 'grade': 'A', 'marks': 98},
        {'id': 20, 'name': 'Student20', 'age': 19, 'grade': 'C', 'marks': 72},
        {'id': 21, 'name': 'Student21', 'age': 20, 'grade': 'B', 'marks': 85},
        {'id': 22, 'name': 'Student22', 'age': 18, 'grade': 'A', 'marks': 90},
        {'id': 23, 'name': 'Student23', 'age': 19, 'grade': 'B', 'marks': 86},
        {'id': 24, 'name': 'Student24', 'age': 20, 'grade': 'C', 'marks': 67},
        {'id': 25, 'name': 'Student25', 'age': 18, 'grade': 'A', 'marks': 99},
        {'id': 26, 'name': 'Student26', 'age': 19, 'grade': 'B', 'marks': 84},
        {'id': 27, 'name': 'Student27', 'age': 20, 'grade': 'A', 'marks': 91},
        {'id': 28, 'name': 'Student28', 'age': 18, 'grade': 'C', 'marks': 73},
        {'id': 29, 'name': 'Student29', 'age': 19, 'grade': 'B', 'marks': 82},
        {'id': 30, 'name': 'Student30', 'age': 20, 'grade': 'A', 'marks': 95},
        {'id': 31, 'name': 'Student31', 'age': 18, 'grade': 'B', 'marks': 88},
        {'id': 32, 'name': 'Student32', 'age': 19, 'grade': 'C', 'marks': 66},
        {'id': 33, 'name': 'Student33', 'age': 20, 'grade': 'A', 'marks': 93},
        {'id': 34, 'name': 'Student34', 'age': 18, 'grade': 'B', 'marks': 80},
        {'id': 35, 'name': 'Student35', 'age': 19, 'grade': 'A', 'marks': 97},
        {'id': 36, 'name': 'Student36', 'age': 20, 'grade': 'C', 'marks': 71},
        {'id': 37, 'name': 'Student37', 'age': 18, 'grade': 'B', 'marks': 85},
        {'id': 38, 'name': 'Student38', 'age': 19, 'grade': 'A', 'marks': 92},
        {'id': 39, 'name': 'Student39', 'age': 20, 'grade': 'B', 'marks': 89},
        {'id': 40, 'name': 'Student40', 'age': 18, 'grade': 'C', 'marks': 74},
        {'id': 41, 'name': 'Student41', 'age': 19, 'grade': 'A', 'marks': 96},
        {'id': 42, 'name': 'Student42', 'age': 20, 'grade': 'B', 'marks': 83},
        {'id': 43, 'name': 'Student43', 'age': 18, 'grade': 'A', 'marks': 90},
        {'id': 44, 'name': 'Student44', 'age': 19, 'grade': 'C', 'marks': 69},
        {'id': 45, 'name': 'Student45', 'age': 20, 'grade': 'B', 'marks': 87},
        {'id': 46, 'name': 'Student46', 'age': 18, 'grade': 'A', 'marks': 94},
        {'id': 47, 'name': 'Student47', 'age': 19, 'grade': 'B', 'marks': 81},
        {'id': 48, 'name': 'Student48', 'age': 20, 'grade': 'C', 'marks': 75},
        {'id': 49, 'name': 'Student49', 'age': 18, 'grade': 'A', 'marks': 98},
        {'id': 50, 'name': 'Student50', 'age': 19, 'grade': 'B', 'marks': 86}
    ]
@csrf_exempt
def all_student_view(request):
    if request.method == 'POST':
        data = request.body
        py_data = json.loads(data)
        print(py_data)
        j_data = {'Status':201,'message':'student created successfully'}
        return JsonResponse(j_data)
    
    if request.method == 'GET':
        json_data = students
        return JsonResponse(json_data, safe=False)

@csrf_exempt
def student_view(request,id):
    response = None
    for student in students:
        if student['id'] == id:
            response = student
            break
    
    else :
        response = {
            'status' : 404,
            'message' : 'Student Not Found'
        }
        return JsonResponse(response)
    
    if request.method == 'GET':
        json_data = response
        return JsonResponse(json_data)
    
    if request.method == 'PUT':
        data = request.body
        py_data = json.loads(data)
        print(py_data)
        response = {'status':201 , 'message' : 'Student updated successfully'}
        json_data = response
        return JsonResponse(json_data)
    
    if request.method == 'DELETE':
        print("Student found:",response)
        print("student is deleted")
        response = {'Status':201,'message':'student deleted successfully'}
        return JsonResponse(response)