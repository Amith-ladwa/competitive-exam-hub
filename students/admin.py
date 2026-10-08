from django.contrib import admin

from .models import (
    StudentProfile,
    Exam,
    TestResult,
    ContactMessage
)


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "qualification",
    )

    search_fields = (
        "user__username",
        "user__email",
        "qualification",
    )


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):

    list_display = (
        "exam_name",
        "category",
        "organization",
        "application_start",
        "application_end",
        "exam_date",
    )

    list_filter = (
        "category",
    )

    search_fields = (
        "exam_name",
        "organization",
        "category",
    )

    ordering = (
        "application_end",
        "exam_name",
    )


@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "test_name",
        "score",
        "total_questions",
        "percentage",
        "completed_at",
    )

    list_filter = (
        "test_name",
    )

    search_fields = (
        "user__username",
        "test_name",
    )

    ordering = (
        "-completed_at",
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "subject",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "subject",
        "message",
    )

    ordering = (
        "-created_at",
    )