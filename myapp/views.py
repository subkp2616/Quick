from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage


# Create your views here.
from myapp.models import *
from myapp.predictfn import predict


def login(request):
    return render(request,'new login index.html')
def login_post(request):
    username = request.POST['username']
    password = request.POST['password']

    a = login_table.objects.filter(username=username,password=password)
    if a.exists():
        user = login_table.objects.get(username=username,password=password)
        request.session['lid'] = user.id
        if user.type == 'admin':
            return HttpResponse('''<script>alert('admin logged in..');window.location='/admin_home'</script>''')
        elif user.type == 'officer':

            obx=officers.objects.filter(LOGIN=user.id)

            if len(obx)>0:
                request.session["depid"]=obx[0].DEPARTMENT.id
                return HttpResponse('''<script>alert('officer logged in..');window.location='/officer_home'</script>''')

            else:
                return HttpResponse('''<script>alert('invalid credentials..');window.location='/'</script>''')


        else:
            return HttpResponse('''<script>alert('invalid user..');window.location='/'</script>''')
    else:
        return HttpResponse('''<script>alert('invalid credentials..');window.location='/'</script>''')


def add_department(request):
    return render(request,'admin/add_department.html')
def add_department_post(request):
    dep = request.POST['textfield']
    det = request.POST['textfield3']
    cont = request.POST['textfield2']

    a=department_table()
    a.details=det
    a.contact=cont
    a.department_name=dep
    a.save()
    return HttpResponse('''<script>alert('department added..');window.location='/view_department'</script>''')

def view_dpt_search(request):
    name=request.POST['name']
    d=department_table.objects.filter(department_name__icontains=name)
    return render(request,'admin/view department.html',{'data':d})

def edit_dpt(request,id):
    request.session['did']=id
    ob=department_table.objects.get(id=id)
    return render(request,'admin/edit_dpt.html',{'data':ob})
def edit_department_post(request):
    dep = request.POST['textfield']
    det = request.POST['textfield3']
    cont = request.POST['textfield2']

    a=department_table.objects.get(id=request.session['did'])
    a.details=det
    a.contact=cont
    a.department_name=dep
    a.save()
    return HttpResponse('''<script>alert('department edited..');window.location='/view_department'</script>''')


def add_officer(request):
    ob=department_table.objects.all()
    return render(request,'admin/add_officer.html',{'val':ob})



def edit_offc(request,id):
    request.session['oid']=id
    ob=officers.objects.get(id=id)
    ob1 = department_table.objects.all()

    return render(request,'admin/edit_offc.html',{"i":ob,"val":ob1})

def edit_officer_POST(request):
    DEPARTMENT=request.POST['select']
    name=request.POST['textfield']
    email = request.POST['textfield2']
    phone = request.POST['textfield3']
    place = request.POST['textfield4']
    pin = request.POST['textfield5']
    post = request.POST['textfield6']
    district = request.POST['textfield7']

    obb=officers.objects.get(id=request.session['oid'])
    if 'file' in request.FILES:
        image = request.FILES['file']

        fp = FileSystemStorage()
        fs = fp.save(image.name, image)
        obb.image = fs

    obb.DEPARTMENT=department_table.objects.get(id=DEPARTMENT)
    obb.name=name
    obb.email=email
    obb.phone=phone
    obb.place=place
    obb.pin=pin
    obb.post=post
    obb.district=district
    obb.save()
    return HttpResponse('''<script>alert('officer edited..');window.location='/view_officer'</script>''')


def add_officer_POST(request):
    DEPARTMENT=request.POST['select']
    name=request.POST['textfield']
    image = request.FILES['file']
    email = request.POST['textfield2']
    phone = request.POST['textfield3']
    place = request.POST['textfield4']
    pin = request.POST['textfield5']
    post = request.POST['textfield6']
    district = request.POST['textfield7']
    username = request.POST['textfield8']
    password = request.POST['textfield9']

    fp=FileSystemStorage()
    fs=fp.save(image.name,image)

    ob=login_table()
    ob.username=username
    ob.password=password
    ob.type='officer'
    ob.save()

    obb=officers()
    obb.DEPARTMENT=department_table.objects.get(id=DEPARTMENT)
    obb.name=name
    obb.image=fs
    obb.email=email
    obb.phone=phone
    obb.place=place
    obb.pin=pin
    obb.post=post
    obb.district=district
    obb.LOGIN=ob
    obb.save()
    return HttpResponse('''<script>alert('officer added..');window.location='/view_officer'</script>''')

def delete_offc(request,id):
    d=officers.objects.get(id=id)
    d.delete()
    return HttpResponse('''<script>alert(' deleted..');window.location='/view_officer'</script>''')



def add_rescue_team(request):
    return render(request,'admin/add_rescue_team.html')

def add_rescue_team_post(request):
    print(request.POST)
    name=request.POST['textfield']
    total_memb=request.POST['textfield1']
    contact1=request.POST['textfield4']
    contact2=request.POST['textfield5']
    Latitude=request.POST['textfield6']
    Longtitude=request.POST['textfield7']
    username=request.POST['textfield8']
    password=request.POST['textfield9']

    f = login_table()
    f.username = username
    f.password = password
    f.type='rescue'
    f.save()
    b=rescue_team()
    b.LOGIN=f
    b.name=name
    b.total_memb=total_memb
    b.contact1=contact1
    b.contact2=contact2
    b.lat=Latitude
    b.long=Longtitude
    b.save()

    return HttpResponse('''<script>alert(' added..');window.location='/view_rescue_team'</script>''')

def edit_rec_tm(request,id):
    request.session['rid']=id
    ob=rescue_team.objects.get(id=id)
    return render(request,'admin/edit_rec_tm.html',{'data':ob})

def edit_rec_tm_post(request):
        name = request.POST['textfield']
        total_memb = request.POST['textfield8']
        cont = request.POST['textfield4']

        a = rescue_team.objects.get(id=request.session['rid'])
        a.name = name
        a.total_memb =total_memb
        a.contact1 = cont
        a.save()
        return HttpResponse('''<script>alert('rescue team edited..');window.location='/view_rescue_team'</script>''')

def delete_rec(request,id):
    d=rescue_team.objects.get(id=id)
    d.delete()
    return HttpResponse('''<script>alert(' deleted..');window.location='/view_rescue_team'</script>''')

def view_department(request):
    d=department_table.objects.all()
    return render(request,'admin/view department.html',{'data':d})

def delete_dpt(request,id):
    d=department_table.objects.get(id=id)
    d.delete()
    return HttpResponse('''<script>alert(' deleted..');window.location='/view_department'</script>''')

def view_complaint(request):
    c=app_complaint.objects.all()
    return render(request,'admin/view_complaint.html',{'data':c})
def view_complaint_search(request):
    name=request.POST['textfield']
    d=app_complaint.objects.filter(date__icontains=name)
    return render(request,'admin/view_complaint.html',{'data':d})

def reply(request,id):
    request.session['aid']=id
    a=app_complaint.objects.get(id=id)
    if 'submit' in request.POST:
        details=request.POST['textarea']

        ab = app_complaint.objects.get(id=id)
        ab.reply=details
        ab.save()
        return HttpResponse('''<script>alert('  Replied..');window.location='/admin_home'</script>''')

    return render(request,'admin/reply.html',{'data':a})


def view_complaint_without_response(request):
    app=public_complaint.objects.all()
    print(app)
    return render(request,'admin/view_complaint_without_response.html',{'data':app})


def dataset(request):
    app=dataset_table.objects.all()

    return render(request,'admin/dataset.html',{'data':app})


def add_dataset_post(request):
    qus=request.POST['q']
    ans=request.POST['a']
    ob=dataset_table()
    ob.question=qus
    ob.answer=ans
    ob.save()

    return redirect("/dataset")

def delete_ds(request,id):

    ob=dataset_table.objects.get(id=id)
    ob.delete()

    return redirect("/dataset")


def view_feedback(request):
    f=feedback.objects.all()
    return render(request,'admin/view_feedback.html',{'data':f})

def view_feed_search(request):
    name=request.POST['textfield']
    d=feedback.objects.filter(USER__name__icontains=name)
    return render(request,'admin/view_feedback.html',{'data':d})


def view_officer(request):
    d=officers.objects.all()
    return render(request,'admin/view_officer.html',{'data':d})


def view_officer_search(request):
    name=request.POST['name']
    d=officers.objects.filter(name__icontains=name)
    return render(request,'admin/view_officer.html',{'data':d})


def view_rescue_team(request):
    r=rescue_team.objects.all()
    return render(request,'admin/view_rescue_team.html',{'data':r})


def admin_home(request):
    a=officers.objects.all()
    oc=a.count()
    request.session['oc']=oc

    d = department_table.objects.all()
    dc = d.count()
    request.session['dc'] = dc

    r = rescue_team.objects.all()
    rc = r.count()
    request.session['rc'] = rc

    a = emergency_alert.objects.all()
    ac = a.count()
    request.session['ac'] = ac


    return render(request,'admin/adminindex.html')
def take_action(request,id):
    request.session['aid']=id
    a=public_complaint.objects.get(id=id)
    if 'submit' in request.POST:
        details=request.POST['textarea']

        ab = public_complaint.objects.get(id=id)
        ab.reply=details
        ab.save()
        return HttpResponse('''<script>alert(' Action taken..');window.location='/admin_home'</script>''')

    return render(request,'admin/take_action.html',{'data':a})
import datetime
def take_action_post(request):
    action=request.POST['textarea']


    ac=action()
    ac.action_details=action
    ac.date = datetime.datetime.now()
    ac.PUBLIC_comp_id =public_complaint.objects.get(id=request.session['aid'])
    ac.save()
    return HttpResponse('''<script>alert(' action taken..');window.location='/view_rescue_team'</script>''')

def emergency_alerts(request):
    a=emergency_alert.objects.all()
    return render(request,'admin/emergency_alert.html',{'data':a})

def view_emerge_search(request):
    name=request.POST['textfield']
    d=feedback.objects.filter(USER__name__icontains=name)
    return render(request,'admin/emergency_alert.html',{'data':d})


def view_user(request):
    d=user.objects.all()
    return render(request,'admin/view user.html',{'data':d})

def view_user_search(request):
    name=request.POST['textfield']
    d=user.objects.filter(name__icontains=name)
    return render(request,'admin/view user.html',{'data':d})





def add_emergency_num(request):
    a=department_table.objects.all()
    return render(request,'officer/add emergency number.html',{'data':a})
def add_emergency_num_post(request):
    name=request.POST['textfield']
    contact=request.POST['textfield2']
    dep=request.POST['dep']

    c=emergency_number()
    c.name=name
    c.contact=contact
    c.DEP_id=department_table.objects.get(id=dep)
    c.save()
    return HttpResponse('''<script>alert(' added..');window.location='/view_emergency_num'</script>''')

def change_pass(request):
    return render(request,'officer/change password.html')

def changespasspost(request):
    current_password = request.POST['currentPassword']
    new_password = request.POST['newPassword']
    confirm_password = request.POST['confirmPassword']

    ob = login_table.objects.filter(id=request.session['lid'], password=current_password)
    print(ob, "==================")
    if len(ob) != 0:
        if new_password == confirm_password:
            obb = login_table.objects.get(id=request.session['lid'])
            obb.password = new_password
            obb.save()
            return HttpResponse('''<script>alert(" Password updated..");window.location="/"</script>''')
        else:
            return HttpResponse('''<script>alert(" Password Mismatch..");window.location="/"</script>''')

    else:
        return HttpResponse('''<script>alert(" Invalid");window.location="/"</script>''')


def complaint(request):
    c=app_complaint.objects.all()
    return render(request,'officer/complaint.html',{"data":c})
def complaint_action(request,id):
    request.session['id']=id
    act=app_complaint.objects.get(id=id)
    if 'submit' in request.POST:
        reply=request.POST['reply']

        a=app_complaint.objects.get(id=request.session['id'])
        a.reply=reply
        a.save()
        return HttpResponse('''<script>alert(" Replied");window.location="/complaint"</script>''')

    return render(request,'officer/complaint_action.html',{'data':act})
def officer_home(request):
    return render(request,'officer/index.html')
def view_emergency_num(request):
    num=emergency_number.objects.all()
    return render(request,'officer/view emergency number.html',{'data':num})

def edit_emergency_num(request,id):
    request.session['eid']=id
    ob=emergency_number.objects.get(id=id)
    obb=department_table.objects.all()
    return render(request,'officer/edit emergency.html',{'data':ob,'value':obb})

def edit_emergency_num_post(request):
    name = request.POST['textfield']
    contact = request.POST['textfield2']
    dep = request.POST['dep']

    c = emergency_number.objects.get(id=request.session['eid'])
    c.name = name
    c.contact = contact
    c.DEP_id = department_table.objects.get(id=dep)
    c.save()
    return HttpResponse('''<script>alert(' added..');window.location='/view_emergency_num'</script>''')


def delete_num(request,id):
    d=emergency_number.objects.get(id=id)
    d.delete()
    return HttpResponse('''<script>alert(' deleted..');window.location='/view_emergency_num'</script>''')



def view_notification_from_emerg_rescue_team(request):
    n=rescue_team_notification.objects.all()
    return render(request,'officer/view notification from emergency rescue team.html',{'data':n})

def view_sos_alert(request):
    a=emergency_alert.objects.all()
    return render(request,'officer/view sos alert.html',{'data':a})

# def off_view_public_complaints(request):
#     ob=public_complaint.objects.filter()






def user_register(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    place=request.POST['place']
    pin=request.POST['pin']
    post=request.POST['post']
    image=request.FILES['image']
    username=request.POST['username']
    password=request.POST['password']

    l=login_table()
    l.username = username
    l.password = password
    l.type = 'user'
    l.save()

    u=user()
    u.name=name
    u.LOGIN=l
    u.email=email
    u.phone=phone
    u.place=place
    u.pin=pin
    u.post=post
    u.image=image
    u.save()
    return JsonResponse({'status': 'ok'})


def user_login(request):
    username=request.POST['username']
    password=request.POST['password']

    a = login_table.objects.filter(username=username, password=password)
    if a.exists():
        b = login_table.objects.get(username=username, password=password)
        if b.type == 'user':
            return JsonResponse({'task': 'valid','lid':str(b.id),'type':b.type})
        elif b.type == 'rescue':
            return JsonResponse({'task': 'valid','lid':str(b.id),'type':b.type})



        else:
            return JsonResponse({'status': 'notok'})
    else:
        return JsonResponse({'status': 'notok'})

def officer(request):
    a = officers.objects.all()
    l = []
    for i in a:
        l.append({
            'id': i.id, 'name': i.name, 'phone': i.phone, 'place': i.place
        })
    return JsonResponse({'status': 'ok', 'data': l})

def send_complaint_and_reply(request):
    OFFICER=request.POST['officer_id']
    lid=request.POST['lid']
    complaint=request.POST['complaint']

    a=app_complaint()
    a.OFFICER=officers.objects.get(id=OFFICER)
    a.USER=user.objects.get(LOGIN_id=lid)
    a.reply='pending'
    a.complaint=complaint
    a.date=datetime.datetime.now().today()
    a.save()
    return JsonResponse({'status':'ok'})








def view_emergency_notification(request):
    a=rescue_team_notification.objects.all()
    l=[]
    for i in a:
        l.append({
            'id':i.id,'notification':i.notification,'TEAM':i.TEAM.name,'date':str(i.date)
        })
    return JsonResponse({'status':'ok','data':l})


def user_profile(request):
    lid = request.POST.get('lid')


    u = user.objects.get(LOGIN_id=lid)

    return JsonResponse({
        'status': 'ok',
        'name': u.name if u.name else "",
        'email': u.email if u.email else "",
        'place': u.place if u.place else "",
        'phone': str(u.phone) if u.phone else "",
        'image': u.image.url[1:] if u.image else ""
    })


def user_editprofile(request):
    print(request.POST)
    lid = request.POST['lid']
    name = request.POST['name']
    phone = request.POST['phone']
    email = request.POST['email']
    place = request.POST['place']



    profile = user.objects.get(LOGIN_id=lid)

    profile.name = name
    profile.phone = phone
    profile.email = email
    profile.place = place

    if 'image' in request.FILES:
        image = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        profile.image = filename

    profile.save()
    return JsonResponse({'status': 'ok'})



def chat_with_emergency_resc_tm(request):
    pass


def chat_bot(request):
    pass

def send_feedback(request):
    lid = request.POST['lid']
    feed=request.POST['feed']

    f=feedback()
    f.USER=user.objects.get(LOGIN_id=lid)
    f.feedback_text=feed
    f.date=datetime.datetime.now().today()
    f.save()
    return JsonResponse({'feedback':'send'})


def send_ambulance_location(request):
    lat=request.POST['lat']
    long=request.POST['long']
    lid=request.POST['lid']

    l=loaction()
    l.LOGIN=login_table.objects.get(id=lid)
    l.lat=lat
    l.long=long
    l.date=datetime.datetime.now().today()
    return JsonResponse({'status':'ok'})


def view_res_tm_and_request_and_check_status(request):
    print(request.POST,'pppppppp')
    r = rescue_team.objects.all()
    l = []
    for i in r:
        l.append({
            'id': i.id, 'name': i.name,'LOGIN':str(i.LOGIN.id), 'total_memb': i.total_memb, 'contact1': str(i.contact1), 'contact2': str(i.contact2), 'lat':i.lat, 'long':i.long
        })
    return JsonResponse({'status': 'ok', 'data': l})

def send_request(request):
    rid=request.POST['rid']
    lid=request.POST['lid']

    ob=user_req()
    ob.RESCUE=rescue_team.objects.get(id=rid)
    ob.USER=user.objects.get(LOGIN_id=lid)
    ob.request='pending'
    ob.lat=0
    ob.lon=0
    ob.date=datetime.datetime.today().now()
    ob.save()
    return JsonResponse({'status': 'ok'})

def request_view(request):
    lid=request.POST['lid']
    r = user_req.objects.filter(RESCUE__LOGIN_id=lid)
    l = []
    for i in r:
        l.append({
            'id': i.id,  'request': i.request,
            'date': str(i.date), 'lat': i.lat, 'lon': i.lon, 'status': i.status
        })
    print(l)
    return JsonResponse({'status': 'ok', 'data': l})



def request_viewuser(request):
    lid=request.POST['lid']
    r = user_req.objects.filter(USER__LOGIN_id=lid)
    l = []
    for i in r:
        l.append({
            'id': i.id,  'request': i.request,
            'date': str(i.date), 'lat': i.lat, 'lon': i.lon, 'status': i.status
        })
    print(l)
    return JsonResponse({'status': 'ok', 'data': l})


def update_request(request):
    rid=request.POST['rid']
    request=request.POST['request']
    a=user_req.objects.get(id=rid)
    a.request=request
    a.save()
    return JsonResponse({'status':'ok'})


def view_emergency_number(request):
    n=emergency_number.objects.all()
    l = []
    for i in n:
        l.append({
            'id': i.id, 'name': i.name, 'DEP_id': i.DEP_id.department_name, 'contact': str(i.contact)
        })
    return JsonResponse({'status': 'ok', 'data': l})



# def User_viewchat(request):
#     fromid = request.POST["from_id"]
#     toid = request.POST["to_id"]
#     res = chat.objects.filter(Q(from_id_id=fromid,to_id_id=toid) | Q(from_id_id=toid,to_id_id=fromid))
#     l = []
#
#     for i in res:
#         l.append({"id": i.id, "msg": i.msg, "from": i.fromid_id, "date": i.date, "to": i.toid_id})
#
#     return JsonResponse({"status":"ok",'data':l})




from django.db.models import Q
from django.http import JsonResponse

def User_viewchat(request):
    fromid = request.POST["from_id"]
    toid = request.POST["to_id"]
    res = chat.objects.filter(Q(from_id_id=fromid, to_id_id=toid) | Q(from_id_id=toid, to_id_id=fromid))
    l = []

    for i in res:
        l.append({"id": i.id, "msg": i.msg, "from": i.from_id_id, "date": i.date, "to": i.to_id_id})

    return JsonResponse({"status": "ok", 'data': l})


def User_sendchat(request):
    FROM_id=request.POST['from_id']
    TOID_id=request.POST['to_id']
    print(FROM_id)
    print(TOID_id)
    msg=request.POST['message']

    from  datetime import datetime
    c=chat()
    c.from_id_id=FROM_id
    c.to_id_id=TOID_id
    c.msg=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})




def User_send_emergency_alert(request):
    print(request.POST)
    lat=request.POST["lat"]
    lon=request.POST["lon"]
    lid=request.POST["lid"]

    ob=emergency_alert()
    ob.USER=user.objects.get(LOGIN=lid)
    ob.emergency="Please Help"
    ob.date=datetime.datetime.now().date()
    ob.lat=lat
    ob.lon=lon
    ob.status="pending"
    ob.save()
    return JsonResponse({"status": "ok"})

def user_view_complaint_and_reply(request):
    lid=request.POST["lid"]
    ob = app_complaint.objects.filter(USER__LOGIN=lid)
    mdata = []
    for i in ob:
        data = {'complaint': i.complaint,
                'date': str(i.date),
                'reply':i.reply,
                'officer':i.OFFICER.name,
                }

        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})





def view_request_from_user(request):
    lid=request.POST['lid']
    r = user_req.objects.filter(USER__LOGIN_id=lid)
    l = []
    for i in r:
        l.append({
            'id': i.id, 'name': i.USER.name, 'request': i.request,
            'date': str(i.date), 'lat': i.lat, 'lon': i.lon
        })
    return JsonResponse({'status': 'ok', 'data': l})

def send_emergency_notification(request):
    lid=request.POST['lid']
    notification=request.POST['notification']


    e=rescue_team_notification()
    e.TEAM=rescue_team.objects.get(LOGIN_id=lid)
    e.notification=notification
    e.date=datetime.datetime.now().today()
    e.save()
    return JsonResponse({'status': 'ok'})

# def view_profile(request):
#     lid = request.POST['lid']
#     i = rescue_team.objects.get(LOGIN_id=lid)
#     return JsonResponse(
#         {'status': 'ok', 'id': i.id, 'name': i.name, 'total member': str(i.total_memb), 'contact': str(i.contact1) ,'contact2': str(i.contact2)
#         })
def em_view_profile(request):
    lid=request.POST["lid"]
    ob=rescue_team.objects.get(LOGIN=lid)
    print(ob)
    return JsonResponse({"status": "ok", "name": ob.name,"con1":ob.contact1,"con2":ob.contact2,"availability":ob.availability,"address":ob.total_memb})

def rescue_sendchat(request):
    FROM_id=request.POST['from_id']
    TOID_id=request.POST['to_id']
    print(FROM_id)
    print(TOID_id)
    msg=request.POST['message']

    from  datetime import datetime
    c=chat()
    c.from_id_id=FROM_id
    c.to_id_id=TOID_id
    c.msg=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})


def rescue_viewchat(request):
    fromid = request.POST["from_id"]
    toid = request.POST["to_id"]
    # lmid = request.POST["lastmsgid"]    from django.db.models import Q

    res = chat.objects.filter(Q(from_id_id=fromid, to_id_id=toid) | Q(from_id_id=toid, to_id_id=fromid))
    l = []

    for i in res:
        l.append({"id": i.id, "msg": i.msg, "from": i.from_id_id, "date": i.date, "to": i.to_id_id})
    print(l)
    return JsonResponse({"status":"ok",'data':l})

def view_user_and_chat(request):
    print(request.POST,'pppppppp')
    r = user.objects.all()
    l = []
    for i in r:
        l.append({
            'id': i.id, 'name': i.name, 'phone': str(i.phone),'LOGIN':str(i.LOGIN.id)
        })
    print(l)
    return JsonResponse({'status': 'ok', 'data': l})




def update_availablity(request):
    lid=request.POST["lid"]
    status=request.POST["st"]
    ob=rescue_team.objects.get(LOGIN=lid)
    ob.availability=status
    ob.save()
    return JsonResponse({"status": "ok"})




def em_share_ambulanceinfo(request):
    name=request.POST["name"]
    contact=request.POST["contact"]
    area=request.POST["area"]
    district=request.POST["district"]
    lat=float(request.POST["lat"])
    lon=float(request.POST["lon"])
    lid=request.POST["lid"]

    ob=ambulance_info()
    ob.name=name
    ob.contact=contact
    ob.area=area
    ob.district=district
    ob.lat=lat
    ob.lon=lon
    ob.RESCUE=rescue_team.objects.get(LOGIN=lid)
    ob.save()
    return JsonResponse({"status": "ok"})

def em_view_ambulance_info(request):
    lid=request.POST["lid"]
    ob = ambulance_info.objects.filter(RESCUE__LOGIN_id=lid)
    mdata = []
    for i in ob:
        data = {'name': i.name,
                'contact': i.contact,
                'area': str(i.area),
                'district': i.district,
                'lat': str(i.lat),
                'lon': str(i.lon),
                'id':i.id
                }
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})



def em_view_ambulance_info_delete(request):
    ambid = request.POST["id"]
    ob = ambulance_info.objects.get(id=ambid)
    ob.delete()
    return JsonResponse({"status": "ok"})

from django.http import JsonResponse
from .models import ambulance_info  # Import your model

def user_view_ambulance_info(request):
    ob = ambulance_info.objects.all()  # Fix all()
    mdata = []
    for i in ob:
        data = {
            'name': i.name,
            'contact': i.contact,
            'area': str(i.area),
            'district': i.district,
            'lat': i.lat,
            'lon': i.lon,
            'id': i.id
        }
        mdata.append(data)

    print(mdata)  # Print only once
    return JsonResponse({"status": "ok", "data": mdata})


def em_edit_ambulance_info(request):
    if request.method == "POST":
        ambid = request.POST.get("id")
        name = request.POST.get("name")
        contact = request.POST.get("contact")
        area = request.POST.get("area")
        district = request.POST.get("district")
        lat = request.POST.get("lat")
        lon = request.POST.get("lon")

        try:
            ob = ambulance_info.objects.get(id=ambid)
            ob.name = name
            ob.contact = contact
            ob.area = area
            ob.district = district
            ob.lat = lat
            ob.lon = lon
            ob.save()
            return JsonResponse({"status": "ok"})
        except ambulance_info.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Ambulance not found"})

    return JsonResponse({"status": "error", "message": "Invalid request method"})


def updatelocation(request):
    print(request.POST)

    lid=request.POST["lid"]
    lat=request.POST["lat"]
    lon=request.POST["lon"]


    obx=loaction.objects.filter(LOGIN=lid)
    if len(obx)>0:
        obx = loaction.objects.get(LOGIN=lid)
        obx.lat=lat
        obx.long=lon
        obx.date=datetime.datetime.now().date()
        obx.save()
    else:
        obx = loaction()
        obx.LOGIN_id=lid
        obx.lat = lat
        obx.long = lon
        obx.date = datetime.datetime.now().date()
        obx.save()

    return JsonResponse({"status":"ok"})


#------------------------rescue team-------------------



def em_view_nearby_sos_alert(request):
    lat1 = float(request.POST['lat'])
    lon1 = float(request.POST['lon'])
    from math import sin, cos, sqrt, atan2, radians
    ob = emergency_alert.objects.filter(status="pending")
    r = []
    for i in ob:
        lat2 = float(i.lat)
        lon2 = float(i.lon)

        print("lat=", lat2, "lon", lon1)
        # Approximate radius of earth in km
        R = 6373.0

        # lat1 = radians(lat1)
        # lon1 = radians(lon1)
        # lat2 = radians(lat2)
        # lon2 = radians(lon2)

        dlon = lon2 - lon1
        dlat = lat2 - lat1

        a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        distance = R * c
        if distance < 1000:
            # ob = rescue_team_table.objects.get(LOGIN=i.LOGIN.id)
            row = {'id': i.id, 'msg': i.emergency, 'date': i.date, 'lat': i.lat,'lon':i.lon,'status':i.status}
            r.append(row)
            print(r)
    return JsonResponse({"status": "ok", "data": r})

def em_update_sosalert(request):
    reqid=request.POST["reqid"]
    lid=request.POST["lid"]

    ob=emergency_alert.objects.get(id=reqid)
    ob.status="completed"
    ob.RESCUE=rescue_team.objects.get(LOGIN=lid)
    ob.save()
    return JsonResponse({"status": "ok"})



#=========================== chatbot

#=========================== chatbot



    ##########################################################################################

def chatbot_add_chat(request):

    lid = request.POST['lid']
    # uid = user.objects.get(login=lid)
    message = request.POST['message']
    answ=cb(message)

    obj = chatbot_table()
    obj.user = user.objects.get(LOGIN=lid)
    obj.message = message
    obj.answer = answ
    obj.save()

    return JsonResponse({"status": "ok"})


import re, math
def cb(qus):
    WORD = re.compile(r'\w+')

    from collections import Counter
    def text_to_vector(text):
        words = WORD.findall(text)
        return Counter(words)

    def get_cosine(vec1, vec2):
        intersection = set(vec1.keys()) & set(vec2.keys())
        numerator = sum([vec1[x] * vec2[x] for x in intersection])
        sum1 = sum([vec1[x] ** 2 for x in vec1.keys()])
        sum2 = sum([vec2[x] ** 2 for x in vec2.keys()])
        denominator = math.sqrt(sum1) * math.sqrt(sum2)

        if not denominator:
            return 0.0
        else:
            return float(numerator) / denominator

    vector1 = text_to_vector(qus)

    s =dataset_table.objects.all()
    print("s--" ,s)
    res = []
    idlist=[]
    for d in s:
        vector2 = text_to_vector(str(d.question).lower())
        cosine = get_cosine(vector1, vector2)
        # print("cosine",cosine)

        res.append(cosine)
        idlist.append(d.id)
    print("res---" ,res)

    ss = 0
    cnt = -1
    i = 0
    for s in res:
        if s > 0.3:
            if ss <= float(s):
                cnt = i
                ss = s
        i = i + 1

    print("ss", ss)
    print("cnt", cnt)

    if cnt==-1:
        return "I can not understand the question"
    else:
        ob=dataset_table.objects.filter(id=idlist[cnt])
        return ob[0].answer

#
def chatbot_view_chat(request):
    lastid = request.POST['lastid']
    lid = request.POST['lid']
    # print(lastid)
    q3 = chatbot_table.objects.filter(id__gt=int(lastid),user__LOGIN=lid)
    print(q3, "jiiiiiiiiiiiiii")
    ar = []
    for i in q3:
        ar.append({
            'message': i.message,
            'answer': i.answer,
            'chat_id': i.id
        })
    return JsonResponse({"status": "ok", "data": ar})

def chatbot_delete_chat(request):
    chatbot_table.objects.all().delete()
    return JsonResponse({"status": "ok"})


    # flutter track


 # final googleMapsUrl = "https://www.google.com/maps/search/?api=1&query=$lat,$lng";
 #
 #      if (await canLaunch(googleMapsUrl)) {
 #        await launch(googleMapsUrl);
 #      } else {
 #        throw 'Could not launch $googleMapsUrl';
 #      }



#--------------------------ml public Complaints




def send_pub_complaint(request):
    lid=request.POST["lid"]
    complaint=request.POST["com"]
    image=request.FILES["image"]
    date=datetime.datetime.now().date()
    reply="pending"
    lat=request.POST["lat"]
    lon=request.POST["long"]


    print(lid)

    fs=FileSystemStorage()
    fsave=fs.save(image.name,image)
    try:

        res = predict(r"C:\Users\moham\OneDrive\Desktop\quicksort Blossom\media\\" + fsave)
        print(res, "==========================",fsave)
        arr = ["KSEB", "MUNICIPALITY", "EMERGENCY UNIT", "PWD", "WATER AUTHORITY"]
        if res[0] == 0:

            p = arr[0]
        elif res[0] == 1:
            p = arr[1]
        elif res[0] == 2:
            p = arr[2]
        elif res[0] == 3:
            p = "invalid"
        elif res[0] == 4:
            p = arr[3]
        elif res[0] == 5:
            p = arr[4]
        else:
            p = "invalid"
        if p != "invalid":
            # q = "SELECT * FROM department where name=%s"

            print("=================",p)

        print(p,"==============")
        q = department_table.objects.filter(department_name__contains=p)

        if len(q)>0:
            print("-------------------------------------")
            ob=public_complaint()
            ob.USER=user.objects.get(LOGIN_id=lid)
            ob.complaints=complaint
            ob.DEPARTMENT_id=q[0].id
            ob.image=fsave
            ob.date=date
            ob.reply=reply
            ob.lat=lat
            ob.long=lon
            ob.status="pending"
            ob.save()


            return JsonResponse({"status":"ok"})
        else:
            print("----else")
            return JsonResponse({"status": "no"})
    except Exception as e:
        print(e,"=======")
        return JsonResponse({"status": "no"})

def users_view_pub_complaints(request):
    lid=request.POST["lid"]

    ob=public_complaint.objects.filter(USER__LOGIN_id=lid)
    ls=[]
    for i in ob:
        r={"cid":i.id,"dept":i.DEPARTMENT.department_name,"reply":i.reply,"date":i.date,"lat":i.lat,"lon":i.long,"image":i.image.url}
        ls.append(r)
    print(ls)
    return JsonResponse({"status":"ok","data":ls})
def user_delete_complaints(request):
    id=request.POST["id"]

    ob=public_complaint.objects.filter(id=id)
    ob.delete()
    return JsonResponse({"status": "ok"})

# ---------------------------------------------------

def officer_view_public_complaint(request):
    # request.session['department_id'] = officer.DEPARTMENT.id
    c = public_complaint.objects.filter(DEPARTMENT=request.session["depid"])
    return render(request, 'officer/view public complaint.html', {'data': c})


def public_complaint_reply(request,id):
    request.session['pid']=id
    return render(request,'officer/public complaint reply.html')



def public_complaint_reply_post(request):
    reply=request.POST['textarea']
    a=public_complaint.objects.get(id=request.session['pid'])
    a.reply=reply
    a.date=datetime.datetime.now()
    a.save()
    return HttpResponse('''<script>alert(' replied..');window.location='/officer_view_public_complaint'</script>''')


