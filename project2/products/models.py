from django.db import models

class Cookie(models.Model):
    COOKIE_CATEGORY_CHOICES = [
    ('choco_chip', 'Chocolate Chip'),
    ('red_velvet', 'Red Velvet'),
    ('double_choco', 'Double Chocolate'),
    ('peanut_butter', 'Peanut Butter'),
    ('oatmeal', 'Oatmeal Raisin'),
    ('sugar', 'Sugar Cookie'),
     ]
    name = models.CharField(max_length=30,verbose_name='title')
    content = models.TextField(null=True,blank=True,verbose_name='description')
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='photos/%y/%m/%d',verbose_name='photo')
    available = models.BooleanField(default=True)
    category = models.CharField(
        max_length=30,
        choices=COOKIE_CATEGORY_CHOICES,
        null=True,
        blank=True,
        verbose_name='Cookie Type'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Cookie"
        verbose_name_plural = "Cookies"
        ordering = ['price']

class Cheesecake(models.Model):
    name = models.CharField(max_length=30)
    content = models.TextField(null=True,blank=True,verbose_name='description')
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='photos/%y/%m/%d',verbose_name='photo')
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Cheesecake"
        verbose_name_plural = "Cheesecakes"
        ordering = ['price']





