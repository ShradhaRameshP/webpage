
from django.contrib import admin
from django.urls import path,include
from. import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('register',views.register,name="register"),
    path('studenthome',views.studenthome,name="studenthome"),
    path('display',views.display,name="display"),
    path('search',views.search,name="search"),
    path('login',views.login,name="login"),
    path('changepassword',views.changepassword,name="changepassword"),
    path('adminnewhome',views.myadmin,name="studenthome1"),
    path('coursemaster',views.coursemaster,name="coursemaster"),
    path('coursedetails',views.coursedetails,name="coursedetails"),
    path('collegenamemaster',views.collegenamemaster,name="collegenamemaster")
]
urlpatterns+=static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)