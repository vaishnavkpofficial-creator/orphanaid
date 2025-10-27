from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Orphanage(models.Model):
    orphanagename=models.CharField(max_length=200)
    established_year=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    contactno=models.CharField(max_length=200)
    regitation_num=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    pin=models.CharField(max_length=200)
    post=models.CharField(max_length=200,default="")
    district=models.CharField(max_length=200)
    state=models.CharField(max_length=200)
    USER = models.OneToOneField(User, on_delete=models.CASCADE)





class Orphanage_members(models.Model):
    name=models.CharField(max_length=200)
    DOB=models.CharField(max_length=200)
    gender=models.CharField(max_length=200)
    photo=models.CharField(max_length=200)
    relative_name=models.CharField(max_length=200)
    relative_phone=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    pin=models.CharField(max_length=200)
    post=models.CharField(max_length=200)
    district=models.CharField(max_length=200)
    state=models.CharField(max_length=200)
    ORPHANAGE = models.ForeignKey(Orphanage, on_delete=models.CASCADE)




class Donor(models.Model):
    name=models.CharField(max_length=200)
    photo=models.CharField(max_length=200)
    DOB=models.CharField(max_length=200)
    gender=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    phone_no=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    pin=models.CharField(max_length=200)
    post=models.CharField(max_length=200)
    district=models.CharField(max_length=200)
    status=models.CharField(max_length=200)
    USER = models.OneToOneField(User, on_delete=models.CASCADE)




class Complaint(models.Model):
    complaint=models.CharField(max_length=200)
    status=models.CharField(max_length=200)
    replay=models.CharField(max_length=200)
    date=models.DateField()
    ORPHANAGE = models.ForeignKey(Orphanage, on_delete=models.CASCADE)


class Feedback(models.Model):
    feedback=models.CharField(max_length=200)
    date=models.DateField()
    ORPHANAGE = models.ForeignKey(Orphanage, on_delete=models.CASCADE)



class Categories(models.Model):
    categories_name=models.CharField(max_length=200)
    quantity=models.CharField(max_length=200)
    ORPHANAGE = models.ForeignKey(Orphanage, on_delete=models.CASCADE)


class Donate_item(models.Model):
    date=models.DateField()
    quantity=models.CharField(max_length=200)
    DONOR=models.ForeignKey(Donor, on_delete=models.CASCADE)
    CATEGORIES=models.ForeignKey(Categories, on_delete=models.CASCADE)
    status=models.CharField(max_length=100)



class Request(models.Model):
    date=models.DateField()
    DONOR=models.ForeignKey(Donor, on_delete=models.CASCADE)
    CATEGORIES=models.ForeignKey(Categories, on_delete=models.CASCADE)
    status=models.CharField(max_length=100)










