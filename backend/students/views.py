from django.shortcuts import render
from .models import Student
from django.db.models import Avg

def students_list(request):
    students = Student.objects.all()

    total_students = students.count()
    jee_students = students.filter(focus__iexact="JEE").count()
    board_students = students.filter(focus__iexact="Boards").count()
    avg_age = students.aggregate(Avg('age'))['age__avg']
    avg_jee = students.aggregate(avg=Avg("jee_marks"))["avg"] or 0
    avg_board = students.aggregate(avg=Avg('board_marks'))['avg'] or 0

    context = {
        'students': students,
        'total_students': total_students,
        'jee_students': jee_students,
        'avg_age' : avg_age,
        'board_students': board_students,
        'avg_jee': round(avg_jee, 2) if avg_jee else 0,
        'avg_board': round(avg_board, 2) if avg_board else 0,
    }

    return render(request, 'students/students_list.html', context)