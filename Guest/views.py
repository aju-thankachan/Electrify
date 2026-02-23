from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *


# Create your views here.

def newuser(request):
    
    placedata=tbl_place.objects.all()
    districtdata=tbl_district.objects.all()
    if request.method=="POST":
        name=request.POST.get("txt_name")
        gender=request.POST.get("gender")
        contact=request.POST.get("txt_contact")
        email=request.POST.get("txt_email")
        password=request.POST.get("txt_password")
        place=tbl_place.objects.get(id=request.POST.get("sel_place"))
        address=request.POST.get("txt_address")
        image=request.FILES.get("image")
        tbl_user.objects.create(user_name=name,user_gender=gender,contact_number=contact,user_email=email,user_password=password,
        place=place,address=address,image=image)
        return render(request,"Guest/NewUser.html",{'msg':"record inserted"})
    else:
        return render(request,"Guest/NewUser.html",{'placedata':placedata,'districtdata':districtdata})


def AjaxPlace(request):
    districtid=request.GET.get('did')
    placedata=tbl_place.objects.filter(district=districtid)
    return render(request,'Guest/Ajaxplace.html',{'placedata':placedata})

def newseller(request):
    placedata=tbl_place.objects.all()
    districtdata=tbl_district.objects.all()
    if request.method=="POST":
        name=request.POST.get("txt_name")
        contact=request.POST.get("txt_number")
        email=request.POST.get("txt_email")
        password=request.POST.get("txt_password")
        place=tbl_place.objects.get(id=request.POST.get("sel_place"))
        estd_date=request.POST.get("estd_date")
        license_number=request.POST.get("txt_license")
        owner_name=request.POST.get("txt_owner")
        license_proof=request.FILES.get("license")
        owner_proof=request.FILES.get("owner")
        tbl_seller.objects.create(user_name=name,contact_number=contact,user_email=email,password=password,place=place,estd_date=estd_date,
        license_number=license_number,owner_name=owner_name,license_proof=license_proof,owner_proof=owner_proof)
        return render(request,"Guest/NewSeller.html",{'msg':"Record inserted"})
    else:
        return render(request,"Guest/NewSeller.html",{'placedata':placedata,'districtdata':districtdata})

def login(request):
    if request.method == 'POST':
        email = request.POST.get('txt_email')
        password = request.POST.get('txt_password')

        usercount=tbl_user.objects.filter(user_email=email,user_password=password).count()
        admincount=tbl_adminreg.objects.filter(admin_email=email,admin_password=password).count()
        serviceprovidercount=tbl_serviceprovider.objects.filter(serviceprovider_email=email,serviceprovider_password=password,serviceprovider_status=1).count()

        if usercount >0:
            userdata=tbl_user.objects.get(user_email=email,user_password=password)
            request.session['uid']=userdata.id
            return redirect("User:HomePage")

        elif serviceprovidercount >0:
            serviceproviderdata=tbl_serviceprovider.objects.get(serviceprovider_email=email,serviceprovider_password=password)
            request.session['sid']=serviceproviderdata.id
            return redirect("ServiceProvider:serviceproviderhome")
            
        elif admincount>0:
            admindata=tbl_adminreg.objects.get(admin_email=email,admin_password=password)
            request.session['aid']=admindata.id
            return redirect("Admin:AdminHome")
        else:
            return render(request,'Guest/Login.html',{'msg':"Login Failed"})
    else:
        return render(request,'Guest/Login.html')

def serviceprovider(request):
    placedata=tbl_place.objects.all()
    districtdata=tbl_district.objects.all()
    if request.method == 'POST':
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_number")
        address=request.POST.get("txt_address")
        photo=request.FILES.get("photo")
        proof=request.FILES.get("proof")
        place=tbl_place.objects.get(id=request.POST.get("pro_place"))
        password=request.POST.get("txt_password")
        
        tbl_serviceprovider.objects.create(serviceprovider_name=name,serviceprovider_email=email,serviceprovider_contact=contact,serviceprovider_address=address,serviceprovider_photo=photo,
        serviceprovider_proof=proof,place=place,serviceprovider_password=password)
        return render(request,"Guest/ServiceProvider.html",{'msg':"Record inserted"})
    else:
        return render(request,"Guest/ServiceProvider.html",{'placedata':placedata,'districtdata':districtdata})

def guesthome(request):
    return render(request,'Guest/index.html')