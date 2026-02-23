from User import views
from django.urls import path
app_name="User"

urlpatterns = [
    path('HomePage',views.homepage,name="HomePage"),
    path('MyProfile',views.myprofile,name='myprofile'),
    path('EditProfile',views.editprofile,name='editprofile'),
    path('ChangePassword',views.changepassword,name='changepassword'),
    path('Complaint',views.complaint,name='complaint'),

    path('viewserviceprovider',views.viewserviceprovider,name='viewserviceprovider'),
    path('sentrequest/<int:sid>',views.sentrequest,name='sentrequest'),
    path('logout',views.logout,name="logout"),
    path('Contact',views.contact,name='contact'),
    path('viewproviderdetails/<int:sid>',views.viewproviderdetails,name='viewproviderdetails'),
]