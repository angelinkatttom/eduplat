#!/usr/bin/env python3
"""
Автоматическое развертывание EduPlat на Heroku
"""

import os
import subprocess
import sys
import time

def check_heroku_cli():
    """Проверяет наличие Heroku CLI"""
    try:
        result = subprocess.run(["heroku", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Heroku CLI найден: {result.stdout.strip()}")
            return True
        else:
            print("❌ Heroku CLI не работает")
            return False
    except FileNotFoundError:
        print("❌ Heroku CLI не установлен")
        return False

def install_heroku_cli_instructions():
    """Показывает инструкции по установке Heroku CLI"""
    print("\n📥 УСТАНОВКА HEROKU CLI:")
    print("macOS: brew install heroku/brew/heroku")
    print("Linux: curl https://cli-assets.heroku.com/install.sh | sh")
    print("Windows: https://devcenter.heroku.com/articles/heroku-cli")
    print("\nПосле установки перезапустите терминал и попробуйте снова.")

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

def auto_deploy():
    """Автоматическое развертывание"""
    print("🚀 АВТОМАТИЧЕСКОЕ РАЗВЕРТЫВАНИЕ EDUPLAT")
    print("="*50)
    
    # Проверяем Heroku CLI
    if not check_heroku_cli():
        install_heroku_cli_instructions()
        return False
    
    # Проверяем Git
    if not check_git():
        print("❌ Установите Git: https://git-scm.com/")
        return False
    
    # Генерируем уникальное имя приложения
    import hashlib
    app_name = "eduplat-history-" + hashlib.md5(str(time.time()).encode()).hexdigest()[:8]
    
    print(f"\n📱 Создание Heroku приложения: {app_name}")
    
    try:
        # Создаем Heroku приложение
        result = subprocess.run(["heroku", "create", app_name], check=True, capture_output=True, text=True)
        print("✅ Heroku приложение создано")
        print(f"URL: https://{app_name}.herokuapp.com")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка создания Heroku приложения: {e}")
        if "Name is already taken" in str(e):
            print("💡 Попробуйте запустить скрипт снова - будет сгенерировано новое имя")
        return False
    
    # Настраиваем переменные окружения
    print("\n🔧 Настройка переменных окружения...")
    try:
        subprocess.run(["heroku", "config:set", "FLASK_ENV=production"], check=True)
        subprocess.run(["heroku", "config:set", "SESSION_SECRET=eduplat_secret_key_2024"], check=True)
        print("✅ Переменные окружения настроены")
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка настройки переменных: {e}")
        return False
    
    # Развертываем
    print("\n🚀 Развертывание...")
    try:
        # Добавляем все файлы
        subprocess.run(["git", "add", "."], check=True)
        
        # Делаем коммит
        subprocess.run(["git", "commit", "-m", "Deploy EduPlat to Heroku"], check=True)
        
        # Отправляем на Heroku
        subprocess.run(["git", "push", "heroku", "main"], check=True)
        
        print("✅ Развертывание завершено!")
        print(f"🌐 Ваше приложение: https://{app_name}.herokuapp.com")
        
        # Открываем приложение
        print("\n🌐 Открытие приложения...")
        subprocess.run(["heroku", "open", "-a", app_name])
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка развертывания: {e}")
        return False

def show_manual_instructions():
    """Показывает инструкции для ручного развертывания"""
    print("\n📋 РУЧНОЕ РАЗВЕРТЫВАНИЕ")
    print("="*40)
    print("1. Зайдите на https://heroku.com/")
    print("2. Создайте аккаунт или войдите")
    print("3. Нажмите 'New' -> 'Create new app'")
    print("4. Введите имя приложения")
    print("5. Выберите регион")
    print("6. Нажмите 'Create app'")
    print("7. В разделе 'Deploy' выберите 'GitHub'")
    print("8. Подключите ваш репозиторий")
    print("9. Нажмите 'Deploy branch'")
    print("10. В разделе 'Settings' добавьте переменные:")
    print("    - FLASK_ENV=production")
    print("    - SESSION_SECRET=your_secret_key")

def main():
    """Главная функция"""
    print("🚀 Автоматическое развертывание EduPlat")
    print("Версия 1.0")
    print()
    
    if auto_deploy():
        print("\n🎉 Развертывание успешно завершено!")
        print("\n📋 Дополнительные команды:")
        print("   heroku logs --tail")
        print("   heroku open")
        print("   heroku restart")
    else:
        print("\n❌ Автоматическое развертывание не удалось")
        print("\n💡 Альтернативные варианты:")
        show_manual_instructions()
        
        print("\n🌐 Другие платформы:")
        print("   - Railway: https://railway.app/")
        print("   - Render: https://render.com/")
        print("   - Vercel: https://vercel.com/")
        print("   - Netlify: https://netlify.com/")

if __name__ == "__main__":
    main()
