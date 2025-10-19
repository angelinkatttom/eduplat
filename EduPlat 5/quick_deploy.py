#!/usr/bin/env python3
"""
Быстрое развертывание EduPlat на Heroku
"""

import os
import subprocess
import sys

def check_heroku_cli():
    """Проверяет наличие Heroku CLI"""
    try:
        subprocess.run(["heroku", "--version"], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def install_heroku_cli():
    """Показывает инструкции по установке Heroku CLI"""
    print("📥 Установка Heroku CLI:")
    print("macOS: brew install heroku/brew/heroku")
    print("Linux: curl https://cli-assets.heroku.com/install.sh | sh")
    print("Windows: https://devcenter.heroku.com/articles/heroku-cli")

def quick_deploy():
    """Быстрое развертывание на Heroku"""
    print("🚀 Быстрое развертывание EduPlat на Heroku")
    print("="*50)
    
    # Проверяем Heroku CLI
    if not check_heroku_cli():
        print("❌ Heroku CLI не установлен!")
        install_heroku_cli()
        return False
    
    print("✅ Heroku CLI найден")
    
    # Проверяем git
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        print("✅ Git найден")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Git не найден! Установите Git")
        return False
    
    # Инициализируем git если нужно
    if not os.path.exists(".git"):
        print("📁 Инициализация Git репозитория...")
        subprocess.run(["git", "init"], check=True)
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", "Initial commit"], check=True)
    
    # Создаем Heroku приложение
    app_name = "eduplat-history-" + str(hash(os.getcwd()))[-8:]
    print(f"📱 Создание Heroku приложения: {app_name}")
    
    try:
        subprocess.run(["heroku", "create", app_name], check=True)
        print("✅ Heroku приложение создано")
    except subprocess.CalledProcessError:
        print("❌ Ошибка создания Heroku приложения")
        return False
    
    # Настраиваем переменные окружения
    print("🔧 Настройка переменных окружения...")
    subprocess.run(["heroku", "config:set", "FLASK_ENV=production"], check=True)
    subprocess.run(["heroku", "config:set", "SESSION_SECRET=eduplat_secret_key_2024"], check=True)
    
    # Развертываем
    print("🚀 Развертывание...")
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", "Deploy EduPlat"], check=True)
    subprocess.run(["git", "push", "heroku", "main"], check=True)
    
    print("✅ Развертывание завершено!")
    print(f"🌐 Ваше приложение: https://{app_name}.herokuapp.com")
    print("\n📋 Дополнительные команды:")
    print(f"   heroku logs --tail -a {app_name}")
    print(f"   heroku open -a {app_name}")
    
    return True

def main():
    """Главная функция"""
    print("🚀 Быстрое развертывание EduPlat")
    print("Версия 1.0")
    print()
    
    if quick_deploy():
        print("\n🎉 Развертывание успешно завершено!")
    else:
        print("\n❌ Развертывание не удалось")

if __name__ == "__main__":
    main()
