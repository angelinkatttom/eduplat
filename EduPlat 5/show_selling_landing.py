#!/usr/bin/env python3
"""
Демонстрация нового продающего лендинга Виртуозо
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

def open_browser():
    """Открывает браузер с лендингом"""
    print("🌐 Открытие браузера...")
    time.sleep(2)
    
    try:
        webbrowser.open('http://localhost:5001')
        print("✅ Браузер открыт с продающим лендингом")
    except Exception as e:
        print(f"❌ Ошибка открытия браузера: {e}")

def show_landing_info():
    """Показывает информацию о лендинге"""
    print("\n" + "="*70)
    print("🎯 ПРОДАЮЩИЙ ЛЕНДИНГ ВИРТУОЗО")
    print("="*70)
    print()
    print("📋 ОСНОВНЫЕ ФУНКЦИИ:")
    print("✅ SEO оптимизация с мета-тегами и структурированными данными")
    print("✅ Hero секция с продающим заголовком и CTA")
    print("✅ Предметные иконки с hover-эффектами")
    print("✅ Краткая продающая формула (4 колонки)")
    print("✅ Roadmap 'Твой путь к знаниям'")
    print("✅ Прозрачность данных (что собираем, зачем, как используем)")
    print("✅ Блок 'Почему мы?' с hover-анимациями")
    print("✅ Формы онбординга с валидацией")
    print("✅ Геймификация и социальность")
    print("✅ Аналитика и отчёты")
    print("✅ Финальные CTA с гарантиями")
    print()
    print("🎨 ДИЗАЙН:")
    print("✅ Современный тёмный дизайн с неоновыми эффектами")
    print("✅ Адаптивная вёрстка для всех устройств")
    print("✅ Анимации и микроинтеракции")
    print("✅ Карусель аватаров с автопрокруткой")
    print("✅ Интерактивные карточки с hover-эффектами")
    print()
    print("🔧 ТЕХНИЧЕСКИЕ ОСОБЕННОСТИ:")
    print("✅ API endpoint /api/leads для обработки форм")
    print("✅ Валидация форм на клиенте и сервере")
    print("✅ Модальные окна для онбординга")
    print("✅ Структурированные данные JSON-LD")
    print("✅ Оптимизация для поисковых систем")
    print()
    print("📊 КОНВЕРСИОННЫЕ ЭЛЕМЕНТЫ:")
    print("✅ Первичный CTA 'Начать обучение'")
    print("✅ Вторичный CTA 'Пройти быстрый тест'")
    print("✅ Форма онбординга (3 поля + анкета)")
    print("✅ Успешное сообщение с дополнительными CTA")
    print("✅ Гарантии и социальные доказательства")
    print("✅ Прозрачность и доверие")
    print()
    print("🎯 ПРОДАЮЩИЕ ТЕЗИСЫ:")
    print("• Персональная программа за 3 минуты")
    print("• Микоуроки 5-12 минут — высокая концентрация")
    print("• ИИ-наставник адаптирует сложность под ребёнка")
    print("• Игры и квесты повышают мотивацию")
    print("• Прозрачная аналитика для родителей")
    print()
    print("🔗 ДОСТУПНЫЕ СТРАНИЦЫ:")
    print("• http://localhost:5001/ - Продающий лендинг")
    print("• http://localhost:5001/original - Оригинальный лендинг")
    print("• http://localhost:5001/learn - Основное приложение")
    print()

def main():
    """Главная функция"""
    print("🎯 ДЕМОНСТРАЦИЯ ПРОДАЮЩЕГО ЛЕНДИНГА ВИРТУОЗО")
    print("="*50)
    print()
    
    # Показываем информацию о лендинге
    show_landing_info()
    
    # Запускаем Flask приложение
    flask_process = start_flask_app()
    
    if flask_process:
        try:
            # Открываем браузер
            open_browser()
            
            print("\n🎉 ПРОДАЮЩИЙ ЛЕНДИНГ ЗАПУЩЕН!")
            print("="*40)
            print("✅ Flask приложение работает на порту 5001")
            print("✅ Браузер открыт с лендингом")
            print("✅ Все функции доступны")
            print()
            print("📋 ЧТО МОЖНО ПРОТЕСТИРОВАТЬ:")
            print("• Нажмите 'Начать обучение' - откроется форма онбординга")
            print("• Заполните форму и отправьте - увидите успешное сообщение")
            print("• Нажмите на предметные иконки - откроются модальные окна")
            print("• Наведите на карточки 'Почему мы?' - увидите hover-эффекты")
            print("• Нажмите на карточки аналитики - откроются детали")
            print("• Протестируйте адаптивность на разных размерах экрана")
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


