from rest_framework import serializers
from .models import User,Jobseeker,Recruiter

class RegisterSerializer(serializers.ModelSerializer):

    # password = serializers.CharField(write_only=True)

    class Meta:

        model=User

        fields=["username","password","email","phone","role"]

    def create(self,validated_data):

        return User.objects.create_user(**validated_data)

class JobSeekerSerializer(serializers.ModelSerializer):

    class Meta:

        model = Jobseeker

        fields= "__all__"

        read_only_fields = ["user"]

class RecruiterSerializer(serializers.ModelSerializer):

    class Meta:

        model=Recruiter

        fields="__all__"

        read_only_fields=["user"]
