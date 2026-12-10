from django.shortcuts import render,redirect
from college.models import *
from django.core.files.storage import FileSystemStorage

def studenthome(request):
    return render(request,"college/studenthome.html")

def register(request):
    msg=""
    coursedata=CourseMasterData.objects.all().order_by("coursename")
    collegenamedata=CollegeNameMasterData.objects.all().order_by("collegename")
    print(collegenamedata)

    if request.method=="POST":
        s=StudentRegister()
        s.studentname=request.POST["txtstudentname"]
        s.mobilenumber=request.POST["txtmobilenumber"]
        s.emailid=request.POST["txtemailid"]
        s.courseid_id=request.POST["coursejoined"]
        s.collegeid_id=request.POST["collegename"]
        s.password=request.POST["txtpassword"]
        studentphoto=request.FILES["studentphoto"]
        if studentphoto!="":
            fs=FileSystemStorage()
            fs.save(studentphoto.name,studentphoto)
            s.studentphoto=fs.url(studentphoto)
        s.save()
        msg="Registered successfully"
    
    return render(request,"college/register.html",{"coursedata":coursedata,"msg":msg,"collegenamedata":collegenamedata})
    
def display(request):
    msg=""
    if request.method=="POST": 
        sid=request.POST.get("sid","")
        stdentrecord=StudentRegister.objects.filter(id=sid)
        stdentrecord.delete()
        msg="Record Deleted"
    data=StudentRegister.objects.filter()
    return render(request,"college/display.html",{"data":data,"msg":msg})

def studenthome(request):
    msg=""
    if request.method=="POST":
        sid=request.POST.get("sid","")
        stdentrecord=StudentRegister.objects.filter(id=sid)
        stdentrecord.delete()
        msg="Record Deleted"
    data=StudentRegister.objects.filter()
    return render(request,"college/studenthome.html",{"data":data,"msg":msg})

def search(request):
    msg=""
    data=""
    if request.method=="POST":
        searchid=request.POST.get("txtstudentid","")
        if searchid=="":
            sid=request.POST.get("sid","")
            stdentrecord=StudentRegister.objects.filter(id=sid)
            stdentrecord.delete()
            msg="Record Deleted"
        else:
            data=StudentRegister.objects.filter(id=searchid)
            msg=""
    return render(request,"college/search.html",{"data":data,"msg":msg})


def login(request):
    if request.method=="POST":
        mobile = request.POST.get("txtmobilenumber", "")
        pwd = request.POST.get("txtpassword", "")
        if mobile == "9876543210" and pwd=="admin@123":
            print("am new home")
            return redirect("studenthome1")
        elif StudentRegister.objects.filter(mobilenumber=mobile, password=pwd).exists():
            return redirect("studenthome")
        else:
            return render(request,"college/login.html", {"msg": "Invalid Mobile Number or password"})
    return render(request,"college/login.html")


def changepassword(request):
    if request.method=="POST":
        mobile=request.session["mobilenumber"]
        currentpassword=request.POST.get("txtcurrentpassword","")
        newpassword=request.POST.get("txtnewpassword","")
        confirmnewpassword=request.POST.get("txtconfirmnewpassword","")
        if (newpassword != confirmnewpassword):
            return render(request,"college/changenewpassword.html",{"msg":"New Password"})
        else:
            if (StudentRegister.objects.filter(mobilenumber=mobile,password=currentpassword).exists()):
                data=StudentRegister.objects.filter(mobilenumber=mobile,password=currentpassword)
                data.password=newpassword
                data.update()
        return render(request,"college/changepassword.html",{"msg":"Password changed"})
    else:
        return render(request,"college/changepassword.html",{"msg":"Current Password is Invalid"})
    return render(request,"college/changepassword.html")

def myadmin(request):
    print("am in admin home def")
    return render(request,"college/adminhome.html")

def studenthome1(request):
    print("am in admin home def")
    return render(request,"college/adminhome.html")

def coursedetails(request):
    msg=""
    coursedata=CourseMasterData.objects.all()
    return render(request,"college/coursedetails.html",{"coursedata":coursedata})

def coursemaster(request):
    msg=""
    if request.method=="POST":
        if CourseMasterData.objects.filter(coursename=request.POST["coursename"].upper()).exists():
            msg="Course already exists"
        else:
            cmd=CourseMasterData()
            cmd.coursename=request.POST["coursename"].upper()
            cmd.coursefees=request.POST["coursefees"]
            cmd.duration=request.POST["courseduration"]
            cmd.coursedetails=request.POST["coursedetails"].upper()
            cmd.save()
            msg="Course Added Successfully"
    return render(request,"college/coursemaster.html",{"msg":msg})

def collegenamemaster(request):
    msg=""
    if request.method=="POST":
        if CollegeNameMasterData.objects.filter(collegename=request.POST["collegename"].upper()).exists():
            msg="Course already exists"
        else:
            cmd=CollegeNameMasterData()
            cmd.collegename=request.POST["collegename"].upper()
            cmd.save()
            msg="collegename Added Successfully"
    return render(request,"college/collegenamemaster.html",{"msg":msg})

    