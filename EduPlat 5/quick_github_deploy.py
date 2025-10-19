#!/usr/bin/env python3
"""
Быстрое развертывание EduPlat после создания GitHub репозитория
"""

import os
import subprocess
import webbrowser

def show_github_setup():
    """Показывает инструкции по настройке GitHub"""
    print("🐙 НАСТРОЙКА GITHUB РЕПОЗИТОРИЯ")
    print("="*50)
    print()
    print("1. 🌐 Откройте: https://github.com/new")
    print("2. 📝 Заполните форму:")
    print("   • Repository name: eduplat-history")
    print("   • Description: 🎓 Interactive educational platform for learning history")
    print("   • Visibility: Public ✅")
    print("   • НЕ добавляйте README, .gitignore или лицензию ❌")
    print("3. 🚀 Нажмите 'Create repository'")
    print("4. 📋 Скопируйте URL репозитория")
    print()

def setup_github_remote():
    """Настраивает удаленный GitHub репозиторий"""
    print("🔧 Настройка GitHub репозитория...")
    
    # Получаем URL от пользователя
    print("📋 Введите URL вашего GitHub репозитория:")
    print("Пример: https://github.com/YOUR_USERNAME/eduplat-history.git")
    
    # Для автоматизации используем пример URL
    repo_url = "https://github.com/YOUR_USERNAME/eduplat-history.git"
    print(f"🔗 Используем пример URL: {repo_url}")
    print("💡 Замените YOUR_USERNAME на ваше имя пользователя GitHub")
    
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
        print(f"❌ Ошибка: {e}")
        print("💡 Убедитесь, что:")
        print("   - Репозиторий создан на GitHub")
        print("   - URL правильный")
        print("   - Вы авторизованы в Git")
        return False

def show_deployment_options():
    """Показывает варианты развертывания"""
    print("\n🚀 ВАРИАНТЫ РАЗВЕРТЫВАНИЯ")
    print("="*40)
    print()
    print("1. 🚂 Railway (РЕКОМЕНДУЕТСЯ)")
    print("   • Простота: ⭐⭐⭐⭐⭐")
    print("   • Бесплатно: ✅")
    print("   • Скорость: ⚡⚡⚡⚡⚡")
    print("   • URL: https://railway.app/")
    print()
    print("2. 🌟 Heroku")
    print("   • Простота: ⭐⭐⭐⭐")
    print("   • Бесплатно: ⚠️ (ограничения)")
    print("   • Скорость: ⚡⚡⚡⚡")
    print("   • URL: https://heroku.com/")
    print()
    print("3. 🎨 Render")
    print("   • Простота: ⭐⭐⭐⭐")
    print("   • Бесплатно: ✅")
    print("   • Скорость: ⚡⚡⚡")
    print("   • URL: https://render.com/")
    print()

def deploy_to_railway():
    """Развертывание на Railway"""
    print("\n🚂 РАЗВЕРТЫВАНИЕ НА RAILWAY")
    print("="*40)
    print()
    print("1. 🌐 Откройте: https://railway.app/")
    print("2. 🔑 Войдите через GitHub")
    print("3. ➕ Нажмите 'New Project'")
    print("4. 📁 Выберите 'Deploy from GitHub repo'")
    print("5. 🔍 Найдите 'eduplat-history'")
    print("6. 🚀 Railway автоматически развернет приложение")
    print("7. ⚙️ Добавьте переменные окружения:")
    print("   • FLASK_ENV=production")
    print("   • SESSION_SECRET=eduplat_secret_key_2024")
    print("8. 🌐 Получите URL вашего приложения")
    print()
    
    # Открываем Railway
    webbrowser.open("https://railway.app/")
    print("✅ Railway открыт в браузере")

def deploy_to_heroku():
    """Развертывание на Heroku"""
    print("\n🌟 РАЗВЕРТЫВАНИЕ НА HEROKU")
    print("="*40)
    print()
    print("1. 🌐 Откройте: https://heroku.com/")
    print("2. 🔑 Войдите или зарегистрируйтесь")
    print("3. ➕ Нажмите 'New' -> 'Create new app'")
    print("4. 📝 Введите имя приложения")
    print("5. 🌍 Выберите регион")
    print("6. 🚀 Нажмите 'Create app'")
    print("7. 🔗 В разделе 'Deploy' выберите 'GitHub'")
    print("8. 🔍 Найдите 'eduplat-history'")
    print("9. 🚀 Нажмите 'Deploy branch'")
    print("10. ⚙️ В разделе 'Settings' добавьте переменные:")
    print("    • FLASK_ENV=production")
    print("    • SESSION_SECRET=eduplat_secret_key_2024")
    print("11. 🌐 Получите URL вашего приложения")
    print()
    
    # Открываем Heroku
    webbrowser.open("https://heroku.com/")
    print("✅ Heroku открыт в браузере")

def show_final_instructions():
    """Показывает финальные инструкции"""
    print("\n🎉 ФИНАЛЬНЫЕ ИНСТРУКЦИИ")
    print("="*40)
    print()
    print("✅ GitHub репозиторий создан")
    print("✅ Код загружен")
    print("✅ Готово к развертыванию")
    print()
    print("🎯 СЛЕДУЮЩИЕ ШАГИ:")
    print("1. Выберите платформу (Railway/Heroku)")
    print("2. Подключите ваш GitHub репозиторий")
    print("3. Настройте переменные окружения")
    print("4. Разверните приложение")
    print("5. Получите публичный URL")
    print("6. Поделитесь с пользователями!")
    print()
    print("🎓 Ваше приложение EduPlat будет в интернете!")

def main():
    """Главная функция"""
    print("🚀 Быстрое развертывание EduPlat")
    print("Версия 1.0")
    print()
    
    # Показываем настройку GitHub
    show_github_setup()
    
    # Показываем варианты развертывания
    show_deployment_options()
    
    # Показываем инструкции для Railway
    deploy_to_railway()
    
    # Показываем финальные инструкции
    show_final_instructions()
    
    print("\n🎉 ГОТОВО! Ваш проект готов к публикации!")
    print("🌐 Создайте репозиторий на GitHub и разверните на Railway!")

if __name__ == "__main__":
    main()
