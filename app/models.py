from django.db import models

# Create your models here.

class Assign(models.Model):
    title = models.CharField(max_length=150)
    image1 = models.ImageField(upload_to="images/")
    image2 = models.ImageField(upload_to="images/")
    image3 = models.ImageField(upload_to="images/")
    status = models.IntegerField()
    date1 = models.DateField(auto_created="now")
    date2 = models.DateField(auto_created="now")

    def __str__(self):
        return self.title



class DataVidget(models.Model):
    image = models.ImageField(upload_to="images/")
    title = models.CharField(max_length=150)
    descraption1 = models.CharField(max_length=50)
    descraption2 = models.CharField(max_length=250)

    def __str__(self):
        return self.title
    


class AllCategories(models.Model):
    imagecat = models.ImageField(upload_to="images/")
    title = models.CharField(max_length=20)
    
    def __str__(self):
        return self.title



class BlogPage(models.Model):
    image = models.ImageField(upload_to="images/")
    title = models.CharField(max_length=150)
    descraption = models.CharField(max_length=250)
    
    def __str__(self):
        return self.title
    


class Cash(models.Model):
    surname = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    date1 = models.DateField(auto_created="now")
    date2 = models.DateField(auto_created="now")
    prise = models.IntegerField()
    
    def __str__(self):
        return self.name