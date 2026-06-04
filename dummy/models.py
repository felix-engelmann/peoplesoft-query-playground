from django.db import models

# Create your models here.

class Term(models.Model):
    date = models.DateField()
    name = models.CharField()

    def __str__(self):
        return f"{self.name} {self.date}"

class Course(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name

class Offering(models.Model):
    number = models.IntegerField()
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.number} {self.term} {self.course}"

class Person(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name

class Enrollment(models.Model):
    emplid = models.ForeignKey(Person, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    offering = models.ForeignKey(Offering, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.emplid} {self.term} {self.offering}"

class Study(models.Model):
    emplid = models.ForeignKey(Person, on_delete=models.CASCADE)
    effdate = models.DateField()
    effseq = models.PositiveSmallIntegerField()
    seq = models.PositiveSmallIntegerField()
    major = models.CharField()

    def __str__(self):
        return f"{self.emplid} {self.effdate} {self.effseq} {self.seq} {self.major}"
