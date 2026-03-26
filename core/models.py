from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator


from user.models import CustomUser


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="nomi")
    slug = models.SlugField(max_length=255, unique=True)
    icon = models.TextField(verbose_name="Icon kasi")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Kategoriya "
        verbose_name_plural = "Kategoriyalar"
        ordering = ["name"]


class Addintional(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="qo'shimchasi")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Qo'shimcha "
        verbose_name_plural = "Qo'shimchalari "
        ordering = ["name"]


class Product(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Nomi")
    description = models.TextField(null=True, blank=True, verbose_name="Izohi")
    slug = models.SlugField(max_length=255, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")
    quantity = models.PositiveIntegerField(default=1, verbose_name='Soni')
    addintionals = models.ManyToManyField(Addintional, verbose_name="QO'shimchasi")
    preparation_time = models.IntegerField(
        default=10, verbose_name="Tayyorlanish davri"
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, verbose_name="Kategoriyasi"
    )

    class Meta:
        verbose_name = "Mahsulot "
        verbose_name_plural = "Mahsulotlar "
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_image(self):
        product_images = self.images.all()
        if product_images:
            return product_images[0].image.url
        else:
            return "data:image/png;base64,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"


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name="Mahsulot",
        related_name="images",
    )
    image = models.ImageField(upload_to="products/", verbose_name="Rasmi")
    
    class Meta:
        verbose_name = "Mahsulot Rasni "
        verbose_name_plural = "Mahsulot Rasmlari "
        ordering = ["product"]
        

    def __str__(self):
        return f"{self.product.name}"


class Basket(models.Model):
    user = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, verbose_name="Foydalanuvchi"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.pk} -> {self.user}"

    class Meta:
        verbose_name = "Savat "
        verbose_name_plural = "Savatlar "
        ordering = ["user"]


class Basket_Item(models.Model):
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE, verbose_name="Savat")
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, verbose_name="Mahsulot"
    )
    quantity = models.PositiveIntegerField(default=1, verbose_name="Soni")
    
    class Meta:
        verbose_name = "Savatga Mahsulot "
        verbose_name_plural = "Savatdagi Mahsulotlar "
        ordering = ["basket"]

    def __str__(self):
        return self.product.name


class Comment(models.Model):
    text = models.CharField(max_length=500, verbose_name="Izoh")
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)], verbose_name="Reytingi"
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Mahsulot")
    user = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, verbose_name="Foydalanuvhi")
    time = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqti")
    
    class Meta:
        verbose_name = "Izoh "
        verbose_name_plural = "Izohlar "
        ordering = ["text"]

    def __str__(self):
        return f"{self.user.username} : {self.text}"


class Person(models.Model):
    first_name = models.CharField(max_length=50, verbose_name='Ismi')
    last_name = models.CharField(max_length=50, verbose_name='Familiyasi')
    image = models.ImageField(upload_to="core/", blank=True, null=True, verbose_name='Rasmi')
    phone = models.CharField(max_length=20, verbose_name="Telefon no'meri")
    brith_year = models.DateField(verbose_name="Tug'iligan yili")
    address = models.CharField(max_length=255, verbose_name="Yashash manzili")
    
    class Meta:
        verbose_name = "Inson "
        verbose_name_plural = "Insonlar "
        ordering = ["first_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
