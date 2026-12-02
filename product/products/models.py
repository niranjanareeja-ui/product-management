from django.db import models


class Category(models.Model):

    name=models.CharField(max_length=25)

    def __str__(self):

        return self.name

    class Meta:

        verbose_name='Category'
        verbose_name_plural='Category'


class Product(models.Model):

    product_name=models.CharField(max_length=50)

    product_code=models.CharField(max_length=50)

    category=models.ForeignKey('Category',on_delete=models.CASCADE)

    price=models.FloatField()

    stock_quantity=models.IntegerField()

    def __str__(self):

        return self.product_name

    class Meta:

        verbose_name='Product'
        verbose_name_plural='Product'


