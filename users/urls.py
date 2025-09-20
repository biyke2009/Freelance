from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from .views import (
    UserProfileViewSet, ProjectViewSet, OfferViewSet,
    UserDetailAPIViewSet, CategoryViewSet, SkillAPIViewSet,
    ProjectListAPIViewSet, ProjectDetailAPIViewSet, ReviewAPIViewSet
)

router = routers.DefaultRouter()
router.register(r'users', UserProfileViewSet, basename='user')
router.register(r'project', ProjectViewSet, basename='project')
router.register(r'offers', OfferViewSet, basename='offer')

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/users/me/', UserDetailAPIViewSet.as_view(), name='user_detail'),
    path('api/users/<id>/', UserProfileViewSet.as_view({'get': 'retrieve'}), name='user_me'),
    path('api/categories/<id>/', CategoryViewSet.as_view({'get': 'retrieve'}), name='category'),
    path('api/skills/<id>/', SkillAPIViewSet.as_view({'post': 'create'}), name='skills-create'),
    path('api/project/list/', ProjectListAPIViewSet.as_view(), name='project_list'),
    path('api/project/detail/', ProjectDetailAPIViewSet.as_view(), name='project_name'),
    path('api/review/<id>/', ReviewAPIViewSet.as_view(), name='review_detail')
]