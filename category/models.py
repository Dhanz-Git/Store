from django.db import models
import qrcode
from io import BytesIO
from django.core.files import File

# Create your models here.
class store (models.Model):
    name =(models.CharField(max_length=100))
    address = (models.TextField())
    def __str__(self):
        return self.name
class category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
class product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    store=models.ForeignKey(store,on_delete=models.CASCADE,related_name='product')
    category=models.ForeignKey(category,on_delete=models.CASCADE,related_name='product')
    image = models.ImageField(upload_to='product_images/',null=True,blank=True)
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)
    def __str__(self):
        return self.name
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        qr = qrcode.make(f"http://127.0.0.1:8000/api/store/product/{self.id}/")
        buffer = BytesIO()
        qr.save(buffer, format='PNG')
        file_name = f'product_{self.id}.png'
        self.qr_code.save(file_name, File(buffer), save=False)
        super().save(*args, **kwargs)
    