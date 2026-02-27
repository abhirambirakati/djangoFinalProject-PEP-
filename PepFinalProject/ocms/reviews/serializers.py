from rest_framework import serializers
from .models import Review
from courses.serializers import CourseSerializer
from courses.models import Course


class ReviewSerializer(serializers.ModelSerializer):

    course = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        write_only=True
    )

    course_details = CourseSerializer(source='course', read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'course', 'course_details', 'rating', 'comment', 'created_at']
        read_only_fields = ['created_at']