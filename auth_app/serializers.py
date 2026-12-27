from django.contrib.auth.models import User
from rest_framework import serializers

from .models import UserProfile


class RegistrationSerializer(serializers.ModelSerializer):

    repeated_password = serializers.CharField(write_only=True)
    fullname = serializers.CharField(max_length=120, source='profile.fullname')

    class Meta:
        model = User
        fields = [
            'id',
            'fullname',
            'email',
            'password',
            'repeated_password'
        ]
        extra_kwargs = {
            'password':  {'write_only': True}
        }

    def save(self, **kwargs):
        pw = self.validated_data['password']
        repeated_pw = self.validated_data['repeated_password']

        if pw != repeated_pw:
            raise serializers.ValidationError({'error': 'password dont match'})

        account = User(email=self.validated_data['email'], 
                       username=self.validated_data['email'])
        account.set_password(pw)
        account.save()

        UserProfile.objects.create(
            user=account,
            fullname=self.validated_data['profile']['fullname']
        )
    
        return account

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Email already exists')
        return value