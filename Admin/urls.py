from Admin import views
from django.urls import path
app_name='Admin'

urlpatterns = [
    path('District', views.District, name='district'),
    path('Category', views.Category, name='category'),
    path('AdminReg', views.AdminReg, name='adminreg'),
    path('Deladmin/<int:did>', views.deladmin, name='deladmin'),
    path('Editadmin/<int:eid>', views.editadmin, name='editadmin'),
    path('DelDistrict/<int:dist_did>', views.delDistrict, name='deldistrict'),
    path('EditDistrict/<int:dist_eid>', views.editDistrict, name='editdistrict'),
    path('DelCategory<int:cat_did>', views.delCategory, name='delcategory'),
    path('EditCategory/<int:cat_eid>', views.editCategory, name='editcategory'),
    path('Place', views.Place, name='place'),
    path('DelPlace<int:place_did>', views.delPlace, name='delplace'),
    path('EditPlace/<int:place_eid>', views.editPlace, name='editplace'),
    path('SellerList',views.sellerview,name="SellerView"),
    path('UserList',views.userview,name="UserView"),
    path('acceptuser/<int:aid>',views.acceptuser,name="acceptuser"),
    path('rejectuser/<int:rid>',views.rejectuser,name="rejectuser"),
    path('acceptseller/<int:aid>',views.acceptseller,name="acceptseller"),
    path('rejectseller/<int:rid>',views.rejectseller,name="rejectseller"),
    path('AdminHome', views.adminhome, name='AdminHome'),
    path('ViewComplaint', views.viewcomplaint, name='viewcomplaint'),
    path('Reply/<int:cid>', views.reply, name='reply'),

    path('serviceproviderlist',views.serviceproviderlist,name="serviceproviderlist"),
    path('acceptserviceprovider/<int:aid>',views.acceptserviceprovider,name="acceptserviceprovider"),
    path('rejectserviceprovider/<int:rid>',views.rejectserviceprovider,name="rejectserviceprovider"),
    path('logout',views.logout,name="logout"),
]