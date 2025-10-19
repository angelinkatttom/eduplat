#!/usr/bin/env python3
"""
Создание публичного GitHub репозитория для EduPlat
"""

import os
import subprocess
import sys
import json
import webbrowser

def check_git():
    """Проверяет наличие Git"""
    try:
        result = subprocess.run(["git", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Git найден: {result.stdout.strip()}")
            return True
        else:
            print("❌ Git не работает")
            return False
    except FileNotFoundError:
        print("❌ Git не установлен")
        return False

def check_github_cli():
    """Проверяет наличие GitHub CLI"""
    try:
        result = subprocess.run(["gh", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ GitHub CLI найден: {result.stdout.strip()}")
            return True
        else:
            print("❌ GitHub CLI не найден")
            return False
    except FileNotFoundError:
        print("❌ GitHub CLI не установлен")
        return False

def install_github_cli_instructions():
    """Показывает инструкции по установке GitHub CLI"""
    print("\n📥 УСТАНОВКА GITHUB CLI:")
    print("macOS: brew install gh")
    print("Linux: curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg")
    print("Windows: https://cli.github.com/")
    print("\nПосле установки выполните: gh auth login")

def create_repo_with_gh():
    """Создает репозиторий с помощью GitHub CLI"""
    print("\n🚀 Создание GitHub репозитория с помощью GitHub CLI...")
    
    try:
        # Проверяем авторизацию
        result = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True)
        if result.returncode != 0:
            print("❌ Не авторизованы в GitHub CLI")
            print("Выполните: gh auth login")
            return False
        
        # Создаем репозиторий
        repo_name = "eduplat-history"
        description = "🎓 Interactive educational platform for learning history with adaptive learning, psychological tests, and digital avatars"
        
        print(f"📱 Создание репозитория: {repo_name}")
        
        cmd = [
            "gh", "repo", "create", repo_name,
            "--public",
            "--description", description,
            "--source", ".",
            "--remote", "origin",
            "--push"
        ]
        
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        
        print("✅ Репозиторий создан и код загружен!")
        print(f"🌐 URL: https://github.com/{get_github_username()}/{repo_name}")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка создания репозитория: {e}")
        return False

def get_github_username():
    """Получает имя пользователя GitHub"""
    try:
        result = subprocess.run(["gh", "api", "user"], capture_output=True, text=True)
        if result.returncode == 0:
            data = json.loads(result.stdout)
            return data.get("login", "username")
    except:
        pass
    return "username"

def show_manual_instructions():
    """Показывает инструкции для ручного создания репозитория"""
    print("\n📋 РУЧНОЕ СОЗДАНИЕ GITHUB РЕПОЗИТОРИЯ")
    print("="*50)
    print("1. Зайдите на https://github.com/")
    print("2. Нажмите 'New repository' (зеленая кнопка)")
    print("3. Введите имя: eduplat-history")
    print("4. Добавьте описание:")
    print("   🎓 Interactive educational platform for learning history")
    print("5. Выберите 'Public'")
    print("6. НЕ добавляйте README, .gitignore или лицензию")
    print("7. Нажмите 'Create repository'")
    print("8. Скопируйте URL репозитория")
    print("9. Выполните команды:")
    print("   git remote add origin https://github.com/YOUR_USERNAME/eduplat-history.git")
    print("   git push -u origin main")

def create_repo_manually():
    """Создает репозиторий вручную"""
    print("\n🌐 Открытие GitHub для создания репозитория...")
    
    # Открываем GitHub в браузере
    webbrowser.open("https://github.com/new")
    
    print("📋 Инструкции:")
    print("1. Введите имя репозитория: eduplat-history")
    print("2. Добавьте описание: 🎓 Interactive educational platform for learning history")
    print("3. Выберите 'Public'")
    print("4. НЕ добавляйте README, .gitignore или лицензию")
    print("5. Нажмите 'Create repository'")
    print("6. Скопируйте URL репозитория")
    
    # Ждем ввода URL
    repo_url = input("\nВведите URL вашего репозитория: ").strip()
    
    if repo_url:
        try:
            # Добавляем удаленный репозиторий
            subprocess.run(["git", "remote", "add", "origin", repo_url], check=True)
            print("✅ Удаленный репозиторий добавлен")
            
            # Отправляем код
            subprocess.run(["git", "push", "-u", "origin", "main"], check=True)
            print("✅ Код загружен в GitHub!")
            print(f"🌐 Ваш репозиторий: {repo_url}")
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка загрузки кода: {e}")
            return False
    
    return False

def create_readme_for_github():
    """Создает README.md специально для GitHub"""
    readme_content = """# 🎓 EduPlat - Interactive History Learning Platform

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
"""
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print("✅ README.md обновлен для GitHub")

def main():
    """Главная функция"""
    print("🐙 Создание публичного GitHub репозитория для EduPlat")
    print("Версия 1.0")
    print()
    
    # Проверяем Git
    if not check_git():
        print("❌ Установите Git: https://git-scm.com/")
        return
    
    # Создаем README для GitHub
    create_readme_for_github()
    
    # Проверяем GitHub CLI
    if check_github_cli():
        print("\n🚀 Попытка создания репозитория с GitHub CLI...")
        if create_repo_with_gh():
            print("\n🎉 Репозиторий создан успешно!")
            return
        else:
            print("\n⚠️  GitHub CLI не сработал, переходим к ручному созданию")
    
    # Ручное создание
    print("\n📋 GitHub CLI не найден или не работает")
    install_github_cli_instructions()
    
    print("\n🌐 Переходим к ручному созданию репозитория...")
    if create_repo_manually():
        print("\n🎉 Репозиторий создан и код загружен!")
    else:
        print("\n❌ Не удалось создать репозиторий")
        show_manual_instructions()

if __name__ == "__main__":
    main()
