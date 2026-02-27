from rest_framework import serializers
from .models import Enrollment
from courses.serializers import CourseSerializer
from courses.models import Course


class EnrollmentSerializer(serializers.ModelSerializer):

    # used while enrolling (POST)
    course = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        write_only=True
    )

    # used while showing enrolled courses (GET)
    course_details = CourseSerializer(source='course', read_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'course', 'course_details', 'status', 'enrolled_at']
        read_only_fields = ['status', 'enrolled_at']