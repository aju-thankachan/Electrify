from django.db import models

# Create your models here.
class tbl_district(models.Model):
    district_name=models.CharField(max_length=60)
class tbl_category(models.Model):
    category_name=models.CharField(max_length=60)
class tbl_adminreg(models.Model):
    admin_name=models.CharField(max_length=60)
    admin_email=models.CharField(max_length=60)
    admin_password=models.CharField(max_length=60)
class tbl_place(models.Model):
    district=models.ForeignKey(tbl_district,on_delete=models.CASCADE)
    place_name=models.CharField(max_length=60)