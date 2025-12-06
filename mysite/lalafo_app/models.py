from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)
    category_image = models.ImageField(upload_to='image_category')

    def __str__(self):
        return self.category_name



class Product(models.Model):
    product_name = models.CharField(max_length=64)
    price = models.PositiveSmallIntegerField()
    phone = PhoneNumberField()
    discription = models.TextField()
    product_type = models.BooleanField()
    created_date = models.DateTimeField(auto_now_add=True)
    product_image = models.ImageField(upload_to= 'product_image')

    def __str__(self):
        return self.product_name

