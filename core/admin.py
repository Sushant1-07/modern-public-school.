from django.contrib import admin
from .models import Classroom, Teacher, Student, Parent, Subject, Attendance, Exam, Result, Fee, Notice

admin.site.register(Classroom)
admin.site.register(Teacher)
admin.site.register(Student)
admin.site.register(Parent)
admin.site.register(Subject)
admin.site.register(Attendance)
admin.site.register(Exam)
admin.site.register(Result)
admin.site.register(Fee)
admin.site.register(Notice)
