from ServiceProvider import views
from django.urls import path
app_name="ServiceProvider"

urlpatterns = [
    path('serviceproviderhome',views.serviceproviderhome,name="serviceproviderhome"),
    path('myprofile',views.myprofile,name='myprofile'),
    path('editprofile',views.editprofile,name='editprofile'),
    path('changepassword',views.changepassword,name='changepassword'),

    path('myservices',views.myservices,name='myservices'),
    path('delservices<int:service_did>', views.delService, name='delservice'),
    path('viewservicerequests',views.viewservicerequests,name='viewservicerequests'),
    path('acceptservice/<int:aid>',views.acceptservice,name="acceptservice"),
    path('rejectservice/<int:rid>',views.rejectservice,name="rejectservice"),
    path('logout',views.logout,name="logout"),
]