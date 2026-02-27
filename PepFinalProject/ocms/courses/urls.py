from django.urls import path
from .views import CourseListView, CourseDetailView, CategoryListView

urlpatterns = [
    path('', CourseListView.as_view()),
    path('<int:pk>/', CourseDetailView.as_view()),
    path('categories/', CategoryListView.as_view()),
]