from django.db import models
from Admin.models import *

# Create your models here.
class tbl_user(models.Model):
    user_name=models.CharField(max_length=50)
    user_gender=models.CharField(max_length=50)
    contact_number=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    user_password=models.CharField(max_length=50)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    address=models.CharField(max_length=50)
    image=models.FileField(upload_to='Assets/UserDocs/')
    user_status=models.IntegerField(default=0)


class tbl_seller(models.Model):
    user_name=models.CharField(max_length=50)
    contact_number=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    estd_date=models.CharField(max_length=50)
    license_number=models.CharField(max_length=50)
    owner_name=models.CharField(max_length=50)
    license_proof=models.FileField(upload_to='Assets/SellerDocs/')
    owner_proof=models.FileField(upload_to='Assets/SellerDocs/')
    seller_status=models.IntegerField(default=0)

class tbl_serviceprovider(models.Model):
    serviceprovider_name=models.CharField(max_length=50)
    serviceprovider_email=models.CharField(max_length=50)
    serviceprovider_contact=models.CharField(max_length=50)
    serviceprovider_address=models.CharField(max_length=50)
    serviceprovider_photo=models.FileField(upload_to='Assets/ProviderDocs/')
    serviceprovider_proof=models.FileField(upload_to='Assets/ProviderDocs/')
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    serviceprovider_password=models.CharField(max_length=50)
    serviceprovider_status=models.IntegerField(default=0)