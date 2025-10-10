from rest_framework import serializers
from .models import User, Family, Category, Expense, Task, Report

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['userId', 'username', 'name', 'email', 'family']

class FamilySerializer(serializers.ModelSerializer):
    members = UserSerializer(many=True, read_only=True, source='user_set')
    class Meta:
        model = Family
        fields = ['familyId', 'familyName', 'members']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['categoryId', 'name', 'type']

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ['expenseId', 'category', 'user', 'amount', 'date', 'note']

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['taskId', 'user', 'title', 'description', 'dueDate', 'status']

class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ['reportId', 'family', 'timeRange']
