from django.db import models
from django.conf import settings
from courses.models import Course, Lecture

class Enrollment(models.Model):
    STATUS_CHOICES = (
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
    )

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Constraint: UNIQUE(student_id, course_id)
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.email} - {self.course.title}"

class LectureProgress(models.Model):
    # ADDED: Explicit db_index=True for PostgreSQL
    enrollment = models.ForeignKey(
        Enrollment, 
        on_delete=models.CASCADE, 
        related_name='progress',
        db_index=True 
    )
    lecture = models.ForeignKey(
        Lecture, 
        on_delete=models.CASCADE,
        db_index=True
    )
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.enrollment.student.email} - {self.lecture.title}"