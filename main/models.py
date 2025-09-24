from django.db import models


class User(models.Model):
    name = models.CharField(max_length=100)
    salary = models.IntegerField()
    
    def __str__(self):
        return f"{self.name}"


class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.name}"


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.name}"


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default="pending")
    
    def __str__(self):
        return f"{self.name}"


#                          QUERY LAR

# 1.
users = User.objects.all()

# 2.
users_a = User.objects.filter(name__startswith="A")

# 3.
names = User.objects.values_list("name", flat=True)

# 4.
categories = Category.objects.order_by("name")

# 5.
expensive_product = Product.objects.order_by("-price").first()

# 6.
first_order = Order.objects.first()

# 7.
count = User.objects.count()

# 8.
last_users = User.objects.order_by("-id")[:7]

# 9.
top_users = User.objects.order_by("-salary")[:5]

# 10.
Order.objects.filter(status="pending").update(status="done")
