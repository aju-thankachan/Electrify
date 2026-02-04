from django.urls import path
from Guest import views
app_name="Guest"

urlpatterns = [
    path('NewUser',views.newuser,name="NewUser"),
    path('AjaxPlace/',views.AjaxPlace,name='AjaxPlace'),
    path('NewSeller',views.newseller,name="NewSeller"),
    path('Login',views.login,name="login"),
    path('serviceprovider',views.serviceprovider,name="serviceprovider"),
    path('guesthome',views.guesthome,name="guesthome"),
]