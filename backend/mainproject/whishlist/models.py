from django.db import models
from products.models import Product
# Create your models here.
class Whishlist(models.Model):
    Product=models.ForeignKey(Product,on_delete=models.CASCADE)