from django.db import models
from Guest.models import *
from Admin.models import *

# Create your models here.
class tbl_electricalservices(models.Model):
    category=models.ForeignKey(tbl_category,on_delete=models.CASCADE)
    serviceprovider=models.ForeignKey(tbl_serviceprovider,on_delete=models.CASCADE)
    service_description=models.CharField(max_length=50)
