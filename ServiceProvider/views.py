from django.shortcuts import render,redirect
from Guest.models import *
from ServiceProvider.models import *
from User.models import *

# Create your views here.
def serviceproviderhome(request):
    userdata=tbl_serviceprovider.objects.get(id=request.session['sid'])
    return render(request,'ServiceProvider/ServiceProviderHome.html',{'Data':userdata})

def myprofile(request):
    profiledata=tbl_serviceprovider.objects.get(id=request.session['sid'])
    return render(request,'ServiceProvider/MyProfile.html',{'profile':profiledata})

def editprofile(request):
    editprofile=tbl_serviceprovider.objects.get(id=request.session['sid'])
    if request.method=="POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")

        editprofile.serviceprovider_name=name
        editprofile.serviceprovider_email=email
        editprofile.serviceprovider_contact=contact
        editprofile.serviceprovider_address=address
        editprofile.save()
        return render(request,"ServiceProvider/MyProfile.html",{'msg':"Updated"})
    else:
        return render(request,"ServiceProvider/EditProfile.html",{'editprofile':editprofile})

def changepassword(request):
   userdata=tbl_serviceprovider.objects.get(id=request.session['sid'])
   dbpass=userdata.serviceprovider_password
   if request.method=="POST":
      old=request.POST.get("txt_password")
      new=request.POST.get("new_password")
      confirm=request.POST.get("confirm_password")
      if old==dbpass:
         if new==confirm:
            userdata.serviceprovider_password=new
            userdata.save()
            return render(request,"ServiceProvider/MyProfile.html",{'msg':"Password Updated"})
         else:
            return render(request,"ServiceProvider/ChangePassword.html",{'msg':"Invalid Password"})
      else:
         return render(request,"ServiceProvider/ChangePassword.html",{'msg':"Invalid Password"})
      
   else:
      return render(request,"ServiceProvider/ChangePassword.html",{'data':userdata})



def myservices(request):
    userdata=tbl_serviceprovider.objects.get(id=request.session['sid'])
    categorydata=tbl_category.objects.all()
    servicedata=tbl_electricalservices.objects.filter(serviceprovider=request.session['sid'])
    if request.method == 'POST':
        category=tbl_category.objects.get(id=request.POST.get("select_category"))
        serviceprovider=tbl_serviceprovider.objects.get(id=request.session['sid'])
        servicedescription = request.POST.get('txt_description')

        tbl_electricalservices.objects.create(category=category,serviceprovider=serviceprovider,service_description=servicedescription)
        return render(request,'ServiceProvider/MyServices.html',{'msg':'Service Inserted Successfully'})
    else:
        return render(request,'ServiceProvider/MyServices.html',{'categorydata':categorydata,'servicedata':servicedata,'Data':userdata})


def delService(request,service_did):
    tbl_electricalservices.objects.get(id=service_did).delete()
    return render(request,'ServiceProvider/MyServices.html',{'msg':'Service Deleted Successfully'})

def viewservicerequests(request):
    userdata=tbl_serviceprovider.objects.get(id=request.session['sid'])
    servicerequests=tbl_booking.objects.filter(booking_status=0,serviceprovider_id=request.session['sid']).order_by('-id')
    acceptedlist=tbl_booking.objects.filter(booking_status=1,serviceprovider_id=request.session['sid'])
    rejectedlist=tbl_booking.objects.filter(booking_status=2,serviceprovider_id=request.session['sid'])
    return render(request,"ServiceProvider/ViewServiceRequests.html",{'servicerequests':servicerequests, 'acceptedlist':acceptedlist, 'rejectedlist':rejectedlist,'Data':userdata})

def acceptservice(request,aid):
    data=tbl_booking.objects.get(id=aid)
    data.booking_status=1
    data.save()
    return render(request,'ServiceProvider/ViewServiceRequests.html',{'msg':"accepted"})

def rejectservice(request,rid):
    data=tbl_booking.objects.get(id=rid)
    data.booking_status=2
    data.save()
    return render(request,'ServiceProvider/ViewServiceRequests.html',{'msg':"rejected"})

def logout(request):
   del request.session['sid']
   return redirect("Guest:guesthome")