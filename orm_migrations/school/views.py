from django.views.generic import ListView
from django.shortcuts import render
from .models import Student

def students_list(request):
    """Вывод всех учеников"""
    # Шаблон
    template = 'school/students_list.html'
    # Получаем всех учеников, сортируем по классу
    students = Student.objects.order_by('group')
    # Контекст
    context = {
        'object_list': students
    }
    # Рендерим
    return render(request, template, context)