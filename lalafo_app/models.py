from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.category_name

class Product(models.Model):
    product_name = models.CharField(max_length=60)
    price = models.PositiveIntegerField()
    phone_number = PhoneNumberField()
    product_type = models.BooleanField()
    description = models.TextField()
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    created_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.product_name