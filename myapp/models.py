from django.db import models

# Create your models here.


class Login(models.Model):
    username = models.CharField(max_length=30)
    password = models.CharField(max_length=30)
    type = models.CharField(max_length=30)


class Tutor(models.Model):
    name=models.CharField(max_length=50)
    email=models.CharField(max_length=40)
    phone=models.CharField(max_length=20)
    experience=models.CharField(max_length=100)
    qualification=models.CharField(max_length=10)
    image=models.CharField(max_length=100)
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)

class Student(models.Model):
    name=models.CharField(max_length=50)
    email = models.CharField(max_length=40)
    phone = models.CharField(max_length=20)
    gender=models.CharField(max_length=10)
    LOGIN = models.ForeignKey(Login,on_delete=models.CASCADE)

class Subject(models.Model):
    subject=models.CharField(max_length=20)

class Complaint(models.Model):
    date=models.DateField()
    complaint=models.CharField(max_length=50)
    reply=models.CharField(max_length=50)
    type=models.CharField(max_length=30)
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)

class Feedback(models.Model):
    date=models.DateField()
    feedback=models.CharField(max_length=70)
    type=models.CharField(max_length=30)
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)


class SelectedSubject(models.Model):
    SUBJECT=models.ForeignKey(Subject,on_delete=models.CASCADE)
    TUTOR = models.ForeignKey(Tutor, on_delete=models.CASCADE)


class MySubject(models.Model):
    SELECTED_SUBJECT=models.ForeignKey(SelectedSubject,on_delete=models.CASCADE, default=1)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)

class Notes(models.Model):
    date=models.DateField()
    title=models.CharField(max_length=20)
    file=models.CharField(max_length=500)
    SUB_LIST=models.ForeignKey(SelectedSubject, on_delete=models.CASCADE, default=1)

class Review(models.Model):
    date=models.DateField()
    rating=models.CharField(max_length=50)
    review=models.CharField(max_length=50)
    TUTOR=models.ForeignKey(Tutor,on_delete=models.CASCADE)
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE, default=1)


class Doubts(models.Model):
    date=models.DateField()
    doubt=models.CharField(max_length=100)
    reply=models.CharField(max_length=50)
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)
    SUB_LIST = models.ForeignKey(SelectedSubject, on_delete=models.CASCADE)



class uploads(models.Model):
    voicefilename = models.CharField(max_length=100)
    qafilename = models.CharField(max_length=100)
    date = models.DateField()
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)






