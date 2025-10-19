# 🎓 EduPlat - Interactive History Learning Platform

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/your-template)
[![Deploy on Heroku](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy)

An interactive educational platform for learning history with adaptive learning, psychological tests, and digital avatars.

## ✨ Features

- 📚 **Interactive Lessons** - 21 history lessons with beautiful covers
- 🧠 **Adaptive Learning** - Personalized learning experience
- 🎭 **Digital Avatars** - Historical personalities as teachers
- 🧪 **Psychological Tests** - VARK, temperament, motivation tests
- 🎮 **Mini-games** - Interactive educational games
- 👥 **Social Features** - Friends, leaderboard, achievements
- 🎨 **Beautiful Covers** - AI-generated lesson covers

## 🚀 Quick Start

### Local Development
```bash
# Install dependencies
pip3 install -r requirements.txt

# Run application
python3 app.py
```

### Deploy to Cloud
```bash
# Railway (Recommended)
python3 railway_deploy.py

# Heroku
python3 auto_deploy.py
```

## 📁 Project Structure

```
EduPlat/
├── app.py                 # Flask application
├── models.py              # Data models
├── routes.py              # Application routes
├── data.py                # Lesson content
├── avatar_service.py      # Avatar management
├── static/images/         # Lesson covers
├── templates/             # HTML templates
└── requirements.txt       # Dependencies
```

## 🎯 Key Features

### 1. Adaptive Learning
- Psychological tests to determine learning style
- Personalized recommendations
- Emotional state monitoring
- Progress tracking

### 2. Digital Avatars
- Historical personalities (Herodotus, Pharaoh, Ramses II)
- Thematic avatars for each lesson
- Voice synthesis capabilities
- Personalized mentor selection

### 3. Interactive Lessons
- 21 lessons on Ancient World history
- Beautiful SVG covers for each lesson
- Mini-lessons with detailed content
- Tests and assignments

### 4. Social Features
- Friend system
- Leaderboard and rankings
- Achievement badges
- Activity feed

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript, Bootstrap
- **Database**: JSON (local)
- **Avatars**: DID, HeyGen, Leonardo AI
- **Images**: SVG, PNG, AI-generated

## 🌐 Deployment

### Supported Platforms
- ✅ **Railway** (Recommended)
- ✅ **Heroku**
- ✅ **Render**
- ✅ **Vercel**
- ✅ **Netlify**

### Environment Variables
- `FLASK_ENV=production`
- `SESSION_SECRET=your_secret_key`
- `OPENAI_API_KEY=your_key` (optional)
- `STABILITY_API_KEY=your_key` (optional)

## 📊 Project Stats

- **21 lessons** on Ancient World history
- **50+ avatars** of historical personalities
- **100+ images** for lessons
- **5 psychological tests**
- **10+ mini-games**
- **Full adaptability** for users

## 🎨 Customization

### Lesson Covers
```bash
# Create SVG covers
python3 create_svg_covers.py

# Generate with AI
python3 auto_generate_images.py
```

### Avatar Management
```bash
# Manage avatars
python3 manage_covers.py
```

## 📈 Monitoring

### Application Logs
```bash
# Heroku
heroku logs --tail

# Railway
railway logs
```

### Restart Application
```bash
# Heroku
heroku restart

# Railway
railway restart
```

## 🔧 Configuration

### Environment Variables
- `FLASK_ENV=production`
- `SESSION_SECRET=your_secret_key`
- `OPENAI_API_KEY=your_key` (optional)
- `STABILITY_API_KEY=your_key` (optional)

### Settings
- All settings in `app.py`
- Lesson data in `data.py`
- Avatars in `avatar_service.py`

## 🆘 Support

### Common Issues
1. **Port in use**: Change port in `app.py`
2. **Dependencies**: Install `pip3 install -r requirements.txt`
3. **Database**: Check `local_db.json`

### Useful Commands
```bash
# Check status
python3 -c "import flask; print('Flask OK')"

# Test application
curl http://localhost:5001

# Clear cache
rm -rf __pycache__
```

## 🎉 Ready to Use!

Your EduPlat application is fully ready for deployment and use. All features are tested and working correctly.

### Next Steps:
1. 🚀 Deploy to your chosen platform
2. 🌐 Get your public URL
3. 👥 Share with users
4. 📈 Monitor usage

---

**Created with ❤️ for education**

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Contact

For questions or support, please open an issue on GitHub.

---

**🎓 Making history learning interactive and engaging!**
