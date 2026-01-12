from django.shortcuts import render


# Create your views here.
def setsession(request):
    request.session['fname']='Sonam'
    request.session['lname']='Ali'
    request.session.set_expiry(10)
    return render(request,'student/setsession.html')

def getsession(request):
  first_name=request.session.get('fname')
  last_name=request.session.get('lname')
  return render(request,'student/getsession.html',{'gettingsessionvalue':first_name,'getting_last_name':last_name})

def delsession(request):
   if 'fname' in request.session:
    del request.session['fname']
   return render(request,'student/delsession.html')

def flushsession(request):
   request.session.flush()
   return render(request,'student/flushsession.html')

def session_methods_in_views(request):
   keys=request.session.keys()
   print("keys:",keys) # to see in terminal
   items=request.session.items()
   print("Items:",items)
   age=request.session.setdefault('age',31)
   cookie_age=request.session.get_session_cookie_age()
   expire_age=request.session.get_expiry_age()
   expiry_date=request.session.get_expiry_date()
   expire_at_browser_close=request.session.get_expire_at_browser_close()
   return render(request,'student/sessionmethods.html',{
      'keys':keys,
      'items':items,
      'cookie_age': cookie_age,
      'expiry_age':expire_age,
      'expirydate':expiry_date,
      'expire_at_browserclose':expire_at_browser_close,})

def sessionclear(request):
   request.session.clear_expired()
   return render(request,'student/sessionclear.html')

def sessionmethodsintemplate(request):
   keys=request.session.keys()
   items=request.session.items()
   return render(request,'student/sessionmethodsintemplate.html',{'keys':keys,'items':items})

def settestcookie(request):
   request.session.set_test_cookie()
   return render(request,'student/settestcookie.html')

def  checktestcookie(request):
  print(request.session.test_cookie_worked())
  return render(request,'student/checktestcookie.html')

def  deltestcookie(request):
   request.session.delete_test_cookie()
   return render(request,'student/deltestcookie.html')