from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        views.student_login,
        name="login"
    ),

    path(
        "logout/",
        views.student_logout,
        name="logout"
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    path(
        "profile/",
        views.profile,
        name="profile"
    ),

    path(
        "edit-profile/",
        views.edit_profile,
        name="edit_profile"
    ),

    path(
        "progress/",
        views.progress,
        name="progress"
    ),

    path(
        "leaderboard/",
        views.leaderboard,
        name="leaderboard"
    ),

    path(
        "about/",
        views.about,
        name="about"
    ),

    path(
        "contact/",
        views.contact,
        name="contact"
    ),

    path(
        "admin-dashboard/",
        views.admin_dashboard,
        name="admin_dashboard"
    ),

    path(
        "study-material/",
        views.study_material,
        name="study_material"
    ),

    path(
        "gk-material/",
        views.gk_material,
        name="gk_material"
    ),

    path(
        "indian-history/",
        views.indian_history,
        name="indian_history"
    ),

    path(
        "geography/",
        views.geography,
        name="geography"
    ),

    path(
        "indian-polity/",
        views.indian_polity,
        name="indian_polity"
    ),

    path(
        "mathematics/",
        views.mathematics,
        name="mathematics"
    ),

    path(
        "reasoning/",
        views.reasoning,
        name="reasoning"
    ),

    path(
        "current-affairs/",
        views.current_affairs,
        name="current_affairs"
    ),

    path(
        "computer-knowledge/",
        views.computer_knowledge,
        name="computer_knowledge"
    ),

    path(
        "mock-tests/",
        views.mock_tests,
        name="mock_tests"
    ),

    path(
        "gk-test/",
        views.gk_test,
        name="gk_test"
    ),

    path(
        "history-test/",
        views.history_test,
        name="history_test"
    ),

    path(
        "geography-test/",
        views.geography_test,
        name="geography_test"
    ),

    path(
        "polity-test/",
        views.polity_test,
        name="polity_test"
    ),

    path(
        "math-test/",
        views.math_test,
        name="math_test"
    ),

    path(
        "reasoning-test/",
        views.reasoning_test,
        name="reasoning_test"
    ),

    path(
        "current-affairs-test/",
        views.current_affairs_test,
        name="current_affairs_test"
    ),

    path(
        "computer-test/",
        views.computer_test,
        name="computer_test"
    ),

    path(
        "exams/",
        views.exams,
        name="exams"
    ),

    path(
        "exam/<int:exam_id>/",
        views.exam_detail,
        name="exam_detail"
    ),
]