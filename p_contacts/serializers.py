from .models import *
from p_users.models import *
from rest_framework import serializers

# class ContactSerializer(serializers.ModelSerializer):
#     class Meta:
#         model=Contact
#         fields=['avatar','name','email','creat_date','created_by']


class PasswordSerializer(serializers.Serializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields = ['id', 'username', 'email']

class ContactSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)
    avatar = serializers.ImageField(required=False)
    email=serializers.EmailField()
    creat_date=serializers.DateTimeField(format="%d-%b-%Y %I:%M %p")
    created_by=UserSerializer()

    def create(self, validated_data):
        user_data = validated_data.pop('created_by')  # داده‌های کاربر را از validated_data جدا می‌کنیم
        user = User.objects.get(id=user_data['id'])  # کاربر را از دیتابیس می‌گیریم
        return Contact.objects.create(created_by=user, **validated_data)

    def update(self, instance, validated_data):
        # اگر داده‌های مربوط به created_by وجود داشته باشد، کاربر را پیدا کرده و بروزرسانی می‌کنیم
        user_data = validated_data.pop('created_by', None)
        if user_data:
            user = User.objects.get(id=user_data['id'])
            instance.created_by = user

        instance.avatar = validated_data.get('avatar', instance.avatar)
        instance.email = validated_data.get('email', instance.email)
        instance.creat_date = validated_data.get('creat_date', instance.creat_date)

        instance.save()
        return instance
