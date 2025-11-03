from django.db import models
from django.core.validators import RegexValidator

class Contact(models.Model):
    last_name = models.CharField("Фамилия", max_length=100)
    first_name = models.CharField("Имя", max_length=100)
    middle_name = models.CharField("Отчество", max_length=100, blank=True, null=True)
    
    phone_regex = RegexValidator(regex=r'^\+?\d{7,15}$', message="Телефон: +79991234567")
    phone = models.CharField("Телефон", validators=[phone_regex], max_length=17, unique=True)
    
    email = models.EmailField("E-mail")
    photo = models.ImageField("Фото", upload_to='photos/', blank=True, null=True)
    birth_date = models.DateField("Дата рождения", null=True, blank=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.last_name} {self.first_name}"