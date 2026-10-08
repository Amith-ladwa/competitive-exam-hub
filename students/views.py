from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import RegistrationForm
from .models import (
    StudentProfile,
    Exam,
    TestResult,
    ContactMessage
)


# =========================================================
# HOME
# =========================================================

def home(request):

    return render(
        request,
        "students/home.html"
    )


# =========================================================
# REGISTER
# =========================================================

def register(request):

    if request.method == "POST":

        form = RegistrationForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data["username"]
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            qualification = form.cleaned_data["qualification"]

            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            StudentProfile.objects.create(
                user=user,
                qualification=qualification
            )

            messages.success(
                request,
                "Registration successful! You can now login."
            )

            return redirect("login")

    else:

        form = RegistrationForm()

    return render(
        request,
        "students/register.html",
        {
            "form": form
        }
    )


# =========================================================
# LOGIN
# =========================================================

def student_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect("dashboard")

        else:

            messages.error(
                request,
                "Invalid username or password."
            )

    return render(
        request,
        "students/login.html"
    )


# =========================================================
# LOGOUT
# =========================================================

@login_required
def student_logout(request):

    logout(request)

    return redirect("home")


# =========================================================
# DASHBOARD
# =========================================================

@login_required
def dashboard(request):

    profile, created = StudentProfile.objects.get_or_create(
        user=request.user
    )

    total_tests = TestResult.objects.filter(
        user=request.user
    ).count()

    results = TestResult.objects.filter(
        user=request.user
    )

    if total_tests > 0:

        total_score = sum(
            result.score
            for result in results
        )

        total_questions = sum(
            result.total_questions
            for result in results
        )

        average_percentage = round(
            (total_score / total_questions) * 100
        ) if total_questions else 0

    else:

        average_percentage = 0

    context = {
        "profile": profile,
        "total_tests": total_tests,
        "average_percentage": average_percentage,
    }

    return render(
        request,
        "students/dashboard.html",
        context
    )


# =========================================================
# PROFILE
# =========================================================

@login_required
def profile(request):

    profile, created = StudentProfile.objects.get_or_create(
        user=request.user
    )

    context = {
        "profile": profile,
    }

    return render(
        request,
        "students/profile.html",
        context
    )


# =========================================================
# EDIT PROFILE
# =========================================================

@login_required
def edit_profile(request):

    profile, created = StudentProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        qualification = request.POST.get("qualification")

        if username:

            existing_user = User.objects.filter(
                username=username
            ).exclude(
                id=request.user.id
            ).first()

            if existing_user:

                messages.error(
                    request,
                    "Username already exists."
                )

                return redirect(
                    "edit_profile"
                )

            request.user.username = username

        request.user.email = email

        profile.qualification = qualification

        request.user.save()
        profile.save()

        messages.success(
            request,
            "Profile updated successfully."
        )

        return redirect(
            "profile"
        )

    context = {
        "profile": profile,
    }

    return render(
        request,
        "students/edit_profile.html",
        context
    )


# =========================================================
# ABOUT
# =========================================================

def about(request):

    return render(
        request,
        "students/about.html"
    )


# =========================================================
# CONTACT
# =========================================================

def contact(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(
            request,
            "Your message has been sent successfully!"
        )

        return redirect(
            "contact"
        )

    return render(
        request,
        "students/contact.html"
    )


# =========================================================
# ADMIN DASHBOARD
# =========================================================

@login_required
def admin_dashboard(request):

    if not request.user.is_staff:

        messages.error(
            request,
            "You do not have permission to access the admin dashboard."
        )

        return redirect(
            "dashboard"
        )

    total_students = User.objects.filter(
        is_staff=False
    ).count()

    total_tests = TestResult.objects.count()

    total_exams = Exam.objects.count()

    total_messages = ContactMessage.objects.count()

    recent_results = TestResult.objects.select_related(
        "user"
    ).order_by(
        "-completed_at"
    )[:10]

    recent_students = User.objects.filter(
        is_staff=False
    ).order_by(
        "-date_joined"
    )[:10]

    context = {
        "total_students": total_students,
        "total_tests": total_tests,
        "total_exams": total_exams,
        "total_messages": total_messages,
        "recent_results": recent_results,
        "recent_students": recent_students,
    }

    return render(
        request,
        "students/admin_dashboard.html",
        context
    )


# =========================================================
# STUDY MATERIAL
# =========================================================

@login_required
def study_material(request):

    return render(
        request,
        "students/study_material.html"
    )


@login_required
def gk_material(request):

    return render(
        request,
        "students/gk_material.html"
    )


@login_required
def indian_history(request):

    return render(
        request,
        "students/indian_history.html"
    )


@login_required
def geography(request):

    return render(
        request,
        "students/geography.html"
    )


@login_required
def indian_polity(request):

    return render(
        request,
        "students/indian_polity.html"
    )


@login_required
def mathematics(request):

    return render(
        request,
        "students/mathematics.html"
    )


@login_required
def reasoning(request):

    return render(
        request,
        "students/reasoning.html"
    )


@login_required
def current_affairs(request):

    return render(
        request,
        "students/current_affairs.html"
    )


@login_required
def computer_knowledge(request):

    return render(
        request,
        "students/computer_knowledge.html"
    )


# =========================================================
# SAVE TEST RESULT
# =========================================================

def save_test_result(
    request,
    test_name,
    score,
    total_questions=5
):

    if request.user.is_authenticated:

        percentage = round(
            (score / total_questions) * 100
        ) if total_questions else 0

        TestResult.objects.create(
            user=request.user,
            test_name=test_name,
            score=score,
            total_questions=total_questions,
            percentage=percentage
        )

        return percentage

    return 0


# =========================================================
# MOCK TESTS
# =========================================================

@login_required
def mock_tests(request):

    return render(
        request,
        "students/mock_tests.html"
    )


# =========================================================
# GENERAL KNOWLEDGE TEST
# =========================================================

@login_required
def gk_test(request):

    score = None
    percentage = None
    result_status = None

    if request.method == "POST":

        answers = {
            "q1": "b",
            "q2": "c",
            "q3": "a",
            "q4": "d",
            "q5": "a",
        }

        score = 0

        for question, correct_answer in answers.items():

            if request.POST.get(question) == correct_answer:

                score += 1

        percentage = save_test_result(
            request,
            "General Knowledge",
            score,
            5
        )

        result_status = (
            "PASS"
            if percentage >= 40
            else "FAIL"
        )

    context = {
        "score": score,
        "percentage": percentage,
        "result_status": result_status,
    }

    return render(
        request,
        "students/gk_test.html",
        context
    )


# =========================================================
# HISTORY TEST
# =========================================================

@login_required
def history_test(request):

    score = None
    percentage = None
    result_status = None

    if request.method == "POST":

        answers = {
            "q1": "b",
            "q2": "b",
            "q3": "a",
            "q4": "c",
            "q5": "a",
        }

        score = 0

        for question, correct_answer in answers.items():

            if request.POST.get(question) == correct_answer:

                score += 1

        percentage = save_test_result(
            request,
            "Indian History",
            score,
            5
        )

        result_status = (
            "PASS"
            if percentage >= 40
            else "FAIL"
        )

    context = {
        "score": score,
        "percentage": percentage,
        "result_status": result_status,
    }

    return render(
        request,
        "students/history_test.html",
        context
    )


# =========================================================
# GEOGRAPHY TEST
# =========================================================

@login_required
def geography_test(request):

    score = None
    percentage = None
    result_status = None

    if request.method == "POST":

        answers = {
            "q1": "c",
            "q2": "b",
            "q3": "a",
            "q4": "c",
            "q5": "c",
        }

        score = 0

        for question, correct_answer in answers.items():

            if request.POST.get(question) == correct_answer:

                score += 1

        percentage = save_test_result(
            request,
            "Geography",
            score,
            5
        )

        result_status = (
            "PASS"
            if percentage >= 40
            else "FAIL"
        )

    context = {
        "score": score,
        "percentage": percentage,
        "result_status": result_status,
    }

    return render(
        request,
        "students/geography_test.html",
        context
    )


# =========================================================
# POLITY TEST
# =========================================================

@login_required
def polity_test(request):

    score = None
    percentage = None
    result_status = None

    if request.method == "POST":

        answers = {
            "q1": "c",
            "q2": "b",
            "q3": "b",
            "q4": "c",
            "q5": "a",
        }

        score = 0

        for question, correct_answer in answers.items():

            if request.POST.get(question) == correct_answer:

                score += 1

        percentage = save_test_result(
            request,
            "Indian Polity",
            score,
            5
        )

        result_status = (
            "PASS"
            if percentage >= 40
            else "FAIL"
        )

    context = {
        "score": score,
        "percentage": percentage,
        "result_status": result_status,
    }

    return render(
        request,
        "students/polity_test.html",
        context
    )


# =========================================================
# MATHEMATICS TEST
# =========================================================

@login_required
def math_test(request):

    score = None
    percentage = None
    result_status = None

    if request.method == "POST":

        answers = {
            "q1": "c",
            "q2": "b",
            "q3": "c",
            "q4": "c",
            "q5": "c",
        }

        score = 0

        for question, correct_answer in answers.items():

            if request.POST.get(question) == correct_answer:

                score += 1

        percentage = save_test_result(
            request,
            "Mathematics",
            score,
            5
        )

        result_status = (
            "PASS"
            if percentage >= 40
            else "FAIL"
        )

    context = {
        "score": score,
        "percentage": percentage,
        "result_status": result_status,
    }

    return render(
        request,
        "students/math_test.html",
        context
    )


# =========================================================
# REASONING TEST
# =========================================================

@login_required
def reasoning_test(request):

    score = None
    percentage = None
    result_status = None

    if request.method == "POST":

        answers = {
            "q1": "b",
            "q2": "a",
            "q3": "c",
            "q4": "b",
            "q5": "c",
        }

        score = 0

        for question, correct_answer in answers.items():

            if request.POST.get(question) == correct_answer:

                score += 1

        percentage = save_test_result(
            request,
            "Reasoning",
            score,
            5
        )

        result_status = (
            "PASS"
            if percentage >= 40
            else "FAIL"
        )

    context = {
        "score": score,
        "percentage": percentage,
        "result_status": result_status,
    }

    return render(
        request,
        "students/reasoning_test.html",
        context
    )


# =========================================================
# CURRENT AFFAIRS TEST
# =========================================================

@login_required
def current_affairs_test(request):

    score = None
    percentage = None
    result_status = None

    if request.method == "POST":

        answers = {
            "q1": "a",
            "q2": "c",
            "q3": "b",
            "q4": "a",
            "q5": "a",
        }

        score = 0

        for question, correct_answer in answers.items():

            if request.POST.get(question) == correct_answer:

                score += 1

        percentage = save_test_result(
            request,
            "Current Affairs",
            score,
            5
        )

        result_status = (
            "PASS"
            if percentage >= 40
            else "FAIL"
        )

    context = {
        "score": score,
        "percentage": percentage,
        "result_status": result_status,
    }

    return render(
        request,
        "students/current_affairs_test.html",
        context
    )


# =========================================================
# COMPUTER TEST
# =========================================================

@login_required
def computer_test(request):

    score = None
    percentage = None
    result_status = None

    if request.method == "POST":

        answers = {
            "q1": "a",
            "q2": "a",
            "q3": "c",
            "q4": "b",
            "q5": "c",
        }

        score = 0

        for question, correct_answer in answers.items():

            if request.POST.get(question) == correct_answer:

                score += 1

        percentage = save_test_result(
            request,
            "Computer Knowledge",
            score,
            5
        )

        result_status = (
            "PASS"
            if percentage >= 40
            else "FAIL"
        )

    context = {
        "score": score,
        "percentage": percentage,
        "result_status": result_status,
    }

    return render(
        request,
        "students/computer_test.html",
        context
    )


# =========================================================
# PROGRESS
# =========================================================

@login_required
def progress(request):

    results = TestResult.objects.filter(
        user=request.user
    ).order_by(
        "-completed_at"
    )

    total_tests = results.count()

    total_score = sum(
        result.score
        for result in results
    )

    total_questions = sum(
        result.total_questions
        for result in results
    )

    average_percentage = round(
        (total_score / total_questions) * 100
    ) if total_questions else 0

    passed_tests = 0

    for result in results:

        if result.percentage >= 40:

            passed_tests += 1

    context = {
        "results": results,
        "total_tests": total_tests,
        "average_percentage": average_percentage,
        "passed_tests": passed_tests,
    }

    return render(
        request,
        "students/progress.html",
        context
    )


# =========================================================
# LEADERBOARD
# =========================================================

@login_required
def leaderboard(request):

    users = User.objects.all()

    leaderboard_data = []

    for user in users:

        results = TestResult.objects.filter(
            user=user
        )

        if not results.exists():

            continue

        total_score = sum(
            result.score
            for result in results
        )

        total_questions = sum(
            result.total_questions
            for result in results
        )

        percentage = round(
            (total_score / total_questions) * 100
        ) if total_questions else 0

        leaderboard_data.append({

            "username": user.username,

            "tests": results.count(),

            "score": total_score,

            "percentage": percentage,

        })

    leaderboard_data.sort(
        key=lambda x: x["percentage"],
        reverse=True
    )

    for index, item in enumerate(
        leaderboard_data,
        start=1
    ):

        item["rank"] = index

    context = {
        "leaderboard": leaderboard_data,
    }

    return render(
        request,
        "students/leaderboard.html",
        context
    )


# =========================================================
# EXAMS
# =========================================================

@login_required
def exams(request):

    exam_list = Exam.objects.all()

    search = request.GET.get(
        "search",
        ""
    ).strip()

    category = request.GET.get(
        "category",
        ""
    ).strip()

    if search:

        exam_list = exam_list.filter(
            exam_name__icontains=search
        ) | exam_list.filter(
            organization__icontains=search
        )

    if category:

        exam_list = exam_list.filter(
            category=category
        )

    context = {
        "exams": exam_list,
        "search": search,
        "category": category,
    }

    return render(
        request,
        "students/exams.html",
        context
    )


# =========================================================
# EXAM DETAIL
# =========================================================

@login_required
def exam_detail(request, exam_id):

    exam = get_object_or_404(
        Exam,
        id=exam_id
    )

    context = {
        "exam": exam,
    }

    return render(
        request,
        "students/exam_detail.html",
        context
    )