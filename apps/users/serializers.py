from rest_framework import serializers
from .models import User

from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.tokens import RefreshToken

from django.contrib.auth.tokens import default_token_generator
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode

from django.core.mail import send_mail


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')

    def create(self, validated_data):
        return User.objects.create_user(**validated_data, is_active= False)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username','email')


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)

    def validate_old_password(self, value):
        user = self.context['request'].user

        if not user.check_password(value):
            raise serializers.ValidationError('Wrong password')
        return value

    def validate_new_password(self, value):
        validate_password(value)
        return value

    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def save(self, **kwargs):
        token = RefreshToken(self.validated_data['refresh'])
        token.blacklist()


class PasswordResetRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        try:
            self.user = User.objects.get(email=value)

        except User.DoesNotExist:
            raise serializers.ValidationError('User with this email does not exist')

        return value

    def save(self, **kwargs):
        uid = urlsafe_base64_encode(force_bytes(self.user.pk))
        token = default_token_generator.make_token(self.user)

        reset_link = (
            f'http://127.0.0.1:8000/api/users/password-reset/confirm/'
            f'?uid={uid}&token={token}'
        )

        send_mail(
            subject='Reset your password',
            message=f'Use this link to reset your password: {reset_link}',
            from_email=None,
            recipient_list=[self.user.email],
        )
        return self.user

class PasswordResetConfirmSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True)

    def validate_new_password(self, value):
        validate_password(value)
        return value

    def validate(self, attrs):
        try:
            user_id= urlsafe_base64_decode(attrs['uid']).decode()
            user = User.objects.get(pk=user_id)
        except (ValueError, TypeError, User.DoesNotExist):
            raise serializers.ValidationError('Invalid reset link.')

        if not default_token_generator.check_token(user, attrs['token']):
            raise serializers.ValidationError('Invalid or expired token.')

        self.user = user
        return attrs

    def create(self, validated_data):
        self.user.set_password(validated_data['new_password'])
        self.user.save()
        return self.user



class EmailVerificationSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        try:
            self.user = User.objects.get(email=value)
        except User.DoesNotExist:
            raise serializers.ValidationError('User with this email does not exist')

        if self.user.is_active:
            raise serializers.ValidationError('Email address already verified')

        return value

    def create(self, validated_data):
        uid = urlsafe_base64_encode(force_bytes(self.user.pk))
        token = default_token_generator.make_token(self.user)

        verification_link = (
            f'http://127.0.0.1:8000/api/users/email-verification/confirm/'
            f'?uid={uid}&token={token}'
        )

        send_mail(
            subject='Verify your email',
            message=f'Use this link to verify your email: {verification_link}',
            from_email = None,
            recipient_list=[self.user.email],
        )
        return self.user

class EmailVerificationConfirmSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()

    def validate(self, attrs):
        try:
            user_id= urlsafe_base64_decode(attrs['uid']).decode()
            user = User.objects.get(pk=user_id)
        except (ValueError, TypeError, User.DoesNotExist):
            raise serializers.ValidationError('Invalid verification link.')

        if not default_token_generator.check_token(user, attrs['token']):
            raise serializers.ValidationError('Invalid or expired token.')

        self.user = user
        return attrs

    def create(self, validated_data):
        self.user.is_active = True
        self.user.save(update_fields=['is_active'])
        return self.user