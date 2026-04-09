from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# MARKS TRACKER (keep the improved version)
class Mark(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    exam_name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    marks_obtained = models.IntegerField(default=0)
    total_marks = models.IntegerField(default=100)
    exam_date = models.DateField()
    feedback = models.TextField(blank=True)

    def percentage(self):
        if self.total_marks > 0:
            return (self.marks_obtained / self.total_marks) * 100
        return 0

    def performance(self):
        p = self.percentage()
        if p >= 90:
            return "Excellent"
        elif p >= 75:
            return "Very Good"
        elif p >= 60:
            return "Good"
        elif p >= 40:
            return "Needs Improvement"
        else:
            return "Poor"

    def __str__(self):
        return f"{self.subject} - {self.exam_name}"
    
    class Meta:
        ordering = ['-exam_date']

# ASSIGNMENT TRACKER (improved version)
class Assignment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Submitted', 'Submitted'),
    ]
    PRIORITY_CHOICES = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='Medium')
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

# TASK TRACKER (improved version)
class Task(models.Model):
    PRIORITY_CHOICES = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='Medium')
    due_date = models.DateField(null=True, blank=True)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.user.username