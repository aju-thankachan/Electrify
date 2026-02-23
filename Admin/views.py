from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from User.models import *

from django.utils import timezone
from datetime import date
from django.conf import settings
from django.core.mail import send_mail

# Create your views here.
def District(request):
    dis=tbl_district.objects.all()
    if request.method == 'POST':
        districtname = request.POST.get('txt_dname')
        tbl_district.objects.create(district_name=districtname)
        return render(request,'Admin/District.html',{'msg':'Inserted'})
    else:
        return render(request,'Admin/District.html',{'district':dis})

def Category(request):
    cat=tbl_category.objects.all()
    if request.method == 'POST':
        categoryname = request.POST.get('txt_category')
        tbl_category.objects.create(category_name=categoryname)
        return render(request,'Admin/Category.html',{'msg':'Inserted'})
    else:
        return render(request,'Admin/Category.html',{'category':cat})

def AdminReg(request):
    reg=tbl_adminreg.objects.all()
    if request.method == 'POST':
        adminname = request.POST.get('txt_name')
        email = request.POST.get('txt_email')
        password = request.POST.get('txt_psw')
        tbl_adminreg.objects.create(admin_name=adminname,admin_email=email,admin_password=password)
        return render(request,'Admin/AdminRegistration.html',{'msg':'Registered Successfully'})
    else:
        return render(request,'Admin/AdminRegistration.html',{'adminreg':reg})

def deladmin(request,did):
    tbl_adminreg.objects.get(id=did).delete()
    return render(request,'Admin/AdminRegistration.html',{'msg':'Deleted'})

def editadmin(request,eid):
    edit=tbl_adminreg.objects.get(id=eid)
    if request.method == "POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_psw')
        edit.admin_name=name
        edit.admin_email=email
        edit.admin_password=password
        edit.save()
        return render(request,'Admin/AdminRegistration.html',{'msg':'Edited'})
    else:
        return render(request,'Admin/AdminRegistration.html',{'editAdmin':edit})

def delDistrict(request,dist_did):
    tbl_district.objects.get(id=dist_did).delete()
    return render(request,'Admin/District.html',{'msg':'Deleted'})

def editDistrict(request,dist_eid):
    edit=tbl_district.objects.get(id=dist_eid)
    if request.method == "POST":
        name=request.POST.get('txt_dname')
        edit.district_name=name
        edit.save()
        return render(request,'Admin/District.html',{'msg':'Edited'})
    else:
        return render(request,'Admin/District.html',{'editDistrict':edit})

def delCategory(request,cat_did):
    tbl_category.objects.get(id=cat_did).delete()
    return render(request,'Admin/Category.html',{'msg':'Deleted'})

def editCategory(request,cat_eid):
    edit=tbl_category.objects.get(id=cat_eid)
    if request.method == "POST":
        name=request.POST.get('txt_category')
        edit.category_name=name
        edit.save()
        return render(request,'Admin/Category.html',{'msg':'Edited'})
    else:
        return render(request,'Admin/Category.html',{'editCategory':edit})

def Place(request):
    districtdata=tbl_district.objects.all()
    placedata=tbl_place.objects.all()
    if request.method == 'POST':
        district=tbl_district.objects.get(id=request.POST.get("select_district"))
        placename = request.POST.get('txt_pname')
        tbl_place.objects.create(place_name=placename,district=district)
        return render(request,'Admin/Place.html',{'msg':'Data Inserted'})
    else:
        return render(request,'Admin/Place.html',{'districtdata':districtdata,'placedata':placedata})

def delPlace(request,place_did):
    tbl_place.objects.get(id=place_did).delete()
    return render(request,'Admin/Place.html',{'msg':'Place Deleted'})

def editPlace(request,place_eid):
    districtdata=tbl_district.objects.all()
    editplace=tbl_place.objects.get(id=place_eid)
    if request.method == "POST":
        district=tbl_district.objects.get(id=request.POST.get("select_district"))
        name=request.POST.get('txt_pname')
        editplace.place_name=name
        editplace.district=district
        editplace.save()
        return render(request,'Admin/Place.html',{'msg':'Edited'})
    else:
        return render(request,'Admin/Place.html',{'editPlace':editplace,'districtdata':districtdata})

def sellerview(request):
    seller=tbl_seller.objects.all()
    acceptedlist=tbl_seller.objects.filter(seller_status=1)
    rejectedlist=tbl_seller.objects.filter(seller_status=2)
    return render(request,"Admin/SellerList.html",{'seller':seller, 'acceptedlist':acceptedlist, 'rejectedlist':rejectedlist})

def userview(request):
    users=tbl_user.objects.filter(user_status=0)
    acceptedusers=tbl_user.objects.filter(user_status=1)
    rejectedusers=tbl_user.objects.filter(user_status=2)
    return render(request,"Admin/UserList.html",{'users':users, 'acceptedusers':acceptedusers, 'rejectedusers':rejectedusers})

def acceptuser(request,aid):
    data=tbl_user.objects.get(id=aid)
    data.user_status=1
    data.save()
    return render(request,'Admin/UserList.html',{'msg':"accepted"})

def rejectuser(request,rid):
    data=tbl_user.objects.get(id=rid)
    data.user_status=2
    data.save()
    return render(request,'Admin/UserList.html',{'msg':"rejected"})

def acceptseller(request,aid):
    data=tbl_seller.objects.get(id=aid)
    data.seller_status=1
    data.save()
    return render(request,'Admin/SellerList.html',{'msg':"accepted"})

def rejectseller(request,rid):
    data=tbl_seller.objects.get(id=rid)
    data.seller_status=2
    data.save()
    return render(request,'Admin/SellerList.html',{'msg':"rejected"})

def adminhome(request):
    admindata=tbl_adminreg.objects.get(id=request.session['aid'])
    return render(request,'Admin/AdminHome.html',{'Data':admindata})

def viewcomplaint(request):
    complaintdata=tbl_complaint.objects.filter(complaint_status=0)
    replied=tbl_complaint.objects.filter(complaint_status=1)
    return render(request,'Admin/ViewComplaint.html',{'data':complaintdata,'replied':replied})

def reply(request,cid):
    compdata=tbl_complaint.objects.get(id=cid)
    if request.method == "POST":
        reply=request.POST.get("txt_reply")
        compdata.complaint_reply=reply
        compdata.complaint_status=1
        compdata.save()
        return render(request,'Admin/ViewComplaint.html',{'msg':"Reply Submitted"})
    else:
        return render(request,'Admin/Reply.html')

def serviceproviderlist(request):
    serviceprovider=tbl_serviceprovider.objects.filter(serviceprovider_status=0)
    acceptedlist=tbl_serviceprovider.objects.filter(serviceprovider_status=1)
    rejectedlist=tbl_serviceprovider.objects.filter(serviceprovider_status=2)
    return render(request,"Admin/ServiceProviderList.html",{'serviceprovider':serviceprovider, 'acceptedlist':acceptedlist, 'rejectedlist':rejectedlist})

def acceptserviceprovider(request,aid):
    data=tbl_serviceprovider.objects.get(id=aid)
    data.serviceprovider_status=1
    data.save()
    email=data.serviceprovider_email
    send_mail(
        'Respected Sir/Madam ',#subject
        "\rYour request was accepted because you are identified."
        "\rYou can now login to our Electrify platform as a Service Provider."
        "\r By"
        "\r elctrify" ,#body
        settings.EMAIL_HOST_USER,
        [email],
    )
    return render(request,'Admin/ServiceProviderList.html',{'msg':"accepted"})

def rejectserviceprovider(request,rid):
    data=tbl_serviceprovider.objects.get(id=rid)
    data.serviceprovider_status=2
    data.save()
    return render(request,'Admin/ServiceProviderList.html',{'msg':"rejected"})

def logout(request):
   del request.session['aid']
   return redirect("Guest:guesthome")