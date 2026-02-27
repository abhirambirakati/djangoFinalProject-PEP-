from django.urls import path
from .views import CreateReviewView, CourseReviewListView

urlpatterns = [
    path('review/', CreateReviewView.as_view(), name='create-review'),
    path('review/<int:course_id>/', CourseReviewListView.as_view(), name='course-reviews'),
]