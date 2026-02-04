from django.urls import path
from Seller import views
app_name="Seller"

urlpatterns = [
    path('SellerHome',views.sellerhome,name="sellerhome"),
    path('SellerProfile',views.sellerprofile,name='sellerprofile'),
    path('EditProfile',views.editprofile,name='editprofile'),
    path('ChangePassword',views.changepassword,name='changepassword'),
]