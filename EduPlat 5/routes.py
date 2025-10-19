from flask import render_template, request, redirect, url_for, session, flash, jsonify
from app import app
from models import User, QuizResult, UserProgress, Friendship, SocialActivity, MinigameResult, UserPsychProfile
from data import TOPICS, QUIZ_QUESTIONS, MOTIVATIONAL_MESSAGES, AVAILABLE_BADGES, MINIGAMES, get_lessons_by_section, get_section_by_id, get_lesson_by_id
from psych_tests import PSYCHOLOGICAL_TESTS, calculate_test_result, get_test_result_description
from avatar_service import AvatarService
from adaptive_tests import ADAPTIVE_TESTS, calculate_vark_scores, calculate_attention_type, calculate_personality_dimensions, calculate_motivation_profile, calculate_locus_of_control, calculate_emotional_state, calculate_teaching_style, calculate_cognitive_abilities, calculate_temperament, calculate_smeshariki
from adaptive_models import AdaptiveStudentProfile
from adaptive_learning import AdaptiveLearningEngine, generate_adaptation_summary
import logging
import random
import time
from datetime import datetime, date, timedelta

# Initialize avatar service
avatar_service = AvatarService()

# Make get_test_result_description available to all templates
@app.context_processor
def inject_template_functions():
    return {
        'get_test_result_description': get_test_result_description
    }

@app.route('/')
def landing():
    """Landing page with selling main screen"""
    return render_template('selling_landing.html')

@app.route('/original')
def original_landing():
    """Original landing page"""
    return render_template('landing.html')

@app.route('/api/leads', methods=['POST'])
def submit_lead():
    """API endpoint for lead submission"""
    try:
        data = request.get_json()
        
        # Extract parent data
        parent_name = data.get('parentName', '')
        parent_phone = data.get('parentPhone', '')
        parent_email = data.get('parentEmail', '')
        
        # Extract child data
        child_name = data.get('childName', '')
        child_class = data.get('childClass', '')
        subjects = data.get('subjects', [])
        interests = data.get('interests', [])
        learning_attitude = data.get('learningAttitude', '')
        
        # Validate required fields
        if not all([parent_name, parent_phone, parent_email, child_name, child_class, learning_attitude]):
            return jsonify({
                'success': False,
                'message': 'Все обязательные поля должны быть заполнены'
            }), 400
        
        # Validate subjects selection
        if not subjects or len(subjects) == 0:
            return jsonify({
                'success': False,
                'message': 'Пожалуйста, выберите хотя бы один предмет для изучения'
            }), 400
        
        # Validate phone format
        import re
        phone_pattern = r'^\+7 \(\d{3}\) \d{3}-\d{2}-\d{2}$'
        if not re.match(phone_pattern, parent_phone):
            return jsonify({
                'success': False,
                'message': 'Неверный формат номера телефона'
            }), 400
        
        # Validate email format
        email_pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
        if not re.match(email_pattern, parent_email):
            return jsonify({
                'success': False,
                'message': 'Неверный формат email'
            }), 400
        
        # Validate class range
        class_num = int(child_class)
        if class_num < 5 or class_num > 11:
            return jsonify({
                'success': False,
                'message': 'Класс должен быть от 5 до 11'
            }), 400
        
        # Validate learning attitude
        attitude_num = int(learning_attitude)
        if attitude_num < 1 or attitude_num > 5:
            return jsonify({
                'success': False,
                'message': 'Отношение к учёбе должно быть от 1 до 5'
            }), 400
        
        # Log the lead (in production, save to database)
        print(f"New lead:")
        print(f"  Parent: {parent_name}, {parent_phone}, {parent_email}")
        print(f"  Child: {child_name}, class {child_class}, attitude {learning_attitude}")
        print(f"  Subjects: {', '.join(subjects) if subjects else 'Не указаны'}")
        print(f"  Interests: {', '.join(interests) if interests else 'Не указаны'}")
        
        # Simulate processing
        time.sleep(1)
        
        return jsonify({
            'success': True,
            'message': 'Персональное предложение отправлено на почту',
            'lead_id': f"lead_{int(time.time())}",
            'data': {
                'parent_name': parent_name,
                'parent_phone': parent_phone,
                'parent_email': parent_email,
                'child_name': child_name,
                'child_class': child_class,
                'subjects': subjects,
                'interests': interests,
                'learning_attitude': learning_attitude
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Ошибка при обработке заявки',
            'error': str(e)
        }), 500

@app.route('/test')
def test_page():
    """Test page for personality assessment"""
    return render_template('test_page.html')

@app.route('/learn')
def index():
    """Main page with subject navigation"""
    # Get or create user
    user = User.get_or_create_default()
    
    # Get user progress
    user_progress_data = UserProgress.get_by_user_id(user.id)
    total_topics = 0
    for class_data in TOPICS.values():
        sections = class_data.get('sections', [])
        for section in sections:
            total_topics += len(section.get('lessons', []))
    progress_percentage = int((len(user_progress_data.completed_topics) / total_topics) * 100) if total_topics > 0 else 0
    
    # Calculate subject progress
    history_topics = 0
    for class_num in ['5', '6', '7']:
        class_data = TOPICS.get(class_num, {})
        sections = class_data.get('sections', [])
        for section in sections:
            history_topics += len(section.get('lessons', []))
    
    all_lesson_ids = []
    for class_data in TOPICS.values():
        sections = class_data.get('sections', [])
        for section in sections:
            for lesson in section.get('lessons', []):
                all_lesson_ids.append(lesson['id'])
    
    history_completed = len([t for t in user_progress_data.completed_topics if t in all_lesson_ids])
    history_progress = int((history_completed / history_topics) * 100) if history_topics > 0 else 0
    
    subjects = [
        {"name": "История", "active": True, "route": "select_class", "progress": history_progress},
        {"name": "Математика", "active": False, "route": "#", "progress": 0},
        {"name": "Физика", "active": False, "route": "#", "progress": 0},
        {"name": "Химия", "active": False, "route": "#", "progress": 0},
        {"name": "Биология", "active": False, "route": "#", "progress": 0},
        {"name": "Литература", "active": False, "route": "#", "progress": 0}
    ]
    
    # Get achievements
    achievements = get_user_achievements(user.id, user_progress_data)
    
    # User progress summary for display
    user_progress = {
        'completed_topics': len(user_progress_data.completed_topics),
        'total_topics': total_topics,
        'progress_percentage': progress_percentage,
        'total_score': user_progress_data.total_score,
        'level': user_progress_data.level
    }
    
    return render_template('index.html', 
                         subjects=subjects, 
                         user_progress=user_progress if total_topics > 0 else None,
                         achievements=achievements)

@app.route('/select_class')
def select_class():
    """Class and section selection page"""
    selected_class = request.args.get('class', '')
    sections = []
    
    if selected_class:
        class_data = TOPICS.get(selected_class, {})
        sections = class_data.get('sections', [])
    
    classes = ['5', '6', '7']
    return render_template('select_class.html', 
                         classes=classes, 
                         selected_class=selected_class, 
                         sections=sections)

@app.route('/continue_learning/<class_num>')
def continue_learning(class_num):
    """Continue learning from where the user left off"""
    user = User.get_or_create_default()
    user_progress = UserProgress.get_by_user_id(user.id)
    
    # Find the next unfinished lesson in this class
    class_data = TOPICS.get(class_num, {})
    sections = class_data.get('sections', [])
    
    for section in sections:
        for lesson in section.get('lessons', []):
            lesson_id = f"lesson_{lesson['id']}"
            if lesson_id not in user_progress.completed_topics:
                # Found the next lesson to continue with
                return redirect(url_for('emotional_check', 
                                      class_num=class_num, 
                                      section_id=section['id'], 
                                      lesson_id=lesson['id']))
    
    # If all lessons are completed, redirect to first section
    if sections:
        return redirect(url_for('section_lessons', 
                              class_num=class_num, 
                              section_id=sections[0]['id']))
    else:
        return redirect(url_for('select_class', class_=class_num))

@app.route('/section/<class_num>/<section_id>')
def section_lessons(class_num, section_id):
    """Display lessons for a specific section"""
    section = get_section_by_id(class_num, section_id)
    if not section:
        flash('Раздел не найден', 'error')
        return redirect(url_for('select_class', class_=class_num))
    
    lessons = get_lessons_by_section(class_num, section_id)
    
    return render_template('section_lessons.html', 
                         section=section,
                         lessons=lessons,
                         class_num=class_num)

@app.route('/emotional-check/<class_num>/<topic_id>')
def emotional_check(class_num, topic_id):
    """Redirect directly to avatar selection (test moved after avatar choice)"""
    # Go directly to avatar selection, test will be after "Погнали" button
    return redirect(url_for('avatar_selection', class_num=class_num, topic_id=topic_id))

@app.route('/emotional-check/<class_num>/<topic_id>/submit', methods=['POST'])
def submit_emotional_check(class_num, topic_id):
    """Process emotional state check results - DEPRECATED, redirect to adaptive test"""
    # Redirect to avatar selection after emotional check
    return redirect(url_for('avatar_selection', class_num=class_num, topic_id=topic_id))

@app.route('/lesson/<class_num>/<topic_id>')
def lesson(class_num, topic_id):
    """Lesson page with microlessons"""
    # Get user and adaptive profile
    user = User.get_or_create_default()
    adaptive_profile = AdaptiveStudentProfile.get_by_user_id(user.id)
    
    # Check if emotional state check is needed (every 4 hours)
    if adaptive_profile.needs_emotional_check():
        # Save the intended destination
        session['return_to_lesson'] = {
            'class_num': class_num,
            'topic_id': topic_id
        }
        # Redirect to emotional state test
        return redirect(url_for('take_adaptive_test', test_id='emotional_state'))
    
    # Check if emotional check was completed (optional - can be bypassed)
    emotional_state = session.get('emotional_state')
    
    # Find the topic in the new structure
    topic = None
    class_data = TOPICS.get(class_num, {})
    sections = class_data.get('sections', [])
    
    for section in sections:
        for lesson in section.get('lessons', []):
            if lesson['id'] == topic_id:
                topic = lesson
                break
        if topic:
            break
    
    if not topic:
        flash('Урок не найден', 'error')
        return redirect(url_for('select_class'))
    
    # Store current lesson in session for quiz
    session['current_lesson'] = {
        'class': class_num,
        'topic_id': topic_id,
        'topic_name': topic['name']
    }
    
    # Get available minigames for this lesson
    available_minigames = get_minigames_for_lesson(topic_id)
    
    return render_template('lesson.html', 
                         topic=topic, 
                         class_num=class_num,
                         has_minigames=len(available_minigames) > 0,
                         minigames_count=len(available_minigames),
                         emotional_state=emotional_state)

@app.route('/microlesson/<class_num>/<topic_id>/<microlesson_id>')
def microlesson(class_num, topic_id, microlesson_id):
    """Individual microlesson page"""
    # Find the topic and microlesson in the new structure
    topic = None
    microlesson_data = None
    class_data = TOPICS.get(class_num, {})
    sections = class_data.get('sections', [])
    
    for section in sections:
        for lesson in section.get('lessons', []):
            if lesson['id'] == topic_id:
                topic = lesson
                for ml in lesson.get('mini_lessons', []):
                    if ml['id'] == microlesson_id:
                        microlesson_data = ml
                        break
                break
        if topic:
            break
    
    if not topic or not microlesson_data:
        flash('Микроурок не найден', 'error')
        return redirect(url_for('lesson', class_num=class_num, topic_id=topic_id))
    
    return render_template('microlesson.html', 
                         topic=topic, 
                         microlesson=microlesson_data,
                         class_num=class_num,
                         topic_id=topic_id)

@app.route('/quiz/<class_num>/<topic_id>')
def quiz(class_num, topic_id):
    """Quiz page for the topic"""
    # Get quiz questions for this topic
    quiz_data = QUIZ_QUESTIONS.get(f"{class_num}_{topic_id}")
    if not quiz_data:
        flash('Квиз для этой темы не найден', 'error')
        return redirect(url_for('lesson', class_num=class_num, topic_id=topic_id))
    
    return render_template('quiz.html', 
                         quiz=quiz_data, 
                         class_num=class_num, 
                         topic_id=topic_id)

@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    """Submit quiz results"""
    class_num = request.form.get('class_num')
    topic_id = request.form.get('topic_id')
    
    # Get quiz questions
    quiz_data = QUIZ_QUESTIONS.get(f"{class_num}_{topic_id}")
    if not quiz_data:
        flash('Ошибка при проверке квиза', 'error')
        return redirect(url_for('index'))
    
    # Calculate score
    score = 0
    total_questions = len(quiz_data['questions'])
    user_answers = []
    
    for i, question in enumerate(quiz_data['questions']):
        user_answer = request.form.get(f'question_{i}')
        correct_answer = question['correct']
        is_correct = user_answer == str(correct_answer)
        
        if is_correct:
            score += 1
        
        user_answers.append({
            'question': question['question'],
            'user_answer': int(user_answer) if user_answer else None,
            'correct_answer': correct_answer,
            'options': question['options'],
            'is_correct': is_correct,
            'reaction': question.get('reaction_correct' if is_correct else 'reaction_wrong', '')
        })
    
    # Get or create user
    user = User.get_or_create_default()
    
    # Save quiz result
    quiz_result = QuizResult(user.id, topic_id, score, total_questions)
    quiz_result.save()
    
    # Update user progress and check for level up
    progress = UserProgress.get_by_user_id(user.id)
    old_level = progress.level
    progress.update_progress(topic_id, score)
    new_level = progress.level
    
    # Create social activity for lesson completion
    lesson_name = session.get('current_lesson', {}).get('topic_name', 'Неизвестная тема')
    create_social_activity_for_lesson(user.id, lesson_name, score, total_questions)
    
    # Create social activity for level up if applicable
    if old_level != new_level:
        create_social_activity_for_level_up(user.id, new_level, old_level)
    
    # Update daily streak
    update_daily_streak(user.id)
    
    # Get motivational message
    motivation = get_motivational_message('quiz_completed', score, total_questions)
    
    # Check for new badges
    new_badges = check_for_new_badges(user.id, score, total_questions)
    
    # Store results in session for display
    session['quiz_results'] = {
        'score': score,
        'total': total_questions,
        'answers': user_answers,
        'topic_name': session.get('current_lesson', {}).get('topic_name', 'Неизвестная тема'),
        'motivation': motivation,
        'new_badges': new_badges
    }
    
    return redirect(url_for('quiz_results'))

@app.route('/quiz_results')
def quiz_results():
    """Display quiz results"""
    results = session.get('quiz_results')
    if not results:
        flash('Результаты квиза не найдены', 'error')
        return redirect(url_for('index'))
    
    return render_template('quiz_results.html', results=results)

@app.route('/progress')
def progress():
    """User progress page"""
    user = User.get_or_create_default()
    user_progress = UserProgress.get_by_user_id(user.id)
    quiz_results = QuizResult.get_by_user_id(user.id)
    
    # Calculate statistics
    total_topics = 0
    for class_data in TOPICS.values():
        sections = class_data.get('sections', [])
        for section in sections:
            total_topics += len(section.get('lessons', []))
    completed_topics = len(user_progress.completed_topics)
    progress_percentage = int((completed_topics / total_topics) * 100) if total_topics > 0 else 0
    
    # Get level information
    level_info = {
        'Bronze': {'min_score': 0, 'max_score': 49, 'color': 'warning'},
        'Silver': {'min_score': 50, 'max_score': 99, 'color': 'info'},
        'Gold': {'min_score': 100, 'max_score': float('inf'), 'color': 'success'}
    }
    
    current_level_info = level_info.get(user_progress.level, level_info['Bronze'])
    
    return render_template('progress.html', 
                         user=user,
                         progress=user_progress,
                         quiz_results=quiz_results,
                         completed_topics=completed_topics,
                         total_topics=total_topics,
                         progress_percentage=progress_percentage,
                         level_info=current_level_info,
                         daily_streak=get_daily_streak(user.id),
                         user_badges=get_user_badges(user.id))

def get_user_achievements(user_id, user_progress):
    """Get user achievements based on progress"""
    achievements = [
        {
            'id': 'first_step',
            'name': 'Первый шаг',
            'description': 'Начни первый урок',
            'icon': '🌟',
            'unlocked': len(user_progress.completed_topics) > 0
        },
        {
            'id': 'scholar',
            'name': 'Эрудит',
            'description': 'Пройди 5 уроков',
            'icon': '📚',
            'unlocked': len(user_progress.completed_topics) >= 5
        },
        {
            'id': 'historian',
            'name': 'Историк',
            'description': 'Изучи всю историю',
            'icon': '🏢',
            'unlocked': all(lesson_id in user_progress.completed_topics for class_data in TOPICS.values() for section in class_data.get('sections', []) for lesson in section.get('lessons', []) for lesson_id in [lesson['id']])
        },
        {
            'id': 'genius',
            'name': 'Гений',
            'description': 'Достигни Gold уровня',
            'icon': '👑',
            'unlocked': user_progress.level == 'Gold'
        },
        {
            'id': 'perfectionist',
            'name': 'Перфекционист',
            'description': 'Получи 100% в квизе',
            'icon': '✨',
            'unlocked': any(result.score == result.total_questions for result in QuizResult.get_by_user_id(user_id))
        },
        {
            'id': 'speed_learner',
            'name': 'Скоростное обучение',
            'description': 'Пройди 3 урока подряд',
            'icon': '⚡',
            'unlocked': len(user_progress.completed_topics) >= 3
        }
    ]
    
    return achievements

def update_daily_streak(user_id):
    """Update user's daily learning streak"""
    from models import get_db, save_db
    db = get_db()
    
    today = date.today().isoformat()
    streaks = db.get('daily_streaks', {})
    
    if user_id not in streaks:
        streaks[user_id] = {'current_streak': 1, 'last_date': today, 'longest_streak': 1}
    else:
        user_streak = streaks[user_id]
        last_date = datetime.fromisoformat(user_streak['last_date']).date()
        
        if last_date == date.today():
            # Already studied today
            return
        elif last_date == date.today() - timedelta(days=1):
            # Continue streak
            user_streak['current_streak'] += 1
            user_streak['last_date'] = today
            if user_streak['current_streak'] > user_streak.get('longest_streak', 0):
                user_streak['longest_streak'] = user_streak['current_streak']
        else:
            # Streak broken
            user_streak['current_streak'] = 1
            user_streak['last_date'] = today
    
    db['daily_streaks'] = streaks
    save_db(db)

def get_motivational_message(message_type, score=None, total=None):
    """Get a random motivational message"""
    messages = MOTIVATIONAL_MESSAGES.get(message_type, [])
    if not messages:
        return "🎉 Отлично!"
    
    return random.choice(messages)

def check_for_new_badges(user_id, score, total_questions):
    """Check if user earned any new badges"""
    from models import get_db, save_db
    db = get_db()
    
    user_badges = db.get('user_badges', {}).get(user_id, [])
    new_badges = []
    
    # Perfect quiz badge
    if score == total_questions and 'quiz_master' not in user_badges:
        new_badges.append({'id': 'quiz_master', 'name': 'Мастер квизов', 'icon': '🧠'})
        user_badges.append('quiz_master')
    
    # Check streak badges
    streaks = db.get('daily_streaks', {}).get(user_id, {})
    current_streak = streaks.get('current_streak', 0)
    
    if current_streak >= 7 and 'week_streak' not in user_badges:
        new_badges.append({'id': 'week_streak', 'name': 'Недельная серия', 'icon': '🔥'})
        user_badges.append('week_streak')
    
    # Save updated badges
    if new_badges:
        all_user_badges = db.get('user_badges', {})
        all_user_badges[user_id] = user_badges
        db['user_badges'] = all_user_badges
        save_db(db)
    
    return new_badges

def get_user_badges(user_id):
    """Get user's earned badges"""
    from models import get_db
    db = get_db()
    return db.get('user_badges', {}).get(user_id, [])

def get_daily_streak(user_id):
    """Get user's current daily streak"""
    from models import get_db
    db = get_db()
    
    streaks = db.get('daily_streaks', {})
    return streaks.get(user_id, {'current_streak': 0, 'longest_streak': 0})

def get_section_by_id(class_num, section_id):
    """Get section by class and section ID"""
    class_data = TOPICS.get(class_num, {})
    sections = class_data.get('sections', [])
    
    for section in sections:
        if section['id'] == section_id:
            return section
    return None

def get_lessons_by_section(class_num, section_id):
    """Get all lessons for a specific section"""
    section = get_section_by_id(class_num, section_id)
    if section:
        return section.get('lessons', [])
    return []

# Social Routes

@app.route('/social')
def social_dashboard():
    """Social dashboard with friends and activity feed"""
    user = User.get_or_create_default()
    
    # Get friends
    friends = Friendship.get_user_friends(user.id)
    
    # Get friend requests
    friend_requests = Friendship.get_friend_requests(user.id)
    
    # Get activity feed
    activities = SocialActivity.get_friends_feed(user.id)
    
    # Get user progress for sharing
    user_progress = UserProgress.get_by_user_id(user.id)
    
    # Format activities for display
    formatted_activities = []
    for activity in activities:
        friend = User.get_by_id(activity.user_id)
        if friend:
            activity_info = {
                'friend_name': friend.username,
                'type': activity.activity_type,
                'data': activity.data,
                'created_at': activity.created_at
            }
            formatted_activities.append(activity_info)
    
    return render_template('social_dashboard.html',
                         friends=friends,
                         friend_requests=friend_requests,
                         activities=formatted_activities,
                         user_progress=user_progress)

@app.route('/social/add_friend', methods=['POST'])
def add_friend():
    """Send friend request"""
    user = User.get_or_create_default()
    friend_username = request.form.get('friend_username')
    
    if not friend_username:
        flash('Введите имя друга', 'error')
        return redirect(url_for('social_dashboard'))
    
    # Find friend by username
    from models import get_db
    db = get_db()
    users = db.get("users", {})
    friend_user = None
    
    for user_id, user_data in users.items():
        if user_data['username'].lower() == friend_username.lower():
            friend_user = User.get_by_id(user_id)
            break
    
    if not friend_user:
        flash('Пользователь не найден', 'error')
        return redirect(url_for('social_dashboard'))
    
    if friend_user.id == user.id:
        flash('Нельзя добавить себя в друзья', 'error')
        return redirect(url_for('social_dashboard'))
    
    # Check if friendship already exists
    existing = Friendship.find_friendship(user.id, friend_user.id)
    if existing:
        if existing.status == 'accepted':
            flash('Вы уже друзья', 'info')
        elif existing.status == 'pending':
            flash('Запрос на дружбу уже отправлен', 'info')
        return redirect(url_for('social_dashboard'))
    
    # Send friend request
    Friendship.send_friend_request(user.id, friend_user.id)
    flash(f'Запрос на дружбу отправлен пользователю {friend_user.username}', 'success')
    
    return redirect(url_for('social_dashboard'))

@app.route('/social/accept_friend/<friendship_id>')
def accept_friend(friendship_id):
    """Accept friend request"""
    friendship = Friendship.get_by_id(friendship_id)
    if friendship:
        friendship.accept()
        flash('Запрос на дружбу принят', 'success')
        
        # Create social activity
        user = User.get_by_id(friendship.friend_id)
        friend = User.get_by_id(friendship.user_id)
        if user and friend:
            SocialActivity.create_activity(
                user.id, 
                'new_friend', 
                {'friend_name': friend.username}
            )
    
    return redirect(url_for('social_dashboard'))

@app.route('/social/decline_friend/<friendship_id>')
def decline_friend(friendship_id):
    """Decline friend request"""
    friendship = Friendship.get_by_id(friendship_id)
    if friendship:
        friendship.decline()
        flash('Запрос на дружбу отклонён', 'info')
    
    return redirect(url_for('social_dashboard'))

@app.route('/social/leaderboard')
def leaderboard():
    """Show leaderboard of friends"""
    user = User.get_or_create_default()
    friends = Friendship.get_user_friends(user.id)
    
    # Get progress for user and friends
    leaderboard_data = []
    
    # Add current user
    user_progress = UserProgress.get_by_user_id(user.id)
    leaderboard_data.append({
        'username': user.username,
        'total_score': user_progress.total_score,
        'level': user_progress.level,
        'completed_topics': len(user_progress.completed_topics),
        'is_current_user': True
    })
    
    # Add friends
    for friend in friends:
        friend_progress = UserProgress.get_by_user_id(friend.id)
        leaderboard_data.append({
            'username': friend.username,
            'total_score': friend_progress.total_score,
            'level': friend_progress.level,
            'completed_topics': len(friend_progress.completed_topics),
            'is_current_user': False
        })
    
    # Sort by total score (descending)
    leaderboard_data.sort(key=lambda x: x['total_score'], reverse=True)
    
    # Add ranks
    for i, data in enumerate(leaderboard_data):
        data['rank'] = i + 1
    
    return render_template('leaderboard.html', leaderboard=leaderboard_data)

@app.route('/social/profile/<user_id>')
def friend_profile(user_id):
    """View friend's profile and progress"""
    current_user = User.get_or_create_default()
    friend = User.get_by_id(user_id)
    
    if not friend:
        flash('Пользователь не найден', 'error')
        return redirect(url_for('social_dashboard'))
    
    # Check if they are friends
    friendship = Friendship.find_friendship(current_user.id, friend.id)
    if not friendship or friendship.status != 'accepted':
        flash('Вы можете просматривать профили только друзей', 'error')
        return redirect(url_for('social_dashboard'))
    
    # Get friend's progress
    friend_progress = UserProgress.get_by_user_id(friend.id)
    friend_badges = get_user_badges(friend.id)
    
    # Get recent quiz results
    recent_results = QuizResult.get_by_user_id(friend.id)
    recent_results = recent_results[-5:]  # Last 5 results
    
    return render_template('friend_profile.html',
                         friend=friend,
                         friend_progress=friend_progress,
                         friend_badges=friend_badges,
                         recent_results=recent_results)

# Helper function to create social activities
def create_social_activity_for_lesson(user_id, lesson_name, score, total_questions):
    """Create social activity when user completes lesson"""
    activity_data = {
        'lesson_name': lesson_name,
        'score': score,
        'total_questions': total_questions
    }
    
    # Create different activity types based on performance
    if score == total_questions:
        SocialActivity.create_activity(user_id, 'quiz_perfect', activity_data)
    elif score >= total_questions * 0.8:  # 80% or higher
        SocialActivity.create_activity(user_id, 'quiz_excellent', activity_data)
    else:
        SocialActivity.create_activity(user_id, 'lesson_completed', activity_data)

def create_social_activity_for_level_up(user_id, new_level, old_level):
    """Create social activity when user levels up"""
    activity_data = {
        'new_level': new_level,
        'old_level': old_level
    }
    SocialActivity.create_activity(user_id, 'level_up', activity_data)

# Minigame utility functions
def get_minigames_for_lesson(lesson_id):
    """Get all minigames available for a specific lesson"""
    return MINIGAMES.get(lesson_id, [])

def create_social_activity_for_minigame(user_id, lesson_id, game_type, score, max_score):
    """Create social activity when user achieves high score in minigame"""
    if score >= max_score * 0.9:  # 90% or higher
        activity_data = {
            'lesson_id': lesson_id,
            'game_type': game_type,
            'score': score,
            'max_score': max_score
        }
        SocialActivity.create_activity(user_id, 'minigame_high_score', activity_data)

# Minigame routes
@app.route('/lesson/<class_num>/<lesson_id>/minigames')
def lesson_minigames(class_num, lesson_id):
    """Display available minigames for a lesson"""
    # Find the lesson to get context
    lesson = get_lesson_by_id(class_num, lesson_id)
    if not lesson:
        flash('Урок не найден', 'error')
        return redirect(url_for('select_class'))
    
    # Get available minigames
    minigames = get_minigames_for_lesson(lesson_id)
    
    # Get user's previous results
    user = User.get_or_create_default()
    user_results = MinigameResult.get_by_user_and_lesson(user.id, lesson_id)
    
    # Create results lookup for template
    results_by_game = {}
    for result in user_results:
        game_type = result.game_type
        if game_type not in results_by_game or result.score > results_by_game[game_type]['score']:
            results_by_game[game_type] = {
                'score': result.score,
                'max_score': result.max_score,
                'time_taken': result.time_taken,
                'completed_at': result.completed_at
            }
    
    return render_template('lesson_minigames.html',
                         lesson=lesson,
                         minigames=minigames,
                         results=results_by_game,
                         class_num=class_num)

@app.route('/minigame/<class_num>/<lesson_id>/<game_type>')
def play_minigame(class_num, lesson_id, game_type):
    """Play a specific minigame"""
    # Find the lesson and minigame
    lesson = get_lesson_by_id(class_num, lesson_id)
    if not lesson:
        flash('Урок не найден', 'error')
        return redirect(url_for('select_class'))
    
    minigames = get_minigames_for_lesson(lesson_id)
    current_game = None
    
    for game in minigames:
        if game['type'] == game_type:
            current_game = game
            break
    
    if not current_game:
        flash('Мини-игра не найдена', 'error')
        return redirect(url_for('lesson_minigames', class_num=class_num, lesson_id=lesson_id))
    
    # Get user's best score for this game
    user = User.get_or_create_default()
    user_results = MinigameResult.get_by_user_and_lesson(user.id, lesson_id)
    best_score = 0
    
    for result in user_results:
        if result.game_type == game_type and result.score > best_score:
            best_score = result.score
    
    return render_template(f'minigames/{game_type}.html',
                         lesson=lesson,
                         game=current_game,
                         best_score=best_score,
                         class_num=class_num,
                         lesson_id=lesson_id)

@app.route('/minigame/<class_num>/<lesson_id>/<game_type>/submit', methods=['POST'])
def submit_minigame_result(class_num, lesson_id, game_type):
    """Submit minigame result"""
    try:
        data = request.get_json()
        score = int(data.get('score', 0))
        max_score = int(data.get('max_score', 100))
        time_taken = data.get('time_taken')
        
        # Get user
        user = User.get_or_create_default()
        
        # Save result
        result = MinigameResult(user.id, lesson_id, game_type, score, max_score, time_taken)
        result.save()
        
        # Create social activity for high scores
        create_social_activity_for_minigame(user.id, lesson_id, game_type, score, max_score)
        
        # Get updated best score
        user_results = MinigameResult.get_by_user_and_lesson(user.id, lesson_id)
        best_score = 0
        
        for result_item in user_results:
            if result_item.game_type == game_type and result_item.score > best_score:
                best_score = result_item.score
        
        return jsonify({
            'success': True,
            'score': score,
            'max_score': max_score,
            'best_score': best_score,
            'percentage': round((score / max_score) * 100, 1) if max_score > 0 else 0
        })
        
    except Exception as e:
        logging.error(f"Error submitting minigame result: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/avatar')
def avatar():
    """Digital avatar page with adaptive psychological tests"""
    user = User.get_or_create_default()
    psych_profile = AdaptiveStudentProfile.get_by_user_id(user.id)
    
    return render_template('avatar.html',
                         user=user,
                         profile=psych_profile,
                         tests=ADAPTIVE_TESTS)

@app.route('/avatar/test/<test_name>')
def take_test(test_name):
    """Take a specific adaptive psychological test"""
    if test_name not in ADAPTIVE_TESTS:
        flash('Тест не найден', 'error')
        return redirect(url_for('avatar'))
    
    test = ADAPTIVE_TESTS[test_name]
    return render_template('adaptive_test.html',
                         test=test,
                         test_name=test_name)

@app.route('/avatar/test/<test_name>/submit', methods=['POST'])
def submit_test(test_name):
    """Submit adaptive psychological test results - redirect to adaptive test handler"""
    return submit_adaptive_test(test_name)

@app.route('/avatar/customize')
def customize_avatar():
    """Customize avatar appearance"""
    user = User.get_or_create_default()
    psych_profile = UserPsychProfile.get_by_user_id(user.id)
    
    return render_template('avatar_customize.html',
                         user=user,
                         profile=psych_profile)

@app.route('/avatar/customize/save', methods=['POST'])
def save_avatar_customization():
    """Save avatar appearance customization"""
    user = User.get_or_create_default()
    psych_profile = UserPsychProfile.get_by_user_id(user.id)
    
    # Collect appearance data
    appearance = {
        'hair_color': request.form.get('hair_color', '#8B4513'),
        'skin_tone': request.form.get('skin_tone', '#FDBCB4'),
        'eye_color': request.form.get('eye_color', '#4A90E2'),
        'clothing_style': request.form.get('clothing_style', 'casual'),
        'accessories': request.form.getlist('accessories'),
        'background': request.form.get('background', 'library')
    }
    
    psych_profile.update_avatar_appearance(appearance)
    flash('Внешность аватара сохранена!', 'success')
    
    return redirect(url_for('avatar'))

@app.route('/avatar-selection/<class_num>/<topic_id>')
def avatar_selection(class_num, topic_id):
    """Avatar selection page (test moved to after Погнали button)"""
    # Get user and adaptive profile
    user = User.get_or_create_default()
    adaptive_profile = AdaptiveStudentProfile.get_by_user_id(user.id)
    
    # Find the topic in the new structure to get section information
    topic = None
    section_id = None
    class_data = TOPICS.get(class_num, {})
    sections = class_data.get('sections', [])
    
    for section in sections:
        for lesson in section.get('lessons', []):
            if lesson['id'] == topic_id:
                topic = lesson
                section_id = section['id']
                break
        if topic:
            break
    
    if not topic:
        flash('Урок не найден', 'error')
        return redirect(url_for('select_class'))
    
    # Get suggested avatar based on lesson content - with proper error handling
    historical_figure = topic.get('historical_figure', '')
    try:
        avatar_result = avatar_service.select_avatar_for_lesson(topic['name'], class_num, section_id, topic_id) if topic else None
        if avatar_result and isinstance(avatar_result, dict) and 'name' in avatar_result:
            suggested_avatar_id = avatar_result.get('name', 'herodotus')
        else:
            suggested_avatar_id = 'herodotus'  # fallback
    except Exception as e:
        print(f"Avatar selection error: {e}")
        suggested_avatar_id = 'herodotus'  # fallback
    
    # Ensure the avatar ID exists in our dictionary
    if suggested_avatar_id not in avatar_service.available_avatars:
        suggested_avatar_id = 'herodotus'
        
    suggested_avatar = avatar_service.available_avatars[suggested_avatar_id]
    
    # Select avatars based on lesson topic
    if class_num == '5':
        # For 5th grade: suggested avatar + 4 theme-appropriate alternatives
        alternative_avatar_ids = avatar_service.select_alternative_avatars(
            topic['name'], 
            suggested_avatar_id, 
            max_count=4
        )
        
        # Build filtered dictionary with suggested + alternatives
        filtered_avatars = {suggested_avatar_id: suggested_avatar}
        for alt_id in alternative_avatar_ids:
            if alt_id in avatar_service.available_avatars:
                filtered_avatars[alt_id] = avatar_service.available_avatars[alt_id]
    else:
        filtered_avatars = avatar_service.available_avatars
    
    return render_template('avatar_selection.html',
                         lesson_title=topic['name'],
                         suggested_avatar_id=suggested_avatar_id,
                         suggested_avatar=suggested_avatar,
                         available_avatars=filtered_avatars,
                         class_num=class_num,
                         section_id=section_id,
                         lesson_id=topic_id)

@app.route('/start-avatar-lesson', methods=['POST'])
def start_avatar_lesson():
    """Start avatar lesson with selected avatar - with emotional check"""
    class_num = request.form.get('class_num')
    section_id = request.form.get('section_id') 
    lesson_id = request.form.get('lesson_id')
    avatar_id = request.form.get('avatar_id')
    
    # ALWAYS show emotional state check after "Погнали" button
    # Save all lesson data to session to return here after test
    session['return_to_lesson_data'] = {
        'class_num': class_num,
        'section_id': section_id,
        'lesson_id': lesson_id,
        'avatar_id': avatar_id
    }
    # Redirect to adaptive emotional state test
    return redirect(url_for('take_adaptive_test', test_id='emotional_state'))

@app.route('/launch-avatar-lesson', methods=['POST'])
def launch_avatar_lesson():
    """Actually launch the lesson AFTER emotional test (no test redirect)"""
    class_num = request.form.get('class_num')
    section_id = request.form.get('section_id') 
    lesson_id = request.form.get('lesson_id')
    avatar_id = request.form.get('avatar_id')
    
    # Find the lesson
    topic = None
    class_data = TOPICS.get(class_num, {})
    sections = class_data.get('sections', [])
    
    for section in sections:
        for lesson in section.get('lessons', []):
            if lesson['id'] == lesson_id:
                topic = lesson
                break
        if topic:
            break
    
    if not topic:
        flash('Урок не найден', 'error')
        return redirect(url_for('select_class'))
    
    # Use AI to select appropriate avatar for lesson topic
    avatar = avatar_service.select_avatar_for_lesson(topic['name'], class_num, section_id, lesson_id)
    
    # Generate static lesson content
    historical_figure = topic.get('historical_figure', 'историческим персонажем')
    
    # Generate speech content based on lesson topic and selected avatar
    speech_data = avatar_service.generate_lesson_speech(
        topic['name'], 
        topic.get('description', ''),
        avatar['name'], 
        avatar_id
    )
    
    # Generate video with talking avatar
    video_data = avatar_service.generate_avatar_video(
        avatar_id=avatar_id,
        lesson_title=topic['name'],
        speech_text=speech_data['speech_text']
    )
    
    # Generate subtitles
    subtitles_data = avatar_service.generate_interactive_subtitles(speech_data['speech_text'])
    
    # Generate single visualization
    visualization = avatar_service.generate_lesson_visualization(
        topic['name'],
        'lesson content',
        topic.get('period', 'Древний мир')
    )
    visualizations = [visualization]
    
    return render_template('avatar_lesson.html',
                         lesson_title=topic['name'],
                         avatar=avatar,
                         speech_data=speech_data,
                         video_data=video_data,
                         subtitles_data=subtitles_data,
                         visualizations=visualizations,
                         class_num=class_num,
                         section_id=section_id,
                         lesson_id=lesson_id)

@app.route('/api/complete-lesson', methods=['POST'])
def complete_lesson_api():
    """API endpoint to mark lesson as completed"""
    data = request.get_json()
    class_num = data.get('class_num')
    section_id = data.get('section_id')
    lesson_id = data.get('lesson_id')
    
    # Get current user (simplified for MVP)
    current_user = User.get_or_create_default()
    
    # Mark lesson as completed in user progress
    progress = UserProgress.get_by_user_id(current_user.id)
    
    # Handle case where progress might be None or empty
    if not progress:
        progress = UserProgress(current_user.id)
        progress.save()
    
    completed_lessons = progress.completed_topics if hasattr(progress, 'completed_topics') else []
    
    lesson_key = f"{class_num}_{section_id}_{lesson_id}"
    if lesson_key not in completed_lessons:
        completed_lessons.append(lesson_key)
        
        # Update progress  
        progress.completed_topics = completed_lessons
        progress.save()
    
    return jsonify({'status': 'success', 'message': 'Урок завершен!'})

# ==================== ADAPTIVE TESTING SYSTEM ====================

@app.route('/adaptive-tests')
def adaptive_tests():
    """Dashboard for adaptive psychological tests"""
    user = User.get_or_create_default()
    adaptive_profile = AdaptiveStudentProfile.get_by_user_id(user.id)
    
    # Get completion status for each test
    test_status = {
        'teaching_style': adaptive_profile.teaching_style is not None,
        'vark_learning_style': adaptive_profile.vark_scores is not None,
        'attention_focus': adaptive_profile.attention_type is not None,
        'cognitive_abilities': adaptive_profile.cognitive_profile is not None,
        'smeshariki': adaptive_profile.smeshariki_character is not None,
        'temperament': adaptive_profile.temperament_type is not None,
        'personality_traits': adaptive_profile.personality_type is not None,
        'motivation_type': adaptive_profile.motivation_type is not None,
        'locus_of_control': adaptive_profile.locus_of_control is not None,
        'emotional_state': adaptive_profile.current_emotional_state is not None
    }
    
    completion_percentage = adaptive_profile.get_completion_percentage()
    visual_summary = adaptive_profile.get_visual_profile_summary()
    
    return render_template('adaptive_tests.html',
                         tests=ADAPTIVE_TESTS,
                         test_status=test_status,
                         completion_percentage=completion_percentage,
                         profile=adaptive_profile,
                         visual_summary=visual_summary)

@app.route('/adaptive-test/<test_id>')
def take_adaptive_test(test_id):
    """Take a specific adaptive test"""
    if test_id not in ADAPTIVE_TESTS:
        flash('Тест не найден', 'error')
        return redirect(url_for('adaptive_tests'))
    
    test = ADAPTIVE_TESTS[test_id]
    
    # Check if user can skip emotional check (only for emotional_state test)
    can_skip = False
    if test_id == 'emotional_state':
        user = User.get_or_create_default()
        adaptive_profile = AdaptiveStudentProfile.get_by_user_id(user.id)
        can_skip = adaptive_profile.can_skip_emotional_check()
    
    return render_template('adaptive_test.html',
                         test=test,
                         test_id=test_id,
                         can_skip=can_skip)

@app.route('/adaptive-test/<test_id>/skip', methods=['GET'])
def skip_emotional_test(test_id):
    """Skip emotional test if recent enough (less than 2 hours)"""
    if test_id != 'emotional_state':
        flash('Этот тест нельзя пропустить', 'error')
        return redirect(url_for('adaptive_tests'))
    
    user = User.get_or_create_default()
    adaptive_profile = AdaptiveStudentProfile.get_by_user_id(user.id)
    
    # Check if skip is allowed
    if not adaptive_profile.can_skip_emotional_check():
        flash('Прошло более 2 часов с последней проверки. Пожалуйста, пройди тест заново.', 'error')
        return redirect(url_for('take_adaptive_test', test_id=test_id))
    
    # Get return destination from session
    return_to_avatar = session.pop('return_to_avatar_selection', None)
    return_to_lesson = session.pop('return_to_lesson', None)
    return_to_lesson_data = session.get('return_to_lesson_data', None)  # Don't pop yet, needed for POST
    
    if return_to_lesson_data:
        # Return to start_avatar_lesson with saved data
        return render_template('redirect_to_lesson.html', lesson_data=return_to_lesson_data)
    elif return_to_avatar:
        return redirect(url_for('avatar_selection', 
                               class_num=return_to_avatar['class_num'], 
                               topic_id=return_to_avatar['topic_id']))
    elif return_to_lesson:
        return redirect(url_for('lesson', 
                               class_num=return_to_lesson['class_num'], 
                               topic_id=return_to_lesson['topic_id']))
    else:
        return redirect(url_for('adaptive_tests'))

@app.route('/adaptive-test/<test_id>/submit', methods=['POST'])
def submit_adaptive_test(test_id):
    """Submit adaptive test results and calculate scores"""
    if test_id not in ADAPTIVE_TESTS:
        flash('Тест не найден', 'error')
        return redirect(url_for('adaptive_tests'))
    
    user = User.get_or_create_default()
    adaptive_profile = AdaptiveStudentProfile.get_by_user_id(user.id)
    
    # Collect answers
    answers = []
    test = ADAPTIVE_TESTS[test_id]
    for i, question in enumerate(test['questions']):
        answer_index = request.form.get(f'question_{i}')
        if answer_index is not None:
            try:
                answer = question['answers'][int(answer_index)]
                answers.append(answer.get('scores', {}))
            except (ValueError, IndexError):
                pass
    
    if len(answers) != len(test['questions']):
        flash('Пожалуйста, ответь на все вопросы', 'error')
        return redirect(url_for('take_adaptive_test', test_id=test_id))
    
    # Calculate results based on test type
    result_data = None
    
    if test_id == 'vark_learning_style':
        vark_scores = calculate_vark_scores(answers)
        adaptive_profile.update_vark(vark_scores)
        result_data = {
            'type': 'vark',
            'scores': vark_scores,
            'dominant': max(vark_scores, key=vark_scores.get),
            'title': 'Твой стиль обучения'
        }
    
    elif test_id == 'attention_focus':
        attention_result = calculate_attention_type(answers)
        adaptive_profile.update_attention(
            attention_result['type'],
            attention_result['scores']
        )
        result_data = {
            'type': 'attention',
            'attention_type': attention_result['type'],
            'percentage': attention_result['percentage'],
            'title': 'Твой тип внимания'
        }
    
    elif test_id == 'personality_traits':
        personality_result = calculate_personality_dimensions(answers)
        adaptive_profile.update_personality(
            personality_result['type'],
            personality_result['dimensions'],
            personality_result['scores']
        )
        result_data = {
            'type': 'personality',
            'personality_type': personality_result['type'],
            'dimensions': personality_result['dimensions'],
            'title': 'Твой психологический тип'
        }
    
    elif test_id == 'motivation_type':
        motivation_result = calculate_motivation_profile(answers)
        adaptive_profile.update_motivation(
            motivation_result['type'],
            motivation_result['needs']
        )
        result_data = {
            'type': 'motivation',
            'motivation_type': motivation_result['type'],
            'needs': motivation_result['needs'],
            'title': 'Твоя мотивация'
        }
    
    elif test_id == 'locus_of_control':
        locus_result = calculate_locus_of_control(answers)
        adaptive_profile.update_locus_of_control(
            locus_result['type'],
            {'internal': locus_result['internal_percentage'], 
             'external': locus_result['external_percentage']}
        )
        result_data = {
            'type': 'locus',
            'locus_type': locus_result['type'],
            'internal_percentage': locus_result['internal_percentage'],
            'title': 'Твой локус контроля'
        }
    
    elif test_id == 'emotional_state':
        emotional_result = calculate_emotional_state(answers)
        adaptive_profile.update_emotional_state(
            emotional_result['state'],
            emotional_result['energy_level'],
            emotional_result['cognitive_load'],
            emotional_result['positive_affect'],
            emotional_result['negative_affect']
        )
        result_data = {
            'type': 'emotional',
            'state': emotional_result['state'],
            'energy_level': emotional_result['energy_level'],
            'cognitive_load': emotional_result['cognitive_load'],
            'title': 'Твоё состояние'
        }
    
    elif test_id == 'teaching_style':
        teaching_result = calculate_teaching_style(answers)
        adaptive_profile.update_teaching_style(
            teaching_result['dominant_style'],
            teaching_result['scores']
        )
        result_data = {
            'type': 'teaching_style',
            'dominant_style': teaching_result['dominant_style'],
            'label': teaching_result['label'],
            'scores': teaching_result['scores'],
            'title': 'Твой идеальный учитель'
        }
    
    elif test_id == 'cognitive_abilities':
        cognitive_result = calculate_cognitive_abilities(answers)
        adaptive_profile.update_cognitive_abilities(
            cognitive_result['profile'],
            cognitive_result['memory'],
            cognitive_result['logic'],
            cognitive_result['speed']
        )
        result_data = {
            'type': 'cognitive',
            'profile': cognitive_result['profile'],
            'memory': cognitive_result['memory'],
            'logic': cognitive_result['logic'],
            'speed': cognitive_result['speed'],
            'title': 'Твои когнитивные способности'
        }
    
    elif test_id == 'smeshariki':
        smeshariki_result = calculate_smeshariki(answers)
        adaptive_profile.update_smeshariki(
            smeshariki_result['character'],
            smeshariki_result['name'],
            smeshariki_result['icon'],
            smeshariki_result['description'],
            smeshariki_result['traits']
        )
        result_data = {
            'type': 'smeshariki',
            'character': smeshariki_result['character'],
            'name': smeshariki_result['name'],
            'icon': smeshariki_result['icon'],
            'description': smeshariki_result['description'],
            'traits': smeshariki_result['traits'],
            'title': 'Твой персонаж из Смешариков'
        }
    
    elif test_id == 'temperament':
        temperament_result = calculate_temperament(answers)
        adaptive_profile.update_temperament(
            temperament_result['type'],
            temperament_result['icon'],
            temperament_result['description'],
            temperament_result['extraversion_percentage'],
            temperament_result['stability_percentage']
        )
        result_data = {
            'type': 'temperament',
            'temperament_type': temperament_result['type'],
            'icon': temperament_result['icon'],
            'description': temperament_result['description'],
            'extraversion': temperament_result['extraversion_percentage'],
            'stability': temperament_result['stability_percentage'],
            'title': 'Твой темперамент'
        }
    
    if result_data:
        # Check if this is emotional check before lesson or avatar selection
        return_to_lesson = session.pop('return_to_lesson', None)
        return_to_avatar = session.pop('return_to_avatar_selection', None)
        return_to_lesson_data = session.pop('return_to_lesson_data', None)
        
        # Construct return destination
        return_destination = None
        if return_to_lesson_data:
            return_destination = {
                'type': 'start_avatar_lesson',
                'lesson_data': return_to_lesson_data
            }
        elif return_to_avatar:
            return_destination = {
                'type': 'avatar_selection',
                'class_num': return_to_avatar['class_num'],
                'topic_id': return_to_avatar['topic_id']
            }
        elif return_to_lesson:
            return_destination = {
                'type': 'lesson',
                'class_num': return_to_lesson['class_num'],
                'topic_id': return_to_lesson['topic_id']
            }
        
        return render_template('adaptive_test_result.html',
                             test_id=test_id,
                             test_title=test['title'],
                             result=result_data,
                             return_to_lesson=return_to_lesson,
                             return_destination=return_destination)
    else:
        flash('Ошибка при обработке результата', 'error')
        return redirect(url_for('take_adaptive_test', test_id=test_id))

@app.route('/adaptive-profile')
def adaptive_profile():
    """View adaptive profile and personalized learning recommendations"""
    user = User.get_or_create_default()
    adaptive_profile = AdaptiveStudentProfile.get_by_user_id(user.id)
    
    # Get visual summary
    visual_summary = adaptive_profile.get_visual_profile_summary()
    
    # Get adaptation recommendations if profile is complete enough
    recommendations = None
    if adaptive_profile.get_completion_percentage() >= 60:
        profile_data = adaptive_profile.get_profile_for_adaptation()
        recommendations = generate_adaptation_summary(profile_data)
    
    return render_template('adaptive_profile.html',
                         profile=adaptive_profile,
                         visual_summary=visual_summary,
                         recommendations=recommendations,
                         completion_percentage=adaptive_profile.get_completion_percentage())


@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500
