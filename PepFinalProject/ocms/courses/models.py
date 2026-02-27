from django.db import models
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True) #
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Course(models.Model):
    LEVEL_CHOICES = (
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    
    # ADDED: db_index=True for PostgreSQL optimization
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, db_index=True)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, db_index=True)

    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        db_index=True #
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        db_index=True #
    )

    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Module(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='modules')
    title = models.CharField(max_length=255)
    order = models.IntegerField()

    class Meta:
        # Constraint: UNIQUE(course_id, order)
        unique_together = ('course', 'order')

    def __str__(self):
        return self.title

class Lecture(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='lectures')
    title = models.CharField(max_length=255)
    video_url = models.TextField() #
    notes = models.TextField(blank=True)
    order = models.IntegerField()
    duration = models.IntegerField() #

    class Meta:
        # Constraint: UNIQUE(module_id, order)
        unique_together = ('module', 'order')

    def __str__(self):
        return self.title