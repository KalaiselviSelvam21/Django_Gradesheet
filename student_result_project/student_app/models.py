from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.name} ({self.roll_number})"


class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='results')
    subject = models.CharField(max_length=50)
    score = models.IntegerField()

    @property
    def grade(self):
        return "Pass" if self.score >= 50 else "Fail"

    def __str__(self):
        return f"{self.student.name} - {self.subject}: {self.score}"