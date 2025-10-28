from django.db import models
from django.contrib.auth import get_user_model


class TimeStampedModel(models.Model):
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		abstract = True


class Category(TimeStampedModel):
	name = models.CharField(max_length=120, unique=True)
	slug = models.SlugField(max_length=140, unique=True, db_index=True)
	image = models.ImageField(upload_to="categories/", blank=True, null=True)

	class Meta:
		ordering = ["name"]

	def __str__(self) -> str:
		return self.name


class Product(TimeStampedModel):
	category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=220, unique=True, db_index=True)
	description = models.TextField(blank=True)
	price = models.DecimalField(max_digits=10, decimal_places=2)
	stock = models.PositiveIntegerField(default=0)
	image = models.ImageField(upload_to="products/", blank=True, null=True)
	is_featured = models.BooleanField(default=False)

	class Meta:
		ordering = ["name"]
		indexes = [
			models.Index(fields=["slug"]),
			models.Index(fields=["is_featured"]),
		]

	def __str__(self) -> str:
		return self.name


User = get_user_model()


class Customer(TimeStampedModel):
	user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="customer")
	phone = models.CharField(max_length=20, blank=True)
	address = models.TextField(blank=True)
	city = models.CharField(max_length=120, blank=True)
	pincode = models.CharField(max_length=20, blank=True)

	def __str__(self) -> str:
		return f"Customer: {self.user.get_username()}"


class CartItem(TimeStampedModel):
	user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="cart_items")
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
	quantity = models.PositiveIntegerField(default=1)

	class Meta:
		unique_together = ("user", "product")

	def __str__(self) -> str:
		return f"{self.quantity} x {self.product.name}"


class Order(TimeStampedModel):
	class Status(models.TextChoices):
		PENDING = "pending", "Pending"
		PROCESSING = "processing", "Processing"
		PAID = "paid", "Paid"
		FAILED = "failed", "Failed"
		CANCELLED = "cancelled", "Cancelled"
		DELIVERED = "delivered", "Delivered"

	user = models.ForeignKey(User, on_delete=models.PROTECT, related_name="orders")
	total_amount = models.DecimalField(max_digits=10, decimal_places=2)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
	payment_id = models.CharField(max_length=120, blank=True, db_index=True)

	def __str__(self) -> str:
		return f"Order #{self.id} - {self.status}"


class OrderItem(models.Model):
	order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
	product = models.ForeignKey(Product, on_delete=models.PROTECT)
	quantity = models.PositiveIntegerField(default=1)
	price = models.DecimalField(max_digits=10, decimal_places=2)

	def line_total(self):
		return self.quantity * self.price

	def __str__(self) -> str:
		return f"{self.product.name} x {self.quantity}"

# Create your models here.
