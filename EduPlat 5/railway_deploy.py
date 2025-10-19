#!/usr/bin/env python3
"""
Развертывание EduPlat на Railway
"""

import os
import subprocess
import sys

def create_railway_config():
    """Создает конфигурацию для Railway"""
    print("🔧 Создание конфигурации для Railway...")
    
    # Создаем railway.json
    railway_config = {
        "build": {
            "builder": "NIXPACKS"
        },
        "deploy": {
            "startCommand": "gunicorn app:app",
            "healthcheckPath": "/",
            "healthcheckTimeout": 100,
            "restartPolicyType": "ON_FAILURE",
            "restartPolicyMaxRetries": 10
        }
    }
    
    import json
    with open("railway.json", "w") as f:
        json.dump(railway_config, f, indent=2)
    
    print("✅ railway.json создан")
    
    # Создаем .railwayignore
    ignore_content = """__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/
.venv/
.env
.git/
.gitignore
README.md
*.md
.local/
attached_assets/
__pycache__/
*.log
.DS_Store
"""
    
    with open(".railwayignore", "w") as f:
        f.write(ignore_content)
    
    print("✅ .railwayignore создан")

def show_railway_instructions():
    """Показывает инструкции для Railway"""
    print("\n🚂 РАЗВЕРТЫВАНИЕ НА RAILWAY")
    print("="*50)
    print("1. Зайдите на https://railway.app/")
    print("2. Нажмите 'Login' и войдите через GitHub")
    print("3. Нажмите 'New Project'")
    print("4. Выберите 'Deploy from GitHub repo'")
    print("5. Найдите и выберите ваш репозиторий EduPlat")
    print("6. Railway автоматически определит Python приложение")
    print("7. В настройках проекта добавьте переменные окружения:")
    print("   - FLASK_ENV=production")
    print("   - SESSION_SECRET=eduplat_secret_key_2024")
    print("8. Railway автоматически развернет приложение")
    print("9. Получите URL вашего приложения")
    
    print("\n📋 Файлы для Railway:")
    print("✅ requirements.txt - зависимости Python")
    print("✅ Procfile - команда запуска")
    print("✅ runtime.txt - версия Python")
    print("✅ railway.json - конфигурация Railway")
    print("✅ .railwayignore - игнорируемые файлы")

def create_github_repo_instructions():
    """Показывает инструкции для создания GitHub репозитория"""
    print("\n📁 СОЗДАНИЕ GITHUB РЕПОЗИТОРИЯ")
    print("="*40)
    print("1. Зайдите на https://github.com/")
    print("2. Нажмите 'New repository'")
    print("3. Введите имя: eduplat-history")
    print("4. Выберите 'Public'")
    print("5. НЕ добавляйте README, .gitignore или лицензию")
    print("6. Нажмите 'Create repository'")
    print("7. Скопируйте URL репозитория")
    print("8. Выполните команды:")
    print("   git remote add origin https://github.com/YOUR_USERNAME/eduplat-history.git")
    print("   git push -u origin main")

def main():
    """Главная функция"""
    print("🚂 Развертывание EduPlat на Railway")
    print("Версия 1.0")
    print()
    
    # Создаем конфигурацию
    create_railway_config()
    
    # Показываем инструкции
    show_railway_instructions()
    
    print("\n" + "="*60)
    print("🎯 ПОШАГОВЫЙ ПЛАН РАЗВЕРТЫВАНИЯ:")
    print("="*60)
    print("1. 📁 Создайте GitHub репозиторий")
    create_github_repo_instructions()
    print("\n2. 🚂 Разверните на Railway")
    show_railway_instructions()
    
    print("\n🎉 После развертывания ваше приложение будет доступно по URL!")
    print("💡 Railway предоставляет бесплатный хостинг для небольших приложений")

if __name__ == "__main__":
    main()
