from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    joining_date = models.DateField()

    def __str__(self):
        return self.name

class Task(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='tasks')

    def clean(self):
        if self.status == 'Pending':
            pending_count = Task.objects.filter(employee=self.employee, status='Pending').exclude(pk=self.pk).count()
            if pending_count >= 5:
                raise ValidationError(f"{self.employee.name} already has 5 pending tasks.")

    def days_left(self):
        delta = self.due_date - timezone.now().date()
        return delta.days

    def __str__(self):
        return self.title
