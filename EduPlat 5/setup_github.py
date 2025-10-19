#!/usr/bin/env python3
"""
Настройка GitHub репозитория для EduPlat
"""

import os
import subprocess
import webbrowser

def show_github_instructions():
    """Показывает инструкции для создания GitHub репозитория"""
    print("🐙 СОЗДАНИЕ GITHUB РЕПОЗИТОРИЯ")
    print("="*50)
    print()
    print("📋 ПОШАГОВЫЕ ИНСТРУКЦИИ:")
    print()
    print("1. 🌐 Откройте GitHub в браузере")
    print("   https://github.com/new")
    print()
    print("2. 📝 Заполните форму:")
    print("   • Repository name: eduplat-history")
    print("   • Description: 🎓 Interactive educational platform for learning history")
    print("   • Visibility: Public ✅")
    print("   • НЕ добавляйте README, .gitignore или лицензию ❌")
    print()
    print("3. 🚀 Нажмите 'Create repository'")
    print()
    print("4. 📋 Скопируйте URL репозитория (например):")
    print("   https://github.com/YOUR_USERNAME/eduplat-history.git")
    print()
    print("5. 🔧 Выполните команды в терминале:")
    print("   git remote add origin https://github.com/YOUR_USERNAME/eduplat-history.git")
    print("   git push -u origin main")
    print()
    print("6. ✅ Готово! Ваш репозиторий будет публичным")
    print()

def open_github():
    """Открывает GitHub в браузере"""
    print("🌐 Открытие GitHub...")
    webbrowser.open("https://github.com/new")
    print("✅ GitHub открыт в браузере")

def check_git_status():
    """Проверяет статус git"""
    print("🔍 Проверка статуса Git...")
    
    try:
        # Проверяем статус
        result = subprocess.run(["git", "status"], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Git репозиторий готов")
            
            # Проверяем есть ли коммиты
            result = subprocess.run(["git", "log", "--oneline"], capture_output=True, text=True)
            if result.returncode == 0 and result.stdout.strip():
                print("✅ Есть коммиты для отправки")
                return True
            else:
                print("❌ Нет коммитов для отправки")
                return False
        else:
            print("❌ Git репозиторий не инициализирован")
            return False
            
    except Exception as e:
        print(f"❌ Ошибка проверки Git: {e}")
        return False

def show_ready_commands():
    """Показывает готовые команды"""
    print("\n🔧 ГОТОВЫЕ КОМАНДЫ ДЛЯ ВЫПОЛНЕНИЯ:")
    print("="*40)
    print()
    print("После создания репозитория на GitHub выполните:")
    print()
    print("# Замените YOUR_USERNAME на ваше имя пользователя GitHub")
    print("git remote add origin https://github.com/YOUR_USERNAME/eduplat-history.git")
    print("git push -u origin main")
    print()
    print("🎉 После этого ваш репозиторий будет публичным!")

def main():
    """Главная функция"""
    print("🐙 Настройка GitHub репозитория для EduPlat")
    print("Версия 1.0")
    print()
    
    # Проверяем Git
    if not check_git_status():
        print("❌ Git репозиторий не готов")
        print("Выполните: git add . && git commit -m 'Initial commit'")
        return
    
    # Показываем инструкции
    show_github_instructions()
    
    # Открываем GitHub
    open_github()
    
    # Показываем готовые команды
    show_ready_commands()
    
    print("\n🎯 СЛЕДУЮЩИЕ ШАГИ:")
    print("1. Создайте репозиторий на GitHub")
    print("2. Выполните команды выше")
    print("3. Ваш проект будет публичным!")
    print("4. Разверните на Railway или Heroku")

if __name__ == "__main__":
    main()
