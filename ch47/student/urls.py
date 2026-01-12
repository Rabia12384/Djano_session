
from django.urls import path
from student.views import setsession,getsession,delsession,flushsession, session_methods_in_views,sessionclear,sessionmethodsintemplate,settestcookie,checktestcookie,deltestcookie


urlpatterns = [

    path('set/',setsession,name='setsession'),
    path('get/',getsession,name='getsession'),
    path('del/',delsession,name='delsession'),
    path('flush/',flushsession,name='flushsession'),
    path('inviews/',session_methods_in_views,name='session methods'),
    path('clear/',sessionclear,name='sessionclear'),
    path('intemplates/',sessionmethodsintemplate,name='in templates'),
    path('settest/',settestcookie,name='settest'),
    path('checktest/',checktestcookie,name='ckecktest' ), 
    path('deltest/',deltestcookie,name='deltest' ),

]
