from django.urls import path
from .views import AdminAnalyticsView, TopCoursesView

urlpatterns = [
    path('admin/analytics/', AdminAnalyticsView.as_view()),
    path('admin/top-courses/', TopCoursesView.as_view()),
]