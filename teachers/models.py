from django.db import models

# Create your models here.
class Teacher(models.Model):
    name=models.CharField(max_length=100)
    subject=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    image=models.ImageField(upload_to='teachers/',blank=True,null=True)

    def __str__(self):
      return self.name
 