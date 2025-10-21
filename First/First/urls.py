from django.contrib import admin
from django.urls import path
from First import views   # ✅ Correct app import

urlpatterns = [
    path('admin-panel/', admin.site.urls),
    path('about-us/', views.aboutUS),
    path('courses/<int:courseid>',views.courseDetail),
    path('',views.home)
]
