from django.db import models
from django.contrib.auth.models import AbstractUser

class Family(models.Model):
	familyId = models.AutoField(primary_key=True)
	familyName = models.CharField(max_length=100)

	def addMember(self, user):
		user.family = self
		user.save()

	def removeMember(self, user):
		if user.family == self:
			user.family = None
			user.save()

	def getMembers(self):
		return self.user_set.all()

class User(AbstractUser):
	userId = models.AutoField(primary_key=True)
	name = models.CharField(max_length=100)
	email = models.EmailField(unique=True)
	family = models.ForeignKey(Family, on_delete=models.SET_NULL, null=True, blank=True)

	def login(self):
		pass  # handled by Django auth

	def logout(self):
		pass  # handled by Django auth

	def updateProfile(self, name=None, email=None):
		if name:
			self.name = name
		if email:
			self.email = email
		self.save()

class Category(models.Model):
	categoryId = models.AutoField(primary_key=True)
	name = models.CharField(max_length=100)
	type = models.CharField(max_length=50)

	def createCategory(self, name, type):
		return Category.objects.create(name=name, type=type)

	@staticmethod
	def getAll():
		return Category.objects.all()

class Expense(models.Model):
	expenseId = models.AutoField(primary_key=True)
	category = models.ForeignKey(Category, on_delete=models.CASCADE)
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	date = models.DateField()
	note = models.TextField(blank=True)

	def addExpense(self, **kwargs):
		return Expense.objects.create(**kwargs)

	def editExpense(self, **kwargs):
		for key, value in kwargs.items():
			setattr(self, key, value)
		self.save()

	def deleteExpense(self):
		self.delete()

	@staticmethod
	def getByDate(user, date):
		return Expense.objects.filter(user=user, date=date)

	@staticmethod
	def getByCategory(user, category):
		return Expense.objects.filter(user=user, category=category)

class Task(models.Model):
	taskId = models.AutoField(primary_key=True)
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	title = models.CharField(max_length=100)
	description = models.TextField()
	dueDate = models.DateField()
	status = models.CharField(max_length=20, default='pending')

	def addTask(self, **kwargs):
		return Task.objects.create(**kwargs)

	def updateTask(self, **kwargs):
		for key, value in kwargs.items():
			setattr(self, key, value)
		self.save()

	def deleteTask(self):
		self.delete()

	def markComplete(self):
		self.status = 'completed'
		self.save()

class Report(models.Model):
	reportId = models.AutoField(primary_key=True)
	family = models.ForeignKey(Family, on_delete=models.CASCADE)
	timeRange = models.CharField(max_length=50)

	def generateMonthly(self):
		# Placeholder for monthly report logic
		pass

	def generateCategoryReport(self):
		# Placeholder for category report logic
		pass

	def showSummary(self):
		# Placeholder for summary logic
		pass