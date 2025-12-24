import os
import django
import random

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quizsite.settings')
django.setup()

from quiz.models import Quiz, Question, Choice

def create_multiple_quizzes():
    # Clear existing data
    Quiz.objects.all().delete()
    
    # Quiz data with questions and answers
    quiz_data = [
        {
            'title': 'General Knowledge Challenge',
            'questions': [
                {
                    'text': 'What is the capital of France?',
                    'choices': [
                        {'text': 'London', 'is_correct': False},
                        {'text': 'Berlin', 'is_correct': False},
                        {'text': 'Paris', 'is_correct': True},
                        {'text': 'Madrid', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which planet is known as the Red Planet?',
                    'choices': [
                        {'text': 'Venus', 'is_correct': False},
                        {'text': 'Mars', 'is_correct': True},
                        {'text': 'Jupiter', 'is_correct': False},
                        {'text': 'Saturn', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the largest ocean on Earth?',
                    'choices': [
                        {'text': 'Atlantic Ocean', 'is_correct': False},
                        {'text': 'Indian Ocean', 'is_correct': False},
                        {'text': 'Arctic Ocean', 'is_correct': False},
                        {'text': 'Pacific Ocean', 'is_correct': True}
                    ]
                },
                {
                    'text': 'Who painted the Mona Lisa?',
                    'choices': [
                        {'text': 'Vincent van Gogh', 'is_correct': False},
                        {'text': 'Leonardo da Vinci', 'is_correct': True},
                        {'text': 'Pablo Picasso', 'is_correct': False},
                        {'text': 'Michelangelo', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the smallest country in the world?',
                    'choices': [
                        {'text': 'Monaco', 'is_correct': False},
                        {'text': 'Vatican City', 'is_correct': True},
                        {'text': 'San Marino', 'is_correct': False},
                        {'text': 'Liechtenstein', 'is_correct': False}
                    ]
                }
            ]
        },
        {
            'title': 'Science & Technology Quiz',
            'questions': [
                {
                    'text': 'What does CPU stand for?',
                    'choices': [
                        {'text': 'Central Processing Unit', 'is_correct': True},
                        {'text': 'Computer Personal Unit', 'is_correct': False},
                        {'text': 'Central Program Unit', 'is_correct': False},
                        {'text': 'Computer Processing Unit', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the chemical symbol for gold?',
                    'choices': [
                        {'text': 'Go', 'is_correct': False},
                        {'text': 'Gd', 'is_correct': False},
                        {'text': 'Au', 'is_correct': True},
                        {'text': 'Ag', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which programming language is known as the "language of the web"?',
                    'choices': [
                        {'text': 'Python', 'is_correct': False},
                        {'text': 'Java', 'is_correct': False},
                        {'text': 'JavaScript', 'is_correct': True},
                        {'text': 'C++', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the speed of light in vacuum?',
                    'choices': [
                        {'text': '300,000 km/s', 'is_correct': False},
                        {'text': '299,792,458 m/s', 'is_correct': True},
                        {'text': '150,000 km/s', 'is_correct': False},
                        {'text': '500,000 km/s', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Who invented the World Wide Web?',
                    'choices': [
                        {'text': 'Bill Gates', 'is_correct': False},
                        {'text': 'Steve Jobs', 'is_correct': False},
                        {'text': 'Tim Berners-Lee', 'is_correct': True},
                        {'text': 'Mark Zuckerberg', 'is_correct': False}
                    ]
                }
            ]
        },
        {
            'title': 'History & Culture Quiz',
            'questions': [
                {
                    'text': 'In which year did World War II end?',
                    'choices': [
                        {'text': '1944', 'is_correct': False},
                        {'text': '1945', 'is_correct': True},
                        {'text': '1946', 'is_correct': False},
                        {'text': '1947', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which ancient wonder of the world was located in Alexandria?',
                    'choices': [
                        {'text': 'Hanging Gardens', 'is_correct': False},
                        {'text': 'Lighthouse of Alexandria', 'is_correct': True},
                        {'text': 'Colossus of Rhodes', 'is_correct': False},
                        {'text': 'Temple of Artemis', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Who was the first person to walk on the moon?',
                    'choices': [
                        {'text': 'Buzz Aldrin', 'is_correct': False},
                        {'text': 'Neil Armstrong', 'is_correct': True},
                        {'text': 'John Glenn', 'is_correct': False},
                        {'text': 'Alan Shepard', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which empire was ruled by Julius Caesar?',
                    'choices': [
                        {'text': 'Greek Empire', 'is_correct': False},
                        {'text': 'Roman Empire', 'is_correct': True},
                        {'text': 'Persian Empire', 'is_correct': False},
                        {'text': 'Egyptian Empire', 'is_correct': False}
                    ]
                },
                {
                    'text': 'In which country did the Renaissance begin?',
                    'choices': [
                        {'text': 'France', 'is_correct': False},
                        {'text': 'Germany', 'is_correct': False},
                        {'text': 'Italy', 'is_correct': True},
                        {'text': 'Spain', 'is_correct': False}
                    ]
                }
            ]
        },
        {
            'title': 'Sports & Entertainment Quiz',
            'questions': [
                {
                    'text': 'How many players are there in a basketball team on the court?',
                    'choices': [
                        {'text': '4', 'is_correct': False},
                        {'text': '5', 'is_correct': True},
                        {'text': '6', 'is_correct': False},
                        {'text': '7', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which movie won the Academy Award for Best Picture in 2020?',
                    'choices': [
                        {'text': 'Joker', 'is_correct': False},
                        {'text': 'Parasite', 'is_correct': True},
                        {'text': '1917', 'is_correct': False},
                        {'text': 'Once Upon a Time in Hollywood', 'is_correct': False}
                    ]
                },
                {
                    'text': 'In which sport would you perform a slam dunk?',
                    'choices': [
                        {'text': 'Tennis', 'is_correct': False},
                        {'text': 'Volleyball', 'is_correct': False},
                        {'text': 'Basketball', 'is_correct': True},
                        {'text': 'Badminton', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Who directed the movie "Inception"?',
                    'choices': [
                        {'text': 'Steven Spielberg', 'is_correct': False},
                        {'text': 'Christopher Nolan', 'is_correct': True},
                        {'text': 'Martin Scorsese', 'is_correct': False},
                        {'text': 'Quentin Tarantino', 'is_correct': False}
                    ]
                },
                {
                    'text': 'How often are the Summer Olympic Games held?',
                    'choices': [
                        {'text': 'Every 2 years', 'is_correct': False},
                        {'text': 'Every 3 years', 'is_correct': False},
                        {'text': 'Every 4 years', 'is_correct': True},
                        {'text': 'Every 5 years', 'is_correct': False}
                    ]
                }
            ]
        },
        {
            'title': 'Mathematics & Logic Quiz',
            'questions': [
                {
                    'text': 'What is the value of π (pi) approximately?',
                    'choices': [
                        {'text': '3.14159', 'is_correct': True},
                        {'text': '2.71828', 'is_correct': False},
                        {'text': '1.41421', 'is_correct': False},
                        {'text': '2.30259', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is 15% of 200?',
                    'choices': [
                        {'text': '25', 'is_correct': False},
                        {'text': '30', 'is_correct': True},
                        {'text': '35', 'is_correct': False},
                        {'text': '40', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the square root of 144?',
                    'choices': [
                        {'text': '11', 'is_correct': False},
                        {'text': '12', 'is_correct': True},
                        {'text': '13', 'is_correct': False},
                        {'text': '14', 'is_correct': False}
                    ]
                },
                {
                    'text': 'In a right triangle, what is the longest side called?',
                    'choices': [
                        {'text': 'Adjacent', 'is_correct': False},
                        {'text': 'Opposite', 'is_correct': False},
                        {'text': 'Hypotenuse', 'is_correct': True},
                        {'text': 'Base', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What comes next in the sequence: 2, 4, 8, 16, ?',
                    'choices': [
                        {'text': '24', 'is_correct': False},
                        {'text': '28', 'is_correct': False},
                        {'text': '32', 'is_correct': True},
                        {'text': '36', 'is_correct': False}
                    ]
                }
            ]
        },
        {
            'title': 'Geography & Nature Quiz',
            'questions': [
                {
                    'text': 'Which is the longest river in the world?',
                    'choices': [
                        {'text': 'Amazon River', 'is_correct': False},
                        {'text': 'Nile River', 'is_correct': True},
                        {'text': 'Mississippi River', 'is_correct': False},
                        {'text': 'Yangtze River', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the highest mountain in the world?',
                    'choices': [
                        {'text': 'K2', 'is_correct': False},
                        {'text': 'Mount Everest', 'is_correct': True},
                        {'text': 'Kangchenjunga', 'is_correct': False},
                        {'text': 'Lhotse', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which continent has the most countries?',
                    'choices': [
                        {'text': 'Asia', 'is_correct': False},
                        {'text': 'Europe', 'is_correct': False},
                        {'text': 'Africa', 'is_correct': True},
                        {'text': 'South America', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the largest desert in the world?',
                    'choices': [
                        {'text': 'Sahara Desert', 'is_correct': False},
                        {'text': 'Gobi Desert', 'is_correct': False},
                        {'text': 'Antarctica', 'is_correct': True},
                        {'text': 'Arabian Desert', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which animal is known as the "King of the Jungle"?',
                    'choices': [
                        {'text': 'Tiger', 'is_correct': False},
                        {'text': 'Lion', 'is_correct': True},
                        {'text': 'Elephant', 'is_correct': False},
                        {'text': 'Leopard', 'is_correct': False}
                    ]
                }
            ]
        },
        {
            'title': 'Food & Cooking Quiz',
            'questions': [
                {
                    'text': 'Which spice is derived from the Crocus flower?',
                    'choices': [
                        {'text': 'Turmeric', 'is_correct': False},
                        {'text': 'Saffron', 'is_correct': True},
                        {'text': 'Paprika', 'is_correct': False},
                        {'text': 'Cinnamon', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the main ingredient in guacamole?',
                    'choices': [
                        {'text': 'Tomato', 'is_correct': False},
                        {'text': 'Avocado', 'is_correct': True},
                        {'text': 'Onion', 'is_correct': False},
                        {'text': 'Pepper', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which country is famous for inventing pizza?',
                    'choices': [
                        {'text': 'France', 'is_correct': False},
                        {'text': 'Italy', 'is_correct': True},
                        {'text': 'Greece', 'is_correct': False},
                        {'text': 'Spain', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What type of pastry is used to make profiteroles?',
                    'choices': [
                        {'text': 'Puff pastry', 'is_correct': False},
                        {'text': 'Choux pastry', 'is_correct': True},
                        {'text': 'Shortcrust pastry', 'is_correct': False},
                        {'text': 'Filo pastry', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which vitamin is produced when skin is exposed to sunlight?',
                    'choices': [
                        {'text': 'Vitamin A', 'is_correct': False},
                        {'text': 'Vitamin B', 'is_correct': False},
                        {'text': 'Vitamin C', 'is_correct': False},
                        {'text': 'Vitamin D', 'is_correct': True}
                    ]
                }
            ]
        },
        {
            'title': 'Literature & Language Quiz',
            'questions': [
                {
                    'text': 'Who wrote the novel "Pride and Prejudice"?',
                    'choices': [
                        {'text': 'Charlotte Brontë', 'is_correct': False},
                        {'text': 'Jane Austen', 'is_correct': True},
                        {'text': 'Emily Dickinson', 'is_correct': False},
                        {'text': 'Virginia Woolf', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What is the first book in the Harry Potter series?',
                    'choices': [
                        {'text': 'Chamber of Secrets', 'is_correct': False},
                        {'text': 'Philosopher\'s Stone', 'is_correct': True},
                        {'text': 'Prisoner of Azkaban', 'is_correct': False},
                        {'text': 'Goblet of Fire', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Which language has the most native speakers worldwide?',
                    'choices': [
                        {'text': 'English', 'is_correct': False},
                        {'text': 'Spanish', 'is_correct': False},
                        {'text': 'Mandarin Chinese', 'is_correct': True},
                        {'text': 'Hindi', 'is_correct': False}
                    ]
                },
                {
                    'text': 'Who wrote "Romeo and Juliet"?',
                    'choices': [
                        {'text': 'Charles Dickens', 'is_correct': False},
                        {'text': 'William Shakespeare', 'is_correct': True},
                        {'text': 'Mark Twain', 'is_correct': False},
                        {'text': 'Oscar Wilde', 'is_correct': False}
                    ]
                },
                {
                    'text': 'What does the word "bibliography" mean?',
                    'choices': [
                        {'text': 'Study of books', 'is_correct': False},
                        {'text': 'List of books', 'is_correct': True},
                        {'text': 'Writing books', 'is_correct': False},
                        {'text': 'Collecting books', 'is_correct': False}
                    ]
                }
            ]
        }
    ]
    
    # Create quizzes
    for quiz_info in quiz_data:
        quiz = Quiz.objects.create(title=quiz_info['title'])
        
        for i, question_info in enumerate(quiz_info['questions'], 1):
            question = Question.objects.create(
                quiz=quiz,
                text=question_info['text'],
                order=i
            )
            
            for choice_info in question_info['choices']:
                Choice.objects.create(
                    question=question,
                    text=choice_info['text'],
                    is_correct=choice_info['is_correct']
                )
    
    print(f"Successfully created {len(quiz_data)} quizzes with multiple questions!")
    print("Quiz titles created:")
    for quiz in Quiz.objects.all():
        print(f"- {quiz.title} ({quiz.get_questions().count()} questions)")

if __name__ == '__main__':
    create_multiple_quizzes()