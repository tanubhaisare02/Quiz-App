from django.urls import path
from . import views

app_name = 'quiz'

urlpatterns = [
    path('', views.home, name='home'),
    path('quizzes/', views.quiz_list, name='quiz_list'),
    path('quiz/<int:quiz_id>/', views.quiz_detail, name='quiz_detail'),
    path('quiz/<int:quiz_id>/take/', views.take_quiz, name='take_quiz'),
    path('quiz/<int:quiz_id>/save-answer/', views.save_answer, name='save_answer'),
    path('quiz/<int:quiz_id>/submit/', views.submit_quiz, name='submit_quiz'),
    path('quiz/<int:quiz_id>/time/', views.get_time_remaining, name='get_time'),
    path('result/<int:attempt_id>/', views.quiz_result, name='quiz_result'),
    path('dashboard/', views.dashboard, name='dashboard'),
]