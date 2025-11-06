
from django.urls import path

from.import views


urlpatterns=[
    
    path('showquestion/',views.showquestion),
    path('showdata/',views.showdata),
    path('addquestion/',views.addquestion),
    path('viewquestion/',views.viewquestion),
    path('updatequestion/',views.updatequestion),
    path('deletequestion/',views.deletequestion),
    path('displayallquestion/',views.displayallquestion),
    path('deletequestion1/',views.deletequestion1),
    path('givemelogin/',views.givemelogin),
    path('login/',views.login),
    path('givemeregister/',views.givemeregister),
    path('register/',views.register),
    path('givemenavigation/',views.givemenavigation),
    path('starttest/',views.starttest),
    path('nextquestion/',views.nextquestion),
    path('previousquestion/',views.previousquestion),
    path('endexam/',views.endexam),

]