from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name="اسم القسم")
    icon = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="أيقونة القسم")
    order = models.PositiveIntegerField(default=0, verbose_name="الترتيب")

    class Meta:
        verbose_name = "قسم"
        verbose_name_plural = "الأقسام"
        ordering = ['order']

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="القسم")
    name = models.CharField(max_length=255, verbose_name="اسم الخدمة")
    description = models.TextField(verbose_name="وصف الخدمة", blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر")
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="السعر قبل الخصم")
    image = models.ImageField(upload_to='products/', verbose_name="صورة الخدمة")
    is_available = models.BooleanField(default=True, verbose_name="متاح")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "خدمة"
        verbose_name_plural = "الخدمات"

    def __str__(self):
        return self.name

class Testimonial(models.Model):
    client_name = models.CharField(max_length=100, verbose_name="اسم العميل")
    rating = models.PositiveIntegerField(default=5, verbose_name="التقييم (1-5)")
    comment = models.TextField(verbose_name="التعليق")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "رأي عميل"
        verbose_name_plural = "آراء العملاء"

    def __str__(self):
        return self.client_name

class Banner(models.Model):
    title = models.CharField(max_length=200, blank=True, verbose_name="العنوان")
    image = models.ImageField(upload_to='banners/', verbose_name="صورة البانر")
    link = models.URLField(blank=True, verbose_name="رابط التوجيه")
    order = models.PositiveIntegerField(default=0, verbose_name="الترتيب")

    class Meta:
        verbose_name = "بانر"
        verbose_name_plural = "البانرات"
        ordering = ['order']

class SiteSetting(models.Model):
    site_name = models.CharField(max_length=200, default="أبو سهيل للخدمات الإلكترونية", verbose_name="اسم الموقع")
    logo = models.ImageField(upload_to='settings/', verbose_name="الشعار", blank=True, null=True)
    
    # Appearance Customization
    primary_color = models.CharField(max_length=7, default="#1e3a8a", verbose_name="اللون الأساسي (Hex)")
    secondary_color = models.CharField(max_length=7, default="#f8fafc", verbose_name="لون الخلفية (Hex)")
    hero_title = models.CharField(max_length=255, default="أهلاً بك في متجرنا", verbose_name="عنوان الترحيب الرئيسي")
    hero_subtitle = models.TextField(default="نقدم أفضل الخدمات الإلكترونية بأعلى جودة", verbose_name="النص الترحيبي الفرعي")
    hero_background = models.ImageField(upload_to='settings/', verbose_name="صورة خلفية القسم الرئيسي", blank=True, null=True)
    
    # Contact & Social
    whatsapp = models.CharField(max_length=20, verbose_name="رقم الواتساب")
    email = models.EmailField(blank=True, verbose_name="البريد الإلكتروني")
    facebook = models.URLField(blank=True, verbose_name="فيسبوك")
    twitter = models.URLField(blank=True, verbose_name="تويتر (X)")
    instagram = models.URLField(blank=True, verbose_name="انستقرام")
    footer_text = models.TextField(blank=True, verbose_name="نص التذييل")

    class Meta:
        verbose_name = "إعدادات الموقع"
        verbose_name_plural = "إعدادات الموقع"

    def __str__(self):
        return self.site_name

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'قيد الانتظار'),
        ('completed', 'مكتمل'),
        ('cancelled', 'ملغي'),
    )
    full_name = models.CharField(max_length=255, verbose_name="الاسم الكامل")
    phone_number = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="إجمالي السعر")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="حالة الطلب")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الطلب")

    class Meta:
        verbose_name = "طلب"
        verbose_name_plural = "الطلبات"

    def __str__(self):
        return f"طلب #{self.id} - {self.full_name}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="الخدمة")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر")
    quantity = models.PositiveIntegerField(default=1, verbose_name="الكمية")

    def __str__(self):
        return f"{self.product.name} (x{self.quantity})"
