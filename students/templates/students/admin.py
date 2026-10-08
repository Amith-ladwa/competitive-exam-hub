from django.contrib import admin

from .models import (
    StudentProfile,
    Exam,
    TestResult
)


# =========================
# STUDENT PROFILE
# =========================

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


# =========================
# EXAMS
# =========================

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


# =========================
# TEST RESULTS
# =========================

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