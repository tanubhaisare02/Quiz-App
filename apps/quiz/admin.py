from django.contrib import admin
from .models import Quiz, Question, Choice, QuizAttempt, UserAnswer

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4
    max_num = 4

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    show_change_link = True

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'question_count']
    list_filter = ['created_at']
    search_fields = ['title', 'description']
    inlines = [QuestionInline]
    
    def question_count(self, obj):
        return obj.get_questions().count()
    question_count.short_description = 'Questions'

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'quiz', 'order']
    list_filter = ['quiz']
    search_fields = ['text']
    inlines = [ChoiceInline]
    list_editable = ['order']

@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ['text', 'question', 'is_correct']
    list_filter = ['is_correct', 'question__quiz']
    search_fields = ['text']
    list_editable = ['is_correct']

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'score', 'total_questions', 'get_percentage', 'is_completed', 'completed_at']
    list_filter = ['is_completed', 'quiz', 'completed_at']
    search_fields = ['user__username', 'quiz__title']
    readonly_fields = ['started_at', 'completed_at', 'session_key']

@admin.register(UserAnswer)
class UserAnswerAdmin(admin.ModelAdmin):
    list_display = ['attempt', 'question', 'selected_choice', 'is_correct', 'is_skipped']
    list_filter = ['is_correct', 'is_skipped', 'attempt__quiz']
    search_fields = ['attempt__user__username', 'question__text']
