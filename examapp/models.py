from django.db import models

# Create your models here.
class question(models.Model):
    qno=models.IntegerField(primary_key=True)
    qtext=models.TextField()
    answer=models.CharField(max_length=50)
    op1=models.CharField(max_length=50)
    op2=models.CharField(max_length=50)
    op3=models.CharField(max_length=50)
    op4=models.CharField(max_length=50) 
    subject=models.CharField(max_length=20) 

    class Meta:
        db_table='question'

class UserData(models.Model):
    username=models.CharField(max_length=20,primary_key=True)
    password=models.CharField(max_length=20)
    phno=models.IntegerField()
    
    class Meta():
        db_table="userdata" 

class Result(models.Model):
    username=models.CharField(max_length=20, primary_key=True)
    subject=models.CharField(max_length=20)
    marks=models.IntegerField()

    class Meta:
        db_table='result'               


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
