from django.shortcuts import render

# Create your views here.
from rest_framework.viewsets import ModelViewSet
from .models import FinancialRecord
from .serializers import FinancialRecordSerializer
from users.permissions import IsAdmin, IsAnalystOrAdmin
from rest_framework.permissions import BasePermission

class FinancialRecordViewSet(ModelViewSet):
    queryset = FinancialRecord.objects.all()   # ✅ ADD THIS LINE
    serializer_class = FinancialRecordSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        category = self.request.query_params.get('category')
        date = self.request.query_params.get('date')

        if category:
            queryset = queryset.filter(category=category)

        if date:
            queryset = queryset.filter(date=date)

        return queryset



class IsAnalystOrAdmin(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return True  # ⚠️ TEMP for testing only

        return request.user.role in ['analyst', 'admin']