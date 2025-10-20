from django.db import models

# Create your models here.
class login_table(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)



class department_table(models.Model):
    department_name=models.CharField(max_length=100)
    details=models.CharField(max_length=100)
    contact=models.BigIntegerField()



class officers(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    DEPARTMENT=models.ForeignKey(department_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    image=models.FileField()
    email=models.CharField(max_length=100)
    phone=models.BigIntegerField()
    place=models.CharField(max_length=100)
    pin=models.BigIntegerField()
    post=models.CharField(max_length=100)
    district=models.CharField(max_length=100)

class user(models.Model):
    LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.BigIntegerField()
    place = models.CharField(max_length=100)
    pin = models.BigIntegerField()
    post = models.CharField(max_length=100)
    image = models.FileField()


class feedback(models.Model):
    USER=models.ForeignKey(user,on_delete=models.CASCADE)
    feedback_text=models.CharField(max_length=100)
    date=models.DateField()


class public_complaint(models.Model):
    USER=models.ForeignKey(user,on_delete=models.CASCADE)
    DEPARTMENT=models.ForeignKey(department_table,on_delete=models.CASCADE)
    image=models.FileField()
    date=models.DateField()
    lat=models.CharField(max_length=100)
    long=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)
    status=models.CharField(max_length=100)


class action(models.Model):
    PUBLIC_comp_id=models.ForeignKey(public_complaint,on_delete=models.CASCADE)
    action_details=models.CharField(max_length=100)
    date=models.DateField()

class rescue_team(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    total_memb=models.CharField(max_length=100)
    contact1=models.BigIntegerField()
    contact2=models.BigIntegerField()
    lat=models.CharField(max_length=100)
    long=models.CharField(max_length=100)
    availability=models.CharField(max_length=100,default="true")


class app_complaint(models.Model):
    OFFICER=models.ForeignKey(officers,on_delete=models.CASCADE)
    USER=models.ForeignKey(user,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)
    date=models.DateField()

class emergency_alert(models.Model):
    USER=models.ForeignKey(user,on_delete=models.CASCADE)
    RESC_id=models.ForeignKey(rescue_team,on_delete=models.CASCADE,null=True,blank=True)
    emergency=models.CharField(max_length=100)
    date=models.DateField()
    lat=models.CharField(max_length=100)
    lon=models.CharField(max_length=100)
    status=models.CharField(max_length=100)


class emergency_number(models.Model):
    DEP_id=models.ForeignKey(department_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    contact=models.BigIntegerField()

class rescue_team_notification(models.Model):
    TEAM=models.ForeignKey(rescue_team,on_delete=models.CASCADE)
    notification=models.CharField(max_length=100)
    date=models.DateField()

class loaction(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    lat=models.CharField(max_length=100)
    long=models.CharField(max_length=100)
    date=models.DateField()

class user_req(models.Model):
    USER=models.ForeignKey(user,on_delete=models.CASCADE)
    RESCUE=models.ForeignKey(rescue_team,on_delete=models.CASCADE)
    request=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    date=models.DateField()
    lat=models.CharField(max_length=100)
    lon=models.CharField(max_length=100)

class chat(models.Model):
    from_id=models.ForeignKey(login_table,on_delete=models.CASCADE,related_name='from_id')
    to_id=models.ForeignKey(login_table,on_delete=models.CASCADE,related_name='to_id')
    msg=models.CharField(max_length=100)
    date=models.CharField(max_length=100)

class ambulance_info(models.Model):
    RESCUE=models.ForeignKey(rescue_team,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    contact=models.BigIntegerField()
    area=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    lat = models.CharField(max_length=100)
    lon = models.CharField(max_length=100)


class chatbot_table(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    message=models.CharField(max_length=900)
    answer=models.CharField(max_length=1000)

class dataset_table(models.Model):
    question=models.CharField(max_length=1000)
    answer=models.CharField(max_length=1000)


