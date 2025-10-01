from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, FreelancerProfile, EnterpriseProfile, Job


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    class Meta:
        model = User
        fields = ['email', 'name', 'password', 'role']

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        if user.role == 'freelancer':
            FreelancerProfile.objects.create(user=user)
        elif user.role == 'enterprise':
            EnterpriseProfile.objects.create(user=user)
        return user

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['name'] = user.name
        token['role'] = user.role
        return token

class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        self.token = attrs['refresh']
        return attrs

    def save(self, **kwargs):
        try:
            RefreshToken(self.token).blacklist()
        except Exception:
            self.fail('bad_token')

class FreelancerProfileSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    freelancer_id = serializers.IntegerField(source='user.id', read_only=True)
    name = serializers.CharField(source='user.name', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    role = serializers.CharField(source='user.role', read_only=True)
    class Meta:
        model = FreelancerProfile
        fields = ['user_id', 'freelancer_id', 'name', 'email', 'role', 'bio', 'skills', 'experience_years']

class EnterpriseProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnterpriseProfile
        fields = ['company_name', 'company_description', 'location']

class JobSerializer(serializers.ModelSerializer):
    enterprise = serializers.ReadOnlyField(source='enterprise.name')
    class Meta:
        model = Job
        fields = ['id', 'enterprise', 'title', 'description', 'requirements', 'salary', 'location', 'created_at']