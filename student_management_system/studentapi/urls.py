from django.urls import path

from . import views

urlpatterns = [

    path('student/', views.all_student_view, name='student_view'),
    path('student/<int:id>',views.student_view)

]