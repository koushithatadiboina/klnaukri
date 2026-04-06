from django.db import models

# Create your models here.

class Useraccount(models.Model):
    ROLE_CHOICES = [
        ('employee','Employee'),
        ('jobseeker','Job Seeker'),
    ]
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField(primary_key=True)
    phonenumber = models.IntegerField()
    role = models.CharField(max_length=100,choices=ROLE_CHOICES)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.firstname

class StudentFeedback(models.Model):
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField()
    course_name = models.CharField(max_length=100)
    faculty_name = models.CharField(max_length=100)
    rating = models.IntegerField()
    comments = models.TextField()
    subbited_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.student_name