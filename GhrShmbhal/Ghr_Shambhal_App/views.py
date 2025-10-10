from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum
from datetime import datetime
from .permission import IsOwnerOrReadOnly, IsFamilyMember
from .models import User, Family, Category, Expense, Task, Report
from .serializers import *

class UserViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'])
    def login(self, request):
        # Placeholder: Use JWT or session auth in real app
        return Response({'status': 'login not implemented'})

    @action(detail=False, methods=['post'])
    def logout(self, request):
        # Placeholder: Use Django logout in real app
        return Response({'status': 'logout not implemented'})

    @action(detail=True, methods=['patch'])
    def updateProfile(self, request, pk=None):
        user = self.get_object()
        name = request.data.get('name')
        email = request.data.get('email')
        user.updateProfile(name=name, email=email)
        return Response({'status': 'profile updated'})

class FamilyViewSet(viewsets.ModelViewSet):
    serializer_class = FamilySerializer
    queryset = Family.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def addMember(self, request, pk=None):
        family = self.get_object()
        user_id = request.data.get('userId')
        user = User.objects.get(userId=user_id)
        family.addMember(user)
        return Response({'status': 'member added'})

    @action(detail=True, methods=['post'])
    def removeMember(self, request, pk=None):
        family = self.get_object()
        user_id = request.data.get('userId')
        user = User.objects.get(userId=user_id)
        family.removeMember(user)
        return Response({'status': 'member removed'})

    @action(detail=True, methods=['get'])
    def getMembers(self, request, pk=None):
        family = self.get_object()
        members = family.getMembers()
        serializer = UserSerializer(members, many=True)
        return Response(serializer.data)

class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    queryset = Category.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'])
    def createCategory(self, request):
        name = request.data.get('name')
        type = request.data.get('type')
        category = Category.objects.create(name=name, type=type)
        serializer = CategorySerializer(category)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def getAll(self, request):
        categories = Category.getAll()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum
from datetime import datetime

class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated, IsFamilyMember]

    def get_queryset(self):
        return Report.objects.filter(family=self.request.user.family)

    @action(detail=False, methods=['get'])
    def monthly(self, request):
        """Monthly report: total expenses of current month"""
        now = datetime.now()
        expenses = Expense.objects.filter(
            user__family=request.user.family,
            date__month=now.month
        )
        total = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
        return Response({
            "month": now.strftime("%B"),
            "total_expenses": total,
            "count": expenses.count()
        })

    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """Category-wise report"""
        categories = Category.objects.all()
        data = []
        for cat in categories:
            total = Expense.objects.filter(
                user__family=request.user.family,
                category=cat
            ).aggregate(Sum('amount'))['amount__sum'] or 0
            data.append({
                "category": cat.name,
                "total_expenses": total
            })
        return Response(data)
