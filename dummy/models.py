from django.db import models

# Create your models here.

class Term(models.Model):
    date = models.DateField()
    name = models.CharField()

class Course(models.Model):
    name = models.CharField()

class Offering(models.Model):
    number = models.IntegerField()
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

class Person(models.Model):
    name = models.CharField()

class Enrollment(models.Model):
    emplid = models.ForeignKey(Person, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    offering = models.ForeignKey(Offering, on_delete=models.CASCADE)

class Study(models.Model):
    emplid = models.ForeignKey(Person, on_delete=models.CASCADE)
    effdate = models.DateField()
    effseq = models.PositiveSmallIntegerField()
    seq = models.PositiveSmallIntegerField()
    major = models.CharField()
