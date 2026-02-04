from django.db import models
from Guest.models import *
# Create your models here.

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=50)
    complaint_content=models.CharField(max_length=50)
    complaint_date=models.DateField(auto_now_add=True)
    complaint_reply=models.CharField(max_length=50,null=True)
    complaint_status=models.IntegerField(default=0)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    
class tbl_booking(models.Model):
    booking_date=models.DateField(auto_now_add=True)
    booking_todate=models.DateField()
    booking_description=models.CharField(max_length=50)
    category=models.ForeignKey(tbl_category,on_delete=models.CASCADE)
    serviceprovider=models.ForeignKey(tbl_serviceprovider,on_delete=models.CASCADE)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    booking_status=models.IntegerField(default=0)

