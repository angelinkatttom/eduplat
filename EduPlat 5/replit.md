# Overview

EduPlatform is an interactive educational web application built with Flask, designed to deliver engaging learning experiences through video lessons, interactive presentations, and knowledge assessment quizzes. The platform focuses on history education for grades 7-9, featuring topics like Ancient Egypt and Ancient Greece, with support for future expansion to other subjects like Mathematics, Physics, Chemistry, Biology, and Literature.

The application provides a complete learning workflow: students select their grade level and topic, watch video lessons with digital avatars, interact with slide-based presentations, take quizzes to test their knowledge, and track their progress through a level-based system with scoring mechanisms.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Template Engine**: Jinja2 templates with Flask for server-side rendering
- **UI Framework**: Bootstrap 5 with dark theme for responsive design
- **Styling**: Custom CSS with animations and transitions for enhanced user experience
- **JavaScript**: Vanilla JavaScript for interactive components like slide navigation, quiz functionality, and Bootstrap component initialization
- **Icons**: Font Awesome for consistent iconography throughout the application

## Backend Architecture
- **Web Framework**: Flask application with modular route organization
- **Data Layer**: In-memory data structures for topics and quiz questions stored in `data.py`
- **Models**: Simple Python classes (User, QuizResult, UserProgress) with basic CRUD operations
- **Session Management**: Flask sessions for maintaining user state during lessons and quizzes
- **Routing**: Organized route handlers in `routes.py` for clean separation of concerns

## Data Storage Solutions
- **Primary Database**: Replit Database (key-value store) for persistent data storage
- **Data Structure**: Three main collections - users, quiz_results, and user_progress
- **User Management**: Simple user model with UUID-based identification and default user creation for MVP
- **Progress Tracking**: Level-based system (Bronze, Silver, Gold) with score accumulation

## Authentication and Authorization
- **Authentication**: Simplified authentication system using default user creation for MVP
- **Session Management**: Flask sessions with configurable secret key from environment variables
- **User Context**: Single default user approach for demonstration purposes

## Core Features
- **Multi-Subject Support**: Extensible architecture for different subjects (currently focused on History)
- **Grade-Level Organization**: Content organized by class levels (5th, 6th, 7th grade)
- **Interactive Learning**: Video lessons with D-ID talking avatars and slide-based presentations
- **Assessment System**: Multiple-choice quizzes with immediate feedback and scoring
- **Progress Tracking**: User progress monitoring with level advancement based on quiz performance
- **Responsive Design**: Mobile-first interface optimized for phone viewing with touch controls
- **Adaptive Learning System**: Personalized content delivery based on 9 scientific psychological tests + emotional state check
- **AI Talking Avatars**: D-ID powered historical figures that speak lessons with real speech (no subtitles)
- **AI Avatar Generation**: DALL-E 3 generated portraits in consistent dark teal educational style
- **Generation Alpha Gamification**: Interactive mini-games with TikTok-inspired UI and neon effects

## Adaptive Learning System (NEW - October 2025)

### Scientific Psychological Tests
The platform includes 9 scientifically-validated psychological tests that create a personalized learning profile:

1. **Teaching Style Preference Test**
   - Measures: Ideal teacher characteristics (energetic, calm, supportive, strict, humorous)
   - Output: Score distribution across teaching styles
   - Adapts: Avatar personality and presentation style

2. **VARK Learning Style Test** (Fleming Model)
   - Measures: Visual, Auditory, Reading/Writing, Kinesthetic preferences
   - Output: Percentage distribution of learning styles
   - Adapts: Content format (70% visual vs 70% text vs interactive games)

3. **Attention Focus Test** (Sohlberg & Mateer Model)
   - Measures: Alternating, Selective, Sustained, Divided attention types
   - Output: Dominant attention type with percentage
   - Adapts: Lesson pacing (5-7 min segments vs 20-30 min deep dives)

4. **Cognitive Abilities Test** (Memory, Logic, Processing Speed)
   - Measures: Working memory, logical reasoning, information processing speed
   - Output: Cognitive profile with percentages for each ability
   - Adapts: Task complexity and cognitive load

5. **Smeshariki Character Test** (Gamified Personality)
   - Measures: Personality through popular cartoon character matching
   - Characters: Krosh (energetic), Nyusha (emotional), Losyash (analytical), Sovunya (responsible), Yezhik (sensitive), Barash (dreamy)
   - Output: Character match with traits description
   - Adapts: Learning approach and motivational messaging

6. **Eysenck Temperament Test** (Four Temperaments)
   - Measures: Extraversion-Introversion and Stability-Neuroticism axes
   - Types: Sanguine, Choleric, Phlegmatic, Melancholic
   - Output: Temperament type with axis percentages
   - Adapts: Activity intensity and social learning features

7. **Personality Traits Test** (Jung/Eysenck)
   - Measures: E-I, N-S, T-F, J-P psychological dimensions
   - Output: 4-letter personality type (e.g., ENTJ)
   - Adapts: Visual style, emotional tone, navigation structure

8. **Motivation Type Test** (Self-Determination Theory - Ryan & Deci)
   - Measures: Intrinsic/Extrinsic motivation + autonomy/competence/relatedness needs
   - Output: Motivation profile with need scores
   - Adapts: Gamification (points/badges vs mastery focus)

9. **Locus of Control Test** (Rotter Scale)
   - Measures: Internal vs External locus of control
   - Output: Control type with percentage balance
   - Adapts: Feedback style ("your efforts succeeded" vs "let's find a strategy")

**Recurring Test:**
- **Emotional State Check** (PANAS + Cognitive Load Theory)
  - Measures: Energy level, cognitive load, positive/negative affect
  - Output: Current state (optimal/good/moderate/low_energy)
  - Updates: Before each lesson (if >4 hours passed)
  - Adapts: Lesson complexity and volume

### Adaptation Engine
- **AdaptiveLearningEngine**: Core algorithm that personalizes lessons based on 9 psychological tests
- **Content Format Adaptation**: Adjusts visual/audio/text/interactive mix based on VARK scores
- **Pacing Adaptation**: Controls segment duration and break frequency based on attention type
- **Complexity Adaptation**: Adjusts difficulty based on current emotional state and cognitive load
- **Feedback Adaptation**: Personalizes praise and error handling based on locus of control and motivation
- **Visual Style Adaptation**: Changes colors, layout, animations based on temperament (priority) or personality type
- **Gamification Adaptation**: Shows/hides points, badges, leaderboards based on motivation type
- **Temperament-Based Adjustments**: Activity intensity, social preferences, pace, collaboration style (NEW)
- **Character Personalization**: Learning approach, motivational messaging, avatar personality based on Smeshariki character (NEW)

### Data Models
- **AdaptiveStudentProfile**: Stores all test results and learning preferences
- **Database Key**: `adaptive_profiles` in Replit DB
- **Profile Completion**: Tracks progress through tests (5 core + 1 recurring)

### Routes
- `/adaptive-tests` - Dashboard showing all tests and completion status
- `/adaptive-test/<test_id>` - Individual test interface
- `/adaptive-test/<test_id>/submit` - Result processing and profile update
- `/adaptive-profile` - Student profile view with personalized recommendations

# External Dependencies

## Third-Party Services
- **Video Content**: YouTube embedded videos for lesson delivery
- **D-ID API**: AI-powered talking avatar video generation from static images
- **OpenAI API**: DALL-E 3 for avatar image generation, GPT for avatar selection and adaptive content
- **CDN Resources**: Bootstrap CSS/JS, Font Awesome icons served from CDNs
- **Replit Database**: Replit's built-in key-value database service for data persistence

## Python Packages
- **Flask**: Web framework for application structure and routing
- **Replit**: Integration with Replit's database service for data storage
- **Standard Library**: UUID for unique identifiers, datetime for timestamps, logging for application monitoring

## Frontend Libraries
- **Bootstrap 5**: UI framework with dark theme support
- **Font Awesome 6**: Icon library for consistent visual elements
- **Bootstrap JavaScript**: Interactive components like tooltips, modals, and form validation

## Development Environment
- **Replit Platform**: Cloud-based development and hosting environment
- **Environment Variables**: Configuration management for session secrets and other settings
- **Debug Mode**: Flask debug mode enabled for development with automatic reloading