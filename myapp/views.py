import random
import smtplib
from datetime import datetime
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import User, Group
from django.core.exceptions import ObjectDoesNotExist
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect


# Create your views here.
from myapp.models import *


def loginget(request):
    return render(request,'login.html')

def loginpost(request):
    if request.method =='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            print("1")
            print(user.groups)
            login(request,user)
            if user.is_superuser:
                return redirect('/myapp/adminhome/')
            elif user.groups.filter(name="Orphanage").exists():
                return redirect('/myapp/orphanagehome/')
            elif user.groups.filter(name="Donor").exists() and Donor.objects.get(USER=user).status == "approved":

                return redirect('/myapp/donorhome/')
            else:
                return redirect('/myapp/loginget/')
        else:
            messages.warning(request, "The email or password is wrong")

            return redirect('/myapp/loginget/')
    else:
        return render(request,'login.html')


def logout_get(request):
    logout(request)
    messages.success(request,"logout successfully")
    return redirect('/myapp/loginget/')




def index(request):
    return render(request,'orpahnaid.html')

def adminhome(request):
    return render(request,'admin/admindashboard.html')

def addorphanage(request):
    return render(request,'admin/addorphanage.html')



def addorphanage_post(request):
    orphanagename=request.POST['orphanage_name']
    established_year=request.POST['established_year']
    email=request.POST['email']
    contactno=request.POST['contact_number']
    regitation_num=request.POST['registration_number']
    place=request.POST['place']
    post = request.POST['pin']
    pin=request.POST['post']
    district=request.POST['district']
    state=request.POST['state']

    import random
    new_pass=random.randint(0000,9999)
    server=smtplib.SMTP('smtp.gmail.com',587)
    server.starttls()
    server.login("safedore3@gmail.com", "yqqlwlyqbfjtewam")
    to=email
    subject='Orphanaid username password'
    body="your new pasword"+" "+str(new_pass)+' '+"your username"+ " " +email
    msg = f"Subject: {subject}\n\n{body}"
    server.sendmail("s@gmail.com", to, msg)
    server.quit()



    user=User.objects.create(username=email, password=make_password(new_pass))
    user.groups.add(Group.objects.get(name='Orphanage'))


    obj=Orphanage()
    obj.orphanagename=orphanagename
    obj.established_year=established_year
    obj.email=email
    obj.contactno=contactno
    obj.regitation_num=regitation_num
    obj.place=place
    obj.post=post
    obj.pin=pin
    obj.state=state
    obj.district=district
    obj.USER=user
    obj.save()
    messages.success(request, "Added successfully.")
    return redirect('/myapp/vieworphanages/')


def vieworphanages(request):
    data=Orphanage.objects.all()
    return render(request, 'admin/vieworphanages.html',{'data':data})



def editorphanage(request,id):
    a=Orphanage.objects.get(id=id)
    return render(request,'admin/editorphanage.html',{'data':a})


def editorphanage_post(request):
    id = request.POST['id']
    orphanagename=request.POST['orphanage_name']
    established_year=request.POST['established_year']
    email=request.POST['email']
    contactno=request.POST['contact_number']
    regitation_num=request.POST['registration_number']
    place=request.POST['place']
    pin = request.POST['post']
    post = request.POST['pin']
    district=request.POST['district']
    state=request.POST['state']

    obj=Orphanage.objects.get(id=id)

    obj.orphanagename=orphanagename
    obj.established_year=established_year
    obj.email=email
    obj.contactno=contactno
    obj.regitation_num=regitation_num
    obj.place=place
    obj.pin = pin
    obj.post=post
    obj.state=state
    obj.district=district
    obj.save()
    messages.success(request, "Added successfully.")
    return redirect('/myapp/vieworphanages/')

def deleteorphange(request,id):
    Orphanage.objects.get(id=id).delete()
    messages.warning(request, "Deleted successfully")
    return redirect('/myapp/vieworphanages/')


def viewmembersadmin(request):
    data=Orphanage_members.objects.filter()
    return render(request, 'admin/viewmemberss.html',{'data':data})



# -----------------------------------------------------------------------------------------------------
def orphanagehome(request):
    return render(request,'orphanage/orphanagehome.html')



def addmembersget(request):
    return render(request,'orphanage/member registration.html')

def addmembers_post(request):
    name = request.POST['name']
    dob = request.POST['dob']
    gender = request.POST['gender']
    photo =request.FILES['photo']
    relative_name = request.POST['relative_name']
    relative_phone = request.POST['relative_phone']
    place = request.POST['place']
    post = request.POST['post']
    pin = request.POST['pin']
    district = request.POST['district']
    state = request.POST['state']

    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, photo)
    path = fs.url(date)

    d=request.user


    obj=Orphanage_members()
    obj.name=name
    obj.DOB=dob
    obj.gender=gender
    obj.photo=path
    obj.relative_name=relative_name
    obj.relative_phone=relative_phone
    obj.place=place
    obj.post=post
    obj.pin=pin
    obj.district=district
    obj.state=state
    obj.ORPHANAGE=Orphanage.objects.get(USER_id=d)
    obj.save()

    messages.success(request, "Added successfully.")
    return redirect('/myapp/viewmembers/')



def viewmembers(request):
    data=Orphanage_members.objects.filter()
    return render(request, 'orphanage/viewmembers.html',{'data':data})

def editomembers(request,id):
    a=Orphanage_members.objects.get(id=id)
    return render(request,'orphanage/editmembers.html',{'data':a})


def editmembers_post(request):
    name = request.POST['name']
    dob = request.POST['dob']
    gender = request.POST['gender']
    relative_name = request.POST['relative_name']
    relative_phone = request.POST['relative_phone']
    place = request.POST['place']
    post = request.POST['post']
    pin = request.POST['pin']
    district = request.POST['district']
    state = request.POST['state']
    id = request.POST['id']

    obj=Orphanage_members.objects.get(id=id)

    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        if photo !="":
            fs = FileSystemStorage()
            date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
            fs.save(date, photo)
            path = fs.url(date)
            obj.photo = path



    obj.name=name
    obj.DOB=dob
    obj.gender=gender
    obj.relative_name=relative_name
    obj.relative_phone=relative_phone
    obj.place=place
    obj.post=post
    obj.pin=pin
    obj.district=district
    obj.state=state
    obj.save()

    messages.success(request, "Added successfully.")
    return redirect('/myapp/viewmembers/')


def deletemembers(request,id):
    Orphanage_members.objects.get(id=id).delete()
    messages.warning(request, "Deleted successfully")
    return redirect('/myapp/viewmembers/')



def viewprofile(request):
        u = request.user
        profile = Orphanage.objects.get(USER=u)
        return render(request, 'orphanage/viewprofile.html', {'data': profile})


def categoriesget(request):
    return render(request, 'orphanage/add_categories.html')


def categories_post(request):
    category_name= request.POST['category_name']
    quantity =request.POST['quantity']

    d = request.user

    obj=Categories()
    obj.categories_name=category_name
    obj.quantity=quantity
    obj.ORPHANAGE=Orphanage.objects.get(USER_id=d)
    obj.save()

    messages.success(request, "Added successfully.")
    return redirect('/myapp/viewcategories/')


def viewcategories(request):
    data=Categories.objects.filter(ORPHANAGE__USER_id=request.user)
    return render(request, 'orphanage/viewcategory.html',{'data':data})

def deletecategories(request,id):
    Categories.objects.get(id=id).delete()
    messages.warning(request, "Deleted successfully")
    return redirect('/myapp/viewcategories/')


def editcategory(request,id):
    a=Categories.objects.get(id=id)
    return render(request,'orphanage/editcategory.html',{'data':a})

def editcategories_post(request):
    category_name = request.POST['category_name']
    quantity = request.POST['quantity']
    id = request.POST['id']


    obj = Categories.objects.get(id=id)


    obj.categories_name = category_name
    obj.quantity = quantity
    obj.save()

    messages.success(request, "Added successfully.")
    return redirect('/myapp/viewcategories/')

def donorhome(request):
    return render(request,'donors/donorhome.html')

def donor_registration(request):
    return render(request,'donors/registration.html')

def donor_view_profile(request):
    return render(request,'donors/view profile donors.html')


def donor_registration_post(request):
    photo=request.FILES['photo']
    name=request.POST['name']
    DOB=request.POST['dob']
    gender=request.POST['gender']
    email=request.POST['email']
    phone=request.POST['phone']
    place=request.POST['place']
    pin=request.POST['pin']
    post=request.POST['post']
    district=request.POST['district']
    password=request.POST['password']
    confirm_password=request.POST['confirm_password']

    print(password)


    if password==confirm_password:
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, photo)
        path = fs.url(date)

        user = User.objects.create(username=email, password=make_password(password))
        user.groups.add(Group.objects.get(name='Donor'))

        obj = Donor()
        obj.photo = path
        obj.name = name
        obj.DOB=DOB
        obj.gender=gender
        obj.email=email
        obj.phone_no=phone
        obj.place=place
        obj.pin=pin
        obj.post=post
        obj.district=district
        obj.password=password
        obj.USER = user
        obj.status='pending'
        obj.save()
        messages.success(request, "Registered successfully.")

        return redirect('/myapp/loginget/')
    else:
        messages.success(request, "password mismatch")

        return redirect('/myapp/donor_registration/')


def approvedonors(request,id):
    Donor.objects.filter(id=id).update(status='approved')
    messages.success(request, "Approved successfully.")
    return redirect('/myapp/view_donors/')

def rejecteddonors(request,id):
    Donor.objects.filter(id=id).update(status='rejected')
    messages.success(request, "Rejected successfully.")
    return redirect('/myapp/view_donors/')


def approved_donors_get(request):
    data=Donor.objects.filter(status='approved')
    return render(request, 'admin/view approved.html',{'data':data})


def rejected_donors_get(request):
    data=Donor.objects.filter(status='rejected')
    return render(request, 'admin/view rejected.html',{'data':data})




def view_donors(request):
    a=Donor.objects.all()
    return render(request, 'admin/viewdonors.html', {'data':a})


def donorvieworphanages(request):
    data=Orphanage.objects.all()
    return render(request, 'donors/donorvieworphanage.html',{'data':data})

def donorviewprofile(request):
    u = request.user
    profile = Donor.objects.get(USER=u)
    return render(request, 'donors/view profile donors.html', {'data': profile})

def donor_view_members(request,id):
    data=Orphanage_members.objects.filter(ORPHANAGE_id=id)
    return render(request, 'donors/view members.html',{'data':data})



def editdonor(request,id):
    a=Donor.objects.get(id=id)
    return render(request,'donors/editprofiledono.html',{'data':a})

def donor_editprofile_post(request):
    name=request.POST['name']
    DOB=request.POST['dob']
    gender=request.POST['gender']
    email=request.POST['email']
    phone=request.POST['phone']
    place=request.POST['place']
    pin=request.POST['pin']
    post=request.POST['post']
    district=request.POST['district']

    id = request.POST['id']

    obj = Orphanage_members.objects.get(id=id)




    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        if photo !="":
            fs = FileSystemStorage()
            date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
            fs.save(date, photo)
            path = fs.url(date)
            obj.photo = path
            obj.save()



        obj.name = name
        obj.DOB=DOB
        obj.gender=gender
        obj.email=email
        obj.phone_no=phone
        obj.place=place
        obj.pin=pin
        obj.post=post
        obj.district=district
        obj.save()
        messages.success(request, "Registered successfully.")

        return redirect('/myapp/donorviewprofile/')


def view_categories(request):
     data = Categories.objects.all()
     return render(request, 'donors/categories.html', {'data': data})

























def send_complaint(request):
    return render(request,'orphanage/complaints.html')



def donate_categoriesget(request):
    a = Categories.objects.all()
    return render(request, 'donors/donate_category.html', {'data': a})

def donate_categories_post(request):
    item=request.POST['category']
    quantity = request.POST['quantity']
    # id=request.POST['id']
    # print(id,'hloooooo')
    c=Categories.objects.get(id=item)
    d=request.user

    obj = Donate_item()
    obj.date=datetime.now().today()
    obj.quantity = quantity
    obj.CATEGORIES=c
    obj.status = 'pending'
    obj.DONOR=Donor.objects.get(USER_id=d)

    obj.save()

    messages.success(request, "Added successfully.")
    return redirect('/myapp/donor_view_request/')



def donor_view_request(request):
    data=Donate_item.objects.all()
    return render(request, 'donors/view request.html',{'data':data})



def orphanage_view_request(request):
    data=Donate_item.objects.filter(CATEGORIES__ORPHANAGE__USER_id=request.user)
    return render(request, 'orphanage/DONOR REQUESTS.html',{'data':data})

def approverequest(request,id):
    Donate_item.objects.filter(id=id).update(status='approved')
    messages.success(request, "Approved successfully.")
    return redirect('/myapp/orphanage_view_request/')

def rejectedrequest(request,id):
    Donate_item.objects.filter(id=id).update(status='rejected')
    messages.success(request, "Rejected successfully.")
    return redirect('/myapp/orphanage_view_request/')


def approved_request_get(request):
    data=Donate_item.objects.filter(status='approved')
    return render(request, 'orphanage/view approved donations.html',{'data':data})


def rejected_request_get(request):
    data=Donate_item.objects.filter(status='rejected')
    return render(request, 'orphanage/view rejected donations.html',{'data':data})


def orphanage_complaint(request):
    return render(request,"orphanage/complaints.html")

def complaint_post(request):
    complaint=request.POST['textarea']

    obj=Complaint()
    obj.complaint=complaint
    obj.date=datetime.now().today()
    obj.ORPHANAGE_id=Orphanage.objects.get(USER_id=request.user).id
    obj.replay='pending'
    obj.status='pending'
    obj.save()
    return redirect('/myapp/orphanagehome/')



def admin_view_complaint(request):
    d=Complaint.objects.all()
    return render(request,'admin/view_complaints.html',{'data':d})

def admin_reply_complaint_get(request,id):
    return render(request,'admin/sent_reply.html',{'id':id})

def admin_reply_complaint_post(request):
    reply=request.POST['textarea']
    id=request.POST['id']

    d=Complaint.objects.get(id=id)
    d.replay=reply
    d.status='replied'
    d.save()
    return redirect('/myapp/admin_view_complaint')

def orphanage_view_reply(request):
    d=Complaint.objects.filter(ORPHANAGE__USER_id=request.user)
    return render(request,'orphanage/view replay.html',{'data':d})

def orphanage_send_feedback_get(request):
    return render(request,"orphanage/sent_feedback.html")

def orphanage_send_feedback_post(request):
    fedback=request.POST['textarea']

    obj=Feedback()
    obj.feedback=fedback
    obj.date=datetime.now().today()
    obj.ORPHANAGE_id=Orphanage.objects.get(USER_id=request.user).id
    obj.save()
    return redirect('/myapp/orphanagehome/')


def admin_view_feedback(request):
    d=Feedback.objects.all()
    return render(request,'admin/view_feedback.html',{'data':d})


def changepassword_get(request):
    return render(request, 'change_password.html')

def changepassword_post(request):
    Current_Password = request.POST['old_password']
    New_Password = request.POST['new_password']
    Confirm_Password = request.POST['confirm_password']

    if check_password(Current_Password, request.user.password):
        if New_Password == Confirm_Password:
            user = request.user
            user.set_password(New_Password)
            user.save()
            logout(request)
            messages.success(request, 'Password changed successfully.')
            return redirect('/myapp/loginget/')
        else:
            messages.error(request, 'New and Confirm password do not match.')
            return redirect('/myapp/changepassword_get/')
    else:
        messages.error(request, 'Current password is incorrect.')
        return redirect('/myapp/changepassword_get/')


def forgottpassword(request):
    return render(request,'forgotpassword.html')


def forgottpassword_post(request):
    email = request.POST['email']
    print(request.POST)

    try:
        user = User.objects.get(username=email)
    except ObjectDoesNotExist:
        messages.warning(request, 'Email does not exist')
        return redirect('/myapp/loginget/')

    # Generate a temporary password
    password = str(random.randint(1000, 9999))
    user.set_password(password)
    user.save()

    # Send email with new password
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("risstest32@gmail.com", "rgqbdjoetacjvlgp")  # Use environment variables in real apps

        subject = "Password Reset - Orphanaid"
        body = f"Your new temporary password is: {password}"
        message = f"Subject: {subject}\n\n{body}"

        server.sendmail("risstest32@gmail.com", email, message)
        server.quit()

        messages.success(request, 'New password sent to your email.')
    except Exception as e:
        messages.error(request, f"Failed to send email: {str(e)}")

    return redirect('/myapp/loginget/')



def index_get(request):
    return render(request,'admin/index.html')


def index2_get(request):
    return render(request,'orphanage/index2.html')




def view_reports(request):
    data=Donate_item.objects.all()
    return render(request,'admin/view_reports.html',{"data":data})