from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from django.core.cache import cache
from django.db.models import Count

from accounts.models import User
from courses.models import Course
from enrollments.models import Enrollment

class AdminAnalyticsView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        # Using exact blueprint cache keys
        data = cache.get("admin:general:stats")

        if not data:
            # Source: PostgreSQL aggregation
            total_users = User.objects.count()
            total_courses = Course.objects.count()
            total_enrollments = Enrollment.objects.count()

            data = {
                "total_users": total_users,
                "total_courses": total_courses,
                "total_enrollments": total_enrollments,
            }

            # TTL: 5-15 min (setting to 10 min/600s)
            cache.set("admin:general:stats", data, timeout=600)

        return Response(data)

class TopCoursesView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        # Using exact blueprint cache key
        data = cache.get("admin:top:courses")

        if not data:
            # Top Courses via Enrollment aggregation
            top_courses = (
                Enrollment.objects
                .values("course__id", "course__title")
                .annotate(enrollment_count=Count("id"))
                .order_by("-enrollment_count")[:5]
            )

            data = list(top_courses)
            cache.set("admin:top:courses", data, timeout=900) # 15 min

        return Response(data)