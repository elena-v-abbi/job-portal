from django.shortcuts import render
from rest_framework.generics import CreateAPIView,RetrieveUpdateDestroyAPIView
from accounts.serializer import RegisterSerializer,JobSeekerSerializer,RecruiterSerializer
from accounts.models import User,Jobseeker,Recruiter
from .permissions import IsJobSeeker,IsRecruiter
from rest_framework.authentication import TokenAuthentication

class RegisterView(CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer

class JobSeekerProfileView(CreateAPIView):

    queryset = Jobseeker.objects.all()
    
    serializer_class = JobSeekerSerializer

    authentication_classes=[TokenAuthentication]

    permission_classes = [IsJobSeeker]

    def perform_create(self, serializer):

        serializer.save(user=self.request.user)

class JobSeekerProfileDetailView(RetrieveUpdateDestroyAPIView):

    serializer_class = JobSeekerSerializer

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsJobSeeker]

    def get_object(self):

        return self.request.user.jobseeker_profile

class RecruiterProfileView(CreateAPIView):

    queryset = Recruiter.objects.all()

    serializer_class = RecruiterSerializer

    authentication_classes=[TokenAuthentication]

    permission_classes=[IsRecruiter]

    def perform_create(self, serializer):

        serializer.save(user=self.request.user)

class RecruiterProfileDetailView(RetrieveUpdateDestroyAPIView):

    serializer_class=RecruiterSerializer

    authentication_classes=[TokenAuthentication]

    permission_classes=[IsRecruiter]

    def get_object(self):
        
        return self.request.user.recruiter_profile