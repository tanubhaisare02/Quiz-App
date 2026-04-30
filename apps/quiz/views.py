from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_POST
from django.utils import timezone
from django.db import transaction
import uuid
from .models import Quiz, Question, Choice, QuizAttempt, UserAnswer

def home(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz/home.html', {'quizzes': quizzes})

def quiz_list(request):
    quizzes = Quiz.objects.all()
    user_attempts = []
    if request.user.is_authenticated:
        user_attempts = QuizAttempt.objects.filter(user=request.user, is_completed=True)
    return render(request, 'quiz/quiz_list.html', {
        'quizzes': quizzes,
        'user_attempts': user_attempts
    })

@login_required
def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    try:
        attempt = QuizAttempt.objects.get(user=request.user, quiz=quiz, is_completed=True)
        return render(request, 'quiz/already_attempted.html', {'quiz': quiz, 'attempt': attempt})
    except QuizAttempt.DoesNotExist:
        return render(request, 'quiz/quiz_detail.html', {'quiz': quiz})

@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    
    # Check if user already completed this quiz
    existing_attempt = QuizAttempt.objects.filter(user=request.user, quiz=quiz, is_completed=True).first()
    if existing_attempt:
        messages.warning(request, 'You have already completed this quiz.')
        return redirect('quiz:quiz_detail', quiz_id=quiz_id)
    
    # Get or create incomplete attempt
    attempt, created = QuizAttempt.objects.get_or_create(
        user=request.user,
        quiz=quiz,
        is_completed=False,
        defaults={
            'total_questions': quiz.get_questions().count(),
            'session_key': str(uuid.uuid4())
        }
    )
    
    if created:
        request.session['quiz_session'] = attempt.session_key
    
    questions = quiz.get_questions()
    current_question_index = request.GET.get('q', 1)
    try:
        current_question_index = int(current_question_index)
        if current_question_index < 1 or current_question_index > questions.count():
            current_question_index = 1
    except ValueError:
        current_question_index = 1
    
    current_question = questions[current_question_index - 1] if questions else None
    
    # Get user's previous answer for this question
    user_answer = UserAnswer.objects.filter(
        attempt=attempt, 
        question=current_question
    ).first() if current_question else None
    
    # Calculate answered questions and progress
    answered_questions = UserAnswer.objects.filter(attempt=attempt).values_list('question_id', flat=True)
    answered_count = len(answered_questions)
    total_questions = questions.count()
    remaining_count = total_questions - answered_count
    progress_percentage = (answered_count / total_questions * 100) if total_questions > 0 else 0
    
    context = {
        'quiz': quiz,
        'attempt': attempt,
        'current_question': current_question,
        'current_index': current_question_index,
        'total_questions': total_questions,
        'user_answer': user_answer,
        'questions': questions,
        'answered_questions': answered_questions,
        'answered_count': answered_count,
        'remaining_count': remaining_count,
        'progress_percentage': progress_percentage,
    }
    
    return render(request, 'quiz/take_quiz.html', context)

@login_required
def quiz_result(request, attempt_id):
    attempt = get_object_or_404(QuizAttempt, id=attempt_id, user=request.user)
    user_answers = UserAnswer.objects.filter(attempt=attempt).select_related('question', 'selected_choice')
    return render(request, 'quiz/result.html', {'attempt': attempt, 'user_answers': user_answers})

@login_required
def dashboard(request):
    attempts = QuizAttempt.objects.filter(user=request.user, is_completed=True).order_by('-completed_at')
    
    # Calculate average score
    average_score = 0
    if attempts.exists():
        total_percentage = sum(attempt.get_percentage() for attempt in attempts)
        average_score = round(total_percentage / attempts.count(), 1)
    
    context = {
        'attempts': attempts,
        'average_score': average_score,
    }
    return render(request, 'quiz/dashboard.html', context)

@login_required
@csrf_protect
@require_POST
def save_answer(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    attempt = get_object_or_404(QuizAttempt, user=request.user, quiz=quiz, is_completed=False)
    
    question_id = request.POST.get('question_id')
    choice_id = request.POST.get('choice_id')
    
    question = get_object_or_404(Question, id=question_id, quiz=quiz)
    
    with transaction.atomic():
        # Delete existing answer
        UserAnswer.objects.filter(attempt=attempt, question=question).delete()
        
        if choice_id:  # Not skipped
            choice = get_object_or_404(Choice, id=choice_id, question=question)
            UserAnswer.objects.create(
                attempt=attempt,
                question=question,
                selected_choice=choice,
                is_correct=choice.is_correct,
                is_skipped=False
            )
        else:  # Skipped
            UserAnswer.objects.create(
                attempt=attempt,
                question=question,
                is_skipped=True
            )
    
    return JsonResponse({'success': True})

@login_required
@csrf_protect
@require_POST
def submit_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    attempt = get_object_or_404(QuizAttempt, user=request.user, quiz=quiz, is_completed=False)
    
    return finalize_quiz(attempt)

@login_required
def get_time_remaining(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    attempt = get_object_or_404(QuizAttempt, user=request.user, quiz=quiz, is_completed=False)
    
    if quiz.time_limit:
        elapsed = timezone.now() - attempt.started_at
        remaining = quiz.time_limit - elapsed.total_seconds()
        remaining = max(0, remaining)
    else:
        remaining = None
    
    return JsonResponse({'time_remaining': remaining})

def finalize_quiz(attempt):
    with transaction.atomic():
        # Calculate score
        user_answers = UserAnswer.objects.filter(attempt=attempt)
        score = sum(1 for answer in user_answers if answer.is_correct)
        
        attempt.score = score
        attempt.is_completed = True
        attempt.completed_at = timezone.now()
        attempt.save()
    
    return redirect('quiz:quiz_result', attempt_id=attempt.id)