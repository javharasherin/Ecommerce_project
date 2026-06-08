from django.db import models
from products.models import Product
# Create your models here.

class CartItem(models.Model):
    Product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.IntegerField(default=1)
