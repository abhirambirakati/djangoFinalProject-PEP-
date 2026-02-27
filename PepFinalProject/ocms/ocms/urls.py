from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentication APIs
    path('', TemplateView.as_view(template_name="login.html")),
    path('signup/', TemplateView.as_view(template_name="signup.html")),
    path('courses-page/', TemplateView.as_view(template_name="courses.html")),
    path('dashboard-page/', TemplateView.as_view(template_name="dashboard.html")),
    path('api/auth/', include('accounts.urls')),
    path('api/courses/', include('courses.urls')),
    path('api/', include('enrollments.urls')),
    path('api/', include('reviews.urls')),
    path('api/', include('dashboard.urls')),
    path('profile-page/', TemplateView.as_view(template_name="profile.html")),
    path('api/reviews/', include('reviews.urls')),

]