def grade_quiz(quiz, submitted_answers):
    """
    Grades a quiz attempt server-side.
    
    :param quiz: Quiz model instance
    :param submitted_answers: dict of {question_id_str: 'selected_option_char'}
    :return: dict with score, total_marks, and breakdown of correct/incorrect
    """
    score = 0
    total_marks = quiz.total_marks
    breakdown = []
    
    # Pre-fetch all questions to a dict for fast lookup
    questions_dict = {str(q.id): q for q in quiz.questions}
    
    for q_id_str, selected_option in submitted_answers.items():
        if q_id_str not in questions_dict:
            continue
            
        q = questions_dict[q_id_str]
        is_correct = (q.correct_option == selected_option)
        
        if is_correct:
            score += q.marks
            
        breakdown.append({
            'question_id': q.id,
            'question_text': q.question_text,
            'selected': selected_option,
            'correct': q.correct_option,
            'is_correct': is_correct,
            'marks_awarded': q.marks if is_correct else 0,
            'marks_possible': q.marks
        })
        
    # Check for unanswered questions
    answered_ids = submitted_answers.keys()
    for q_id_str, q in questions_dict.items():
        if q_id_str not in answered_ids:
            breakdown.append({
                'question_id': q.id,
                'question_text': q.question_text,
                'selected': None,
                'correct': q.correct_option,
                'is_correct': False,
                'marks_awarded': 0,
                'marks_possible': q.marks
            })
            
    return {
        'score': score,
        'total_marks': total_marks,
        'breakdown': breakdown
    }
