from django.db import models

class CourseMasterData(models.Model):
    coursename=models.CharField(max_length=50)
    coursefees=models.FloatField(default=0)
    duration=models.IntegerField(default=0)
    coursedetails=models.TextField(max_length=2000)

class CollegeNameMasterData(models.Model):
    collegename=models.CharField(max_length=50)

class StudentRegister(models.Model):
    courseid = models.ForeignKey(CourseMasterData,on_delete=models.PROTECT)
    collegeid=models.ForeignKey(CollegeNameMasterData,on_delete=models.PROTECT)
    studentname = models.CharField(max_length=100)
    mobilenumber = models.CharField(max_length=10)
    emailid = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    studentphoto=models.CharField(max_length=255,default="nopic.png")

