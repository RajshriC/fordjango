from django.db import models

class ContactSubmission(models.Model):
    name = models.CharField(max_length = 80)
    email = models.EmailField()
    message = models.TextField()
    createdAt = models.DateTimeField(auto_now_add = True)

class Student(models.Model):
    name = models.CharField(max_length =150)
    student_id = models.IntegerField()
    date_of_birth = models.DateField()
    is_enrolled = models.BooleanField(default =True)

    def __str__(self):
        return self.name
# Create your models here.

