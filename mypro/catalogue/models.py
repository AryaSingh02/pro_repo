from django.db import models

# Create your models here.
from django.db import models

class Product(models.Model):
    AVAILABILTY_CHOICES=[
        ('in_stock','In Stock'),
        ('out_of_stock', 'Out Of Stock'),
        ('pre_order', 'Pre-order'),
    ]
    product_name=models.TextField()
    product_id=models.IntegerField()
    product_image=models.CharField()
    product_availabilty=models.CharField('max_length==100' ,choices=AVAILABILTY_CHOICES,default= 'in_stock',)