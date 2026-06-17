from django.db import models


class User(models.Model):

    ROLE_CHOICES = [
        ('MEMBER', 'Member'),
        ('ADMIN_STAFF', 'Admin Staff')
    ]

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    password_hash = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class StudioBranch(models.Model):

    branch_name = models.CharField(max_length=100)

    address = models.TextField()

    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.branch_name


class FitnessClass(models.Model):

    CLASS_TYPES = [
        ('Yoga', 'Yoga'),
        ('HIIT', 'HIIT'),
        ('Cycling', 'Cycling'),
        ('Pilates', 'Pilates')
    ]

    branch = models.ForeignKey(
        StudioBranch,
        on_delete=models.CASCADE
    )

    class_type = models.CharField(
        max_length=20,
        choices=CLASS_TYPES
    )

    instructor_name = models.CharField(max_length=100)

    schedule_time = models.DateTimeField()

    max_capacity = models.IntegerField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.class_type} - {self.instructor_name}"


class Reservation(models.Model):

    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('CANCELLED', 'Cancelled'),
        ('ATTENDED', 'Attended')
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    fitness_class = models.ForeignKey(
        FitnessClass,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.name} - {self.fitness_class.class_type}"