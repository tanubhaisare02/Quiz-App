import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quizsite.settings')
django.setup()

from quiz.models import Quiz, Question, Choice
from django.contrib.auth.models import User

# Clear existing data
Quiz.objects.all().delete()
User.objects.filter(username='testuser').delete()

# Create sample quizzes
quiz1 = Quiz.objects.create(title="Python Basics")
quiz2 = Quiz.objects.create(title="Web Development")
quiz3 = Quiz.objects.create(title="General Knowledge")

# Python Basics Quiz
q1 = Question.objects.create(quiz=quiz1, text="What is the correct way to create a list in Python?", order=1)
Choice.objects.create(question=q1, text="list = []", is_correct=True)
Choice.objects.create(question=q1, text="list = ()", is_correct=False)
Choice.objects.create(question=q1, text="list = {}", is_correct=False)
Choice.objects.create(question=q1, text="list = <>", is_correct=False)

q2 = Question.objects.create(quiz=quiz1, text="Which keyword is used to define a function in Python?", order=2)
Choice.objects.create(question=q2, text="function", is_correct=False)
Choice.objects.create(question=q2, text="def", is_correct=True)
Choice.objects.create(question=q2, text="func", is_correct=False)
Choice.objects.create(question=q2, text="define", is_correct=False)

q3 = Question.objects.create(quiz=quiz1, text="What is the output of print(2 ** 3)?", order=3)
Choice.objects.create(question=q3, text="6", is_correct=False)
Choice.objects.create(question=q3, text="8", is_correct=True)
Choice.objects.create(question=q3, text="9", is_correct=False)
Choice.objects.create(question=q3, text="23", is_correct=False)

# Web Development Quiz
q4 = Question.objects.create(quiz=quiz2, text="What does HTML stand for?", order=1)
Choice.objects.create(question=q4, text="Hyper Text Markup Language", is_correct=True)
Choice.objects.create(question=q4, text="High Tech Modern Language", is_correct=False)
Choice.objects.create(question=q4, text="Home Tool Markup Language", is_correct=False)
Choice.objects.create(question=q4, text="Hyperlink and Text Markup Language", is_correct=False)

q5 = Question.objects.create(quiz=quiz2, text="Which CSS property is used to change the text color?", order=2)
Choice.objects.create(question=q5, text="font-color", is_correct=False)
Choice.objects.create(question=q5, text="text-color", is_correct=False)
Choice.objects.create(question=q5, text="color", is_correct=True)
Choice.objects.create(question=q5, text="background-color", is_correct=False)

q6 = Question.objects.create(quiz=quiz2, text="What is the correct HTML element for the largest heading?", order=3)
Choice.objects.create(question=q6, text="<h1>", is_correct=True)
Choice.objects.create(question=q6, text="<h6>", is_correct=False)
Choice.objects.create(question=q6, text="<heading>", is_correct=False)
Choice.objects.create(question=q6, text="<header>", is_correct=False)

# General Knowledge Quiz
q7 = Question.objects.create(quiz=quiz3, text="What is the capital of France?", order=1)
Choice.objects.create(question=q7, text="London", is_correct=False)
Choice.objects.create(question=q7, text="Berlin", is_correct=False)
Choice.objects.create(question=q7, text="Paris", is_correct=True)
Choice.objects.create(question=q7, text="Madrid", is_correct=False)

q8 = Question.objects.create(quiz=quiz3, text="Which planet is known as the Red Planet?", order=2)
Choice.objects.create(question=q8, text="Venus", is_correct=False)
Choice.objects.create(question=q8, text="Mars", is_correct=True)
Choice.objects.create(question=q8, text="Jupiter", is_correct=False)
Choice.objects.create(question=q8, text="Saturn", is_correct=False)

q9 = Question.objects.create(quiz=quiz3, text="What is the largest ocean on Earth?", order=3)
Choice.objects.create(question=q9, text="Atlantic Ocean", is_correct=False)
Choice.objects.create(question=q9, text="Indian Ocean", is_correct=False)
Choice.objects.create(question=q9, text="Arctic Ocean", is_correct=False)
Choice.objects.create(question=q9, text="Pacific Ocean", is_correct=True)

# Create a regular user if it doesn't exist
if not User.objects.filter(username='testuser').exists():
    User.objects.create_user(username='testuser', email='test@example.com', password='testpass123')

print("Database populated successfully!")
print("Test user: testuser / testpass123")
print("You can now register new users or use the test user to login.")