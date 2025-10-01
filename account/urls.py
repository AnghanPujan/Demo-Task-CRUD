
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserRegistrationView, LogoutView, FreelancerProfileView, EnterpriseProfileView,JobViewSet


router = DefaultRouter()

# APIs of Job 
router.register(r'jobs', JobViewSet, basename='job')

urlpatterns = [
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    
    # profiles paths
    path('freelancer-profile/', FreelancerProfileView.as_view(), name='freelancer-profile'),
    path('enterprise-profile/', EnterpriseProfileView.as_view(), name='enterprise-profile'),
    # job API routes
    path('', include(router.urls)),
]