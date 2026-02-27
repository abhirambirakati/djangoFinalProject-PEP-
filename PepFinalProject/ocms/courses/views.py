from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.core.cache import cache
from rest_framework.response import Response

from .models import Course, Category
from .serializers import CourseSerializer, CategorySerializer
from .permissions import IsInstructor

class CourseListView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['level', 'category'] # Filtering required
    ordering_fields = ['price', 'created_at'] # Ordering required

    def list(self, request, *args, **kwargs):
        # Redis Caching: Mandatory for Course List
        cache_key = 'public_course_list'
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data)

        response = super().list(request, *args, **kwargs)
        cache.set(cache_key, response.data, timeout=900) 
        return response

    def get_permissions(self):
        # Role-based JWT permissions
        if self.request.method == 'POST':
            return [IsInstructor()]
        return [IsAuthenticatedOrReadOnly()]

class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsInstructor()]
        return [IsAuthenticatedOrReadOnly()]

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]