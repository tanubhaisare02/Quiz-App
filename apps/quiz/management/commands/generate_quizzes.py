from django.core.management.base import BaseCommand
from quiz.models import Quiz, Question, Choice

class Command(BaseCommand):
    help = 'Generates a comprehensive set of sample quizzes'

    def handle(self, *args, **options):
        # Quiz data
        quiz_data = [
            {
                'title': 'Python Programming Basics',
                'description': 'Test your knowledge of Python fundamentals',
                'difficulty': 'easy',
                'questions': [
                    {
                        'text': 'What is the correct way to create a list in Python?',
                        'choices': [
                            ('my_list = []', True),
                            ('my_list = ()', False),
                            ('my_list = {}', False),
                            ('my_list = ""', False)
                        ]
                    },
                    {
                        'text': 'Which keyword is used to define a function in Python?',
                        'choices': [
                            ('function', False),
                            ('def', True),
                            ('func', False),
                            ('define', False)
                        ]
                    },
                    {
                        'text': 'What does len() function return?',
                        'choices': [
                            ('Length of an object', True),
                            ('Last element', False),
                            ('First element', False),
                            ('Type of object', False)
                        ]
                    }
                ]
            },
            {
                'title': 'Web Development Fundamentals',
                'description': 'HTML, CSS, and JavaScript basics',
                'difficulty': 'medium',
                'questions': [
                    {
                        'text': 'Which HTML tag is used for the largest heading?',
                        'choices': [
                            ('<h1>', True),
                            ('<h6>', False),
                            ('<header>', False),
                            ('<title>', False)
                        ]
                    },
                    {
                        'text': 'What does CSS stand for?',
                        'choices': [
                            ('Cascading Style Sheets', True),
                            ('Computer Style Sheets', False),
                            ('Creative Style Sheets', False),
                            ('Colorful Style Sheets', False)
                        ]
                    },
                    {
                        'text': 'Which method is used to add an element to the end of an array in JavaScript?',
                        'choices': [
                            ('append()', False),
                            ('push()', True),
                            ('add()', False),
                            ('insert()', False)
                        ]
                    }
                ]
            },
            {
                'title': 'Database Management',
                'description': 'SQL and database concepts',
                'difficulty': 'medium',
                'questions': [
                    {
                        'text': 'Which SQL command is used to retrieve data from a database?',
                        'choices': [
                            ('GET', False),
                            ('SELECT', True),
                            ('RETRIEVE', False),
                            ('FETCH', False)
                        ]
                    },
                    {
                        'text': 'What does CRUD stand for in database operations?',
                        'choices': [
                            ('Create, Read, Update, Delete', True),
                            ('Copy, Read, Update, Delete', False),
                            ('Create, Retrieve, Update, Delete', False),
                            ('Create, Read, Upload, Delete', False)
                        ]
                    }
                ]
            },
            {
                'title': 'Machine Learning Basics',
                'description': 'Introduction to ML concepts',
                'difficulty': 'hard',
                'questions': [
                    {
                        'text': 'What is supervised learning?',
                        'choices': [
                            ('Learning with labeled data', True),
                            ('Learning without data', False),
                            ('Learning with unlabeled data', False),
                            ('Learning with partial data', False)
                        ]
                    },
                    {
                        'text': 'Which algorithm is commonly used for classification?',
                        'choices': [
                            ('Linear Regression', False),
                            ('Decision Tree', True),
                            ('K-means', False),
                            ('PCA', False)
                        ]
                    }
                ]
            }
        ]

        self.stdout.write('Generating quizzes...')
        
        for quiz_info in quiz_data:
            if Quiz.objects.filter(title=quiz_info['title']).exists():
                self.stdout.write(f"Quiz '{quiz_info['title']}' already exists, skipping...")
                continue
                
            quiz = Quiz.objects.create(
                title=quiz_info['title'],
                description=quiz_info['description']
            )
            
            self.stdout.write(f"Created quiz: {quiz.title}")
            
            for q_data in quiz_info['questions']:
                question = Question.objects.create(
                    quiz=quiz,
                    text=q_data['text']
                )
                
                for choice_text, is_correct in q_data['choices']:
                    Choice.objects.create(
                        question=question,
                        text=choice_text,
                        is_correct=is_correct
                    )
            
            self.stdout.write(self.style.SUCCESS(f"  Added {len(quiz_info['questions'])} questions"))
        
        self.stdout.write(self.style.SUCCESS(f"\nTotal quizzes in database: {Quiz.objects.count()}"))
