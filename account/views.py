from rest_framework import generics, viewsets, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import FreelancerProfile, EnterpriseProfile, Job
from .serializers import (
    UserRegistrationSerializer, MyTokenObtainPairSerializer, LogoutSerializer,
    FreelancerProfileSerializer, EnterpriseProfileSerializer, JobSerializer
)
from .permissions import IsOwnerOrReadOnly, IsFreelancerUser, IsEnterpriseUser

class UserRegistrationView(generics.CreateAPIView):
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

class LogoutView(generics.GenericAPIView):
    serializer_class = LogoutSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(status=status.HTTP_204_NO_CONTENT)

class FreelancerProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = FreelancerProfileSerializer
    permission_classes = [IsFreelancerUser]
    def get_object(self):
        return self.request.user.freelancerprofile

class EnterpriseProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = EnterpriseProfileSerializer
    permission_classes = [IsEnterpriseUser]

    def get_object(self):
        return self.request.user.enterpriseprofile

class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer

    def get_permissions(self):
        if self.action == 'create':
            self.permission_classes = [IsEnterpriseUser]
        elif self.action in ['update', 'partial_update', 'destroy']:
            print(self.action)
            self.permission_classes = [IsOwnerOrReadOnly]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(enterprise=self.request.user)