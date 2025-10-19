#!/usr/bin/env python3
"""
Демонстрация всех экранов Виртуозо
"""

import subprocess
import time
import webbrowser
import os
import signal
import sys

def kill_process_on_port(port):
    """Убивает процесс на указанном порту"""
    try:
        result = subprocess.run(['lsof', '-ti', f':{port}'], capture_output=True, text=True)
        if result.stdout.strip():
            pids = result.stdout.strip().split('\n')
            for pid in pids:
                if pid:
                    os.kill(int(pid), signal.SIGKILL)
                    print(f"✅ Убит процесс {pid} на порту {port}")
    except Exception as e:
        print(f"⚠️ Не удалось убить процесс на порту {port}: {e}")

def start_flask_app():
    """Запускает Flask приложение"""
    print("🚀 Запуск Flask приложения...")
    
    # Убиваем процессы на порту 5001
    kill_process_on_port(5001)
    
    # Запускаем Flask приложение
    try:
        process = subprocess.Popen([
            sys.executable, 'app.py'
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Ждем немного для запуска
        time.sleep(3)
        
        # Проверяем, что процесс запустился
        if process.poll() is None:
            print("✅ Flask приложение запущено на порту 5001")
            return process
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Ошибка запуска Flask: {stderr.decode()}")
            return None
            
    except Exception as e:
        print(f"❌ Ошибка запуска Flask: {e}")
        return None

def show_screens_info():
    """Показывает информацию о всех экранах"""
    print("\n" + "="*70)
    print("🎯 ВСЕ ЭКРАНЫ ВИРТУОЗО")
    print("="*70)
    print()
    print("📱 ДОСТУПНЫЕ ЭКРАНЫ:")
    print()
    print("1️⃣ ПРОДАЮЩИЙ ЛЕНДИНГ (Главная страница)")
    print("   URL: http://localhost:5001/")
    print("   Описание: Продающий лендинг с формой онбординга")
    print("   Функции:")
    print("   • Hero секция с CTA")
    print("   • Предметные иконки")
    print("   • Продающая формула (4 колонки)")
    print("   • Roadmap 'Твой путь к знаниям'")
    print("   • Прозрачность данных")
    print("   • Блок 'Почему мы?'")
    print("   • Формы онбординга")
    print("   • Геймификация и аналитика")
    print("   • Финальные CTA")
    print()
    print("2️⃣ ОСНОВНОЕ ПРИЛОЖЕНИЕ (Второй экран)")
    print("   URL: http://localhost:5001/learn")
    print("   Описание: Главная страница с предметами, прогрессом и тестами")
    print("   Функции:")
    print("   • Навигация по предметам")
    print("   • Твой прогресс")
    print("   • Строка 'Пройти прикольные тесты'")
    print("   • ИИ-учителя и аватары")
    print("   • Геймификация")
    print("   • Социальные функции")
    print("   • Аналитика")
    print()
    print("3️⃣ ОРИГИНАЛЬНЫЙ ЛЕНДИНГ")
    print("   URL: http://localhost:5001/original")
    print("   Описание: Оригинальный лендинг с анимациями")
    print("   Функции:")
    print("   • Анимированные иконки")
    print("   • Roadmap с эффектами")
    print("   • Механики платформы")
    print("   • CTA секции")
    print()
    print("🔗 ДОПОЛНИТЕЛЬНЫЕ СТРАНИЦЫ:")
    print("   • /psych-tests - Психологические тесты")
    print("   • /adaptive-tests - Адаптивные тесты")
    print("   • /profile - Профиль пользователя")
    print("   • /friends - Социальные функции")
    print("   • /minigames - Мини-игры")
    print("   • /leaderboard - Рейтинг")
    print("   • /analytics - Аналитика")
    print()
    print("🎨 ОСОБЕННОСТИ ДИЗАЙНА:")
    print("   • Тёмная тема с неоновыми эффектами")
    print("   • Адаптивная вёрстка")
    print("   • Анимации и микроинтеракции")
    print("   • Интерактивные элементы")
    print("   • Современный UI/UX")
    print()

def open_browser_screens():
    """Открывает браузер с разными экранами"""
    print("🌐 Открытие браузера с экранами...")
    time.sleep(2)
    
    try:
        # Открываем продающий лендинг
        webbrowser.open('http://localhost:5001/')
        print("✅ Открыт продающий лендинг")
        
        time.sleep(1)
        
        # Открываем основное приложение в новой вкладке
        webbrowser.open('http://localhost:5001/learn')
        print("✅ Открыто основное приложение (второй экран)")
        
        time.sleep(1)
        
        # Открываем оригинальный лендинг в новой вкладке
        webbrowser.open('http://localhost:5001/original')
        print("✅ Открыт оригинальный лендинг")
        
    except Exception as e:
        print(f"❌ Ошибка открытия браузера: {e}")

def show_navigation_guide():
    """Показывает руководство по навигации"""
    print("\n" + "="*50)
    print("🧭 РУКОВОДСТВО ПО НАВИГАЦИИ")
    print("="*50)
    print()
    print("📋 КАК ПРОТЕСТИРОВАТЬ ВСЕ ЭКРАНЫ:")
    print()
    print("1️⃣ ПРОДАЮЩИЙ ЛЕНДИНГ (http://localhost:5001/):")
    print("   • Нажмите 'Начать обучение' - откроется форма")
    print("   • Заполните форму и отправьте")
    print("   • Нажмите на предметные иконки")
    print("   • Наведите на карточки 'Почему мы?'")
    print("   • Протестируйте hover-эффекты")
    print()
    print("2️⃣ ОСНОВНОЕ ПРИЛОЖЕНИЕ (http://localhost:5001/learn):")
    print("   • Посмотрите навигацию по предметам")
    print("   • Проверьте 'Твой прогресс'")
    print("   • Нажмите 'Пройти прикольные тесты'")
    print("   • Изучите ИИ-учителей и аватаров")
    print("   • Протестируйте геймификацию")
    print("   • Проверьте социальные функции")
    print()
    print("3️⃣ ОРИГИНАЛЬНЫЙ ЛЕНДИНГ (http://localhost:5001/original):")
    print("   • Посмотрите анимированные иконки")
    print("   • Протестируйте roadmap с эффектами")
    print("   • Изучите механики платформы")
    print("   • Проверьте CTA секции")
    print()
    print("🔧 ТЕХНИЧЕСКОЕ ТЕСТИРОВАНИЕ:")
    print("   • Проверьте адаптивность на разных экранах")
    print("   • Протестируйте формы и валидацию")
    print("   • Проверьте анимации и переходы")
    print("   • Убедитесь в корректной работе API")
    print()

def main():
    """Главная функция"""
    print("🎯 ДЕМОНСТРАЦИЯ ВСЕХ ЭКРАНОВ ВИРТУОЗО")
    print("="*50)
    print()
    
    # Показываем информацию о экранах
    show_screens_info()
    
    # Запускаем Flask приложение
    flask_process = start_flask_app()
    
    if flask_process:
        try:
            # Открываем браузер с экранами
            open_browser_screens()
            
            # Показываем руководство по навигации
            show_navigation_guide()
            
            print("\n🎉 ВСЕ ЭКРАНЫ ЗАПУЩЕНЫ!")
            print("="*40)
            print("✅ Flask приложение работает на порту 5001")
            print("✅ Браузер открыт с тремя экранами")
            print("✅ Все функции доступны")
            print()
            print("📱 ДОСТУПНЫЕ ЭКРАНЫ:")
            print("• http://localhost:5001/ - Продающий лендинг")
            print("• http://localhost:5001/learn - Основное приложение (второй экран)")
            print("• http://localhost:5001/original - Оригинальный лендинг")
            print()
            print("🛑 Для остановки нажмите Ctrl+C")
            print()
            
            # Ждем завершения
            flask_process.wait()
            
        except KeyboardInterrupt:
            print("\n🛑 Остановка приложения...")
            flask_process.terminate()
            flask_process.wait()
            print("✅ Приложение остановлено")
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            if flask_process:
                flask_process.terminate()
    else:
        print("❌ Не удалось запустить приложение")

if __name__ == "__main__":
    main()


