import os
import django
import random

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quizsite.settings')
django.setup()

from quiz.models import Quiz, Question, Choice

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
                    ('&lt;h6&gt;', False),
                    ('&lt;h1&gt;', True),
                    ('&lt;header&gt;', False),
                    ('&lt;title&gt;', False)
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
    },
    {
        'title': 'JavaScript Advanced Concepts',
        'description': 'Advanced JavaScript programming',
        'difficulty': 'hard',
        'questions': [
            {
                'text': 'What is a closure in JavaScript?',
                'choices': [
                    ('A function with access to outer scope', True),
                    ('A closed function', False),
                    ('A function without parameters', False),
                    ('A function that returns nothing', False)
                ]
            },
            {
                'text': 'What does "this" keyword refer to in JavaScript?',
                'choices': [
                    ('Current object context', True),
                    ('Previous function', False),
                    ('Global window', False),
                    ('Current function', False)
                ]
            }
        ]
    },
    {
        'title': 'React.js Fundamentals',
        'description': 'React library basics',
        'difficulty': 'medium',
        'questions': [
            {
                'text': 'What is JSX in React?',
                'choices': [
                    ('JavaScript XML syntax extension', True),
                    ('Java Syntax Extension', False),
                    ('JSON XML', False),
                    ('JavaScript Extension', False)
                ]
            },
            {
                'text': 'Which hook is used for state management in functional components?',
                'choices': [
                    ('useEffect', False),
                    ('useState', True),
                    ('useContext', False),
                    ('useReducer', False)
                ]
            }
        ]
    },
    {
        'title': 'Data Structures & Algorithms',
        'description': 'Computer Science fundamentals',
        'difficulty': 'hard',
        'questions': [
            {
                'text': 'What is the time complexity of binary search?',
                'choices': [
                    ('O(log n)', True),
                    ('O(n)', False),
                    ('O(n²)', False),
                    ('O(1)', False)
                ]
            },
            {
                'text': 'Which data structure uses LIFO principle?',
                'choices': [
                    ('Queue', False),
                    ('Stack', True),
                    ('Array', False),
                    ('Tree', False)
                ]
            }
        ]
    },
    {
        'title': 'Git Version Control',
        'description': 'Git commands and workflows',
        'difficulty': 'easy',
        'questions': [
            {
                'text': 'Which command is used to initialize a Git repository?',
                'choices': [
                    ('git init', True),
                    ('git start', False),
                    ('git create', False),
                    ('git new', False)
                ]
            },
            {
                'text': 'What does "git clone" do?',
                'choices': [
                    ('Creates a copy of a repository', True),
                    ('Deletes a repository', False),
                    ('Renames a repository', False),
                    ('Merges repositories', False)
                ]
            }
        ]
    },
    {
        'title': 'API Development',
        'description': 'REST API concepts and design',
        'difficulty': 'medium',
        'questions': [
            {
                'text': 'What does REST stand for?',
                'choices': [
                    ('Representational State Transfer', True),
                    ('Remote State Transfer', False),
                    ('Relational State Transfer', False),
                    ('Responsive State Transfer', False)
                ]
            },
            {
                'text': 'Which HTTP method is used to create a new resource?',
                'choices': [
                    ('GET', False),
                    ('POST', True),
                    ('PUT', False),
                    ('DELETE', False)
                ]
            }
        ]
    },
    {
        'title': 'Cybersecurity Basics',
        'description': 'Information security fundamentals',
        'difficulty': 'medium',
        'questions': [
            {
                'text': 'What is phishing?',
                'choices': [
                    ('A social engineering attack', True),
                    ('A type of malware', False),
                    ('A network protocol', False),
                    ('A programming language', False)
                ]
            },
            {
                'text': 'What does HTTPS provide?',
                'choices': [
                    ('Encrypted communication', True),
                    ('Faster loading', False),
                    ('Better SEO', False),
                    ('Compressed data', False)
                ]
            }
        ]
    }
]

def create_quizzes():
    print("Creating quizzes...")
    
    for quiz_info in quiz_data:
        # Check if quiz already exists
        if Quiz.objects.filter(title=quiz_info['title']).exists():
            print(f"Quiz '{quiz_info['title']}' already exists, skipping...")
            continue
            
        # Create quiz
        quiz = Quiz.objects.create(
            title=quiz_info['title'],
            description=quiz_info['description']
        )
        
        print(f"Created quiz: {quiz.title}")
        
        # Create questions and choices
        for q_data in quiz_info['questions']:
            question = Question.objects.create(
                quiz=quiz,
                text=q_data['text']
            )
            
            # Create choices
            for choice_text, is_correct in q_data['choices']:
                Choice.objects.create(
                    question=question,
                    text=choice_text,
                    is_correct=is_correct
                )
        
        print(f"  Added {len(quiz_info['questions'])} questions")
    
    print(f"\nTotal quizzes in database: {Quiz.objects.count()}")

if __name__ == "__main__":
    create_quizzes()