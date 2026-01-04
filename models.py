from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=0)
    description = models.TextField()
    image = models.ImageField(upload_to='image')
    is_best_seller = models.BooleanField(default=False)
    is_new = models.BooleanField(default=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')

    def __str__(self):
        return self.name


# ✔ مدل ذخیره سفارش با یک کلیک
class ProductOrder(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    size = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} - {self.color} / {self.size}"

#--------------------------------


class Profile(models.Model):
    name = models.CharField(max_length=60)
    phone = models.IntegerField()
    pas = models.CharField(max_length=60)

    def __str__(self):
        return f"{self.name} {self.phone}, {self.pas}"

