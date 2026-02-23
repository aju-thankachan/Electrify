from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from User.models import *
from ServiceProvider.models import *

# Create your views here.
def homepage(request):
    if 'uid' not in request.session:
      return redirect("Guest:login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        return render(request,'User/HomePage.html',{'Data':userdata})

def myprofile(request):
    if 'uid' not in request.session:
      return redirect("Guest:login")
    else:
        profiledata=tbl_user.objects.get(id=request.session['uid'])
        return render(request,'User/MyProfile.html',{'profile':profiledata})

def editprofile(request):
    if 'uid' not in request.session:
      return redirect("Guest:login")
    else:
        editprofile=tbl_user.objects.get(id=request.session['uid'])
        if request.method=="POST":
            name=request.POST.get("txt_name")
            email=request.POST.get("txt_email")
            contact=request.POST.get("txt_contact")
            address=request.POST.get("txt_address")

            editprofile.user_name=name
            editprofile.user_email=email
            editprofile.contact_number=contact
            editprofile.address=address
            editprofile.save()
            return render(request,"User/MyProfile.html",{'msg':"Updated"})
        else:
            return render(request,"User/EditProfile.html",{'editprofile':editprofile})

def changepassword(request):
    if 'uid' not in request.session:
      return redirect("Guest:login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        dbpass=userdata.user_password
        if request.method=="POST":
            old=request.POST.get("txt_password")
            new=request.POST.get("new_password")
            confirm=request.POST.get("confirm_password")
            if old==dbpass:
                if new==confirm:
                    userdata.user_password=new
                    userdata.save()
                    return render(request,"User/MyProfile.html",{'msg':"Password Updated"})
                else:
                    return render(request,"User/ChangePassword.html",{'msg':"Invalid Password"})
            else:
                return render(request,"User/ChangePassword.html",{'msg':"Invalid Password"})
            
        else:
            return render(request,"User/ChangePassword.html",{'data':userdata})

def complaint(request):
    if 'uid' not in request.session:
      return redirect("Guest:login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        complaintdata=tbl_complaint.objects.all()
        if request.method=="POST":
            title=request.POST.get("txt_title")
            content=request.POST.get("txt_content")
            tbl_complaint.objects.create(complaint_title=title,complaint_content=content,user=userdata)
            return render(request,"User/HomePage.html",{'msg':"Complaint Submitted"})
        else:
            return render(request,"User/Complaint.html",{'data':complaintdata})

def viewserviceprovider(request):
    if 'uid' not in request.session:
      return redirect("Guest:login")
    else:
        if 'uid' not in request.session:
            return redirect("Guest:Login")
        else:
            acceptedlist=tbl_serviceprovider.objects.filter(serviceprovider_status=1)
            return render(request,'User/ViewServiceProvider.html',{'acceptedlist':acceptedlist})

def sentrequest(request,sid):
    userdata=tbl_user.objects.get(id=request.session['uid'])
    serviceprovider=tbl_serviceprovider.objects.get(id=sid)
    categorydata=tbl_electricalservices.objects.filter(serviceprovider_id=sid)
    if request.method == 'POST':
        bookingtodate = request.POST.get('txt_bookingtodate')
        category=tbl_category.objects.get(id=request.POST.get("select_category"))
        bookingdescription = request.POST.get('txt_description')
        tbl_booking.objects.create(booking_todate=bookingtodate,booking_description=bookingdescription,category=category,serviceprovider=serviceprovider,user=userdata)
        return render(request,'User/Request.html',{'msg':'Request Submitted Successfully'})
    else:
        return render(request,'User/Request.html',{'categorydata':categorydata})

def logout(request):
   del request.session['uid']
   return redirect("Guest:guesthome")

def contact(request):
    if 'uid' not in request.session:
      return redirect("Guest:login")
    else:
        return render(request,'User/Contact.html')

def viewproviderdetails(request,sid):
    if 'uid' not in request.session:
      return redirect("Guest:login")
    else:
        providerdata=tbl_serviceprovider.objects.get(id=sid)
        servicedata=tbl_electricalservices.objects.filter(serviceprovider_id=sid)
        return render(request,'User/ViewProviderDetails.html',{'provider':providerdata,'services':servicedata})
