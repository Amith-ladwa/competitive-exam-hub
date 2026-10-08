from django.db import models
from django.contrib.auth.models import User


class StudentProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    qualification = models.CharField(
        max_length=100,
        blank=True
    )

    def __str__(self):
        return self.user.username


class Exam(models.Model):

    CATEGORY_CHOICES = [
        ("UPSC", "UPSC"),
        ("SSC", "SSC"),
        ("Banking", "Banking"),
        ("Railway", "Railway"),
        ("Defence", "Defence"),
        ("State PSC", "State PSC"),
        ("Entrance", "Entrance"),
        ("Other", "Other"),
    ]

    exam_name = models.CharField(
        max_length=200
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    organization = models.CharField(
        max_length=200
    )

    eligibility = models.TextField()

    application_start = models.DateField(
        null=True,
        blank=True
    )

    application_end = models.DateField(
        null=True,
        blank=True
    )

    exam_date = models.DateField(
        null=True,
        blank=True
    )

    syllabus = models.TextField()

    exam_pattern = models.TextField(
        blank=True
    )

    official_link = models.URLField(
        blank=True
    )

    def __str__(self):
        return self.exam_name


class TestResult(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    test_name = models.CharField(
        max_length=100
    )

    score = models.IntegerField()

    total_questions = models.IntegerField(
        default=5
    )

    percentage = models.IntegerField(
        default=0
    )

    completed_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.user.username} - "
            f"{self.test_name} - "
            f"{self.score}"
        )


class ContactMessage(models.Model):

    name = models.CharField(
        max_length=100
    )

    email = models.EmailField()

    subject = models.CharField(
        max_length=200
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.name} - {self.subject}"