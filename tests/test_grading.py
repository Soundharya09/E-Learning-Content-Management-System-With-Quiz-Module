import pytest
from app.utils.grading import grade_quiz

class MockQuestion:
    def __init__(self, id, text, correct, marks):
        self.id = id
        self.question_text = text
        self.correct_option = correct
        self.marks = marks

class MockQuiz:
    def __init__(self, questions):
        self.questions = questions
        self.total_marks = sum(q.marks for q in questions)

@pytest.fixture
def sample_quiz():
    q1 = MockQuestion(1, "What is 2+2?", "A", 1) # A is correct
    q2 = MockQuestion(2, "Capital of France?", "B", 2) # B is correct
    q3 = MockQuestion(3, "Is sky blue?", "C", 1) # C is correct
    return MockQuiz([q1, q2, q3])

def test_grade_quiz_all_correct(sample_quiz):
    submitted = {'1': 'A', '2': 'B', '3': 'C'}
    result = grade_quiz(sample_quiz, submitted)
    
    assert result['score'] == 4
    assert result['total_marks'] == 4
    assert len(result['breakdown']) == 3
    assert all(b['is_correct'] for b in result['breakdown'])

def test_grade_quiz_partial_correct(sample_quiz):
    submitted = {'1': 'A', '2': 'A', '3': 'C'}
    result = grade_quiz(sample_quiz, submitted)
    
    assert result['score'] == 2 # q1(1) + q3(1)
    assert result['total_marks'] == 4
    
    q2_result = next(b for b in result['breakdown'] if b['question_id'] == 2)
    assert q2_result['is_correct'] is False
    assert q2_result['selected'] == 'A'
    assert q2_result['marks_awarded'] == 0

def test_grade_quiz_missing_answers(sample_quiz):
    submitted = {'1': 'A'}
    result = grade_quiz(sample_quiz, submitted)
    
    assert result['score'] == 1
    assert result['total_marks'] == 4
    
    missing_q2 = next(b for b in result['breakdown'] if b['question_id'] == 2)
    assert missing_q2['selected'] is None
    assert missing_q2['is_correct'] is False
    assert missing_q2['marks_awarded'] == 0
