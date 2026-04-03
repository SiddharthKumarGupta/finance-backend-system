from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from users.permissions import IsAnalystOrAdmin
from .services import get_summary

class DashboardView(APIView):
    permission_classes = [IsAnalystOrAdmin]

    def get(self, request):
        data = get_summary(request.user)
        return Response(data)
    
 # ✅ HERE

    def get(self, request):
        return Response({"message": "Dashboard working"})