#!/usr/bin/env python3
"""
Демонстрация улучшенной формы "Начать обучение"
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
    """Открывает браузер с улучшенной формой"""
    print("🌐 Открытие браузера...")
    time.sleep(2)
    
    try:
        webbrowser.open('http://localhost:5001/')
        print("✅ Браузер открыт с улучшенной формой")
    except Exception as e:
        print(f"❌ Ошибка открытия браузера: {e}")

def show_form_info():
    """Показывает информацию об улучшенной форме"""
    print("\n" + "="*70)
    print("🎯 УЛУЧШЕННАЯ ФОРМА 'НАЧАТЬ ОБУЧЕНИЕ'")
    print("="*70)
    print()
    print("📋 НОВЫЕ ФУНКЦИИ:")
    print("✅ Двухстраничный онбординг")
    print("✅ Индикатор прогресса")
    print("✅ Автоформатирование телефона")
    print("✅ Валидация в реальном времени")
    print("✅ Теги увлечений")
    print("✅ Шкала отношения к учёбе")
    print("✅ Inline ошибки")
    print("✅ Микротексты и подсказки")
    print()
    print("📱 СТРАНИЦА 1 - РОДИТЕЛЬ:")
    print("✅ Имя родителя (обязательно)")
    print("✅ Телефон родителя (обязательно)")
    print("   • Автозамена 8 → +7")
    print("   • Формат: +7 (XXX) XXX-XX-XX")
    print("   • Валидация: 10 цифр после +7")
    print("✅ Email родителя (обязательно)")
    print("   • Валидация формата @...")
    print("   • Проверка домена (.ru, .com, .org)")
    print("✅ Кнопка 'Далее' → переход на страницу 2")
    print()
    print("👶 СТРАНИЦА 2 - РЕБЁНОК:")
    print("✅ Имя ребёнка (обязательно)")
    print("✅ Класс (обязательно, только 5-11)")
    print("✅ Увлечения (multi-select теги)")
    print("   • Ввод и нажатие Enter")
    print("   • Удаление тегов")
    print("   • Примеры: кей-поп, хоккей, рисование")
    print("✅ Отношение к учёбе (радио 1-5)")
    print("   • 1 — Не нравится")
    print("   • 2 — Скорее не нравится")
    print("   • 3 — Нейтрально")
    print("   • 4 — Скорее нравится")
    print("   • 5 — Очень люблю")
    print("✅ Кнопка 'Получить персональное предложение'")
    print()
    print("🔧 ЛОГИКА И ВАЛИДАЦИЯ:")
    print("✅ Авто-замена 8 → +7")
    print("✅ Скобки: (XXX) XXX-XX-XX")
    print("✅ Проверка: 10 цифр после +7")
    print("✅ Email: проверка @ и домена")
    print("✅ Класс: только 5-11")
    print("✅ Inline ошибки при потере фокуса")
    print()
    print("🎨 UX И MICROCOPY:")
    print("✅ Подсказки для всех полей")
    print("✅ Inline ошибки с описанием")
    print("✅ Валидация в реальном времени")
    print("✅ Микротексты под кнопками")
    print("✅ Гарантии: 'Бесплатный 7-дневный период'")
    print()
    print("⚙️ ТЕХНИЧЕСКИЕ ОСОБЕННОСТИ:")
    print("✅ API endpoint /api/leads с валидацией")
    print("✅ Двухстраничная навигация")
    print("✅ Автоформатирование телефона")
    print("✅ Теги увлечений с добавлением/удалением")
    print("✅ Шкала отношения к учёбе")
    print("✅ Валидация на клиенте и сервере")
    print("✅ Обработка ошибок")
    print()

def show_testing_guide():
    """Показывает руководство по тестированию"""
    print("\n" + "="*50)
    print("🧪 РУКОВОДСТВО ПО ТЕСТИРОВАНИЮ")
    print("="*50)
    print()
    print("📋 КАК ПРОТЕСТИРОВАТЬ ФОРМУ:")
    print()
    print("1️⃣ СТРАНИЦА 1 - РОДИТЕЛЬ:")
    print("   • Заполните имя родителя")
    print("   • Введите телефон (попробуйте 8XXXXXXXXXX)")
    print("   • Проверьте автоформатирование")
    print("   • Введите email (проверьте валидацию)")
    print("   • Нажмите 'Далее'")
    print()
    print("2️⃣ СТРАНИЦА 2 - РЕБЁНОК:")
    print("   • Заполните имя ребёнка")
    print("   • Выберите класс (5-11)")
    print("   • Добавьте увлечения (введите и нажмите Enter)")
    print("   • Выберите отношение к учёбе (1-5)")
    print("   • Нажмите 'Получить персональное предложение'")
    print()
    print("🔍 ТЕСТИРОВАНИЕ ВАЛИДАЦИИ:")
    print("   • Попробуйте оставить поля пустыми")
    print("   • Введите неверный формат телефона")
    print("   • Введите неверный email")
    print("   • Выберите класс вне диапазона 5-11")
    print("   • Не выберите отношение к учёбе")
    print()
    print("📱 ТЕСТИРОВАНИЕ UX:")
    print("   • Проверьте автоформатирование телефона")
    print("   • Добавьте/удалите теги увлечений")
    print("   • Протестируйте шкалу отношения к учёбе")
    print("   • Проверьте индикатор прогресса")
    print("   • Протестируйте на мобильных устройствах")
    print()

def main():
    """Главная функция"""
    print("🎯 ДЕМОНСТРАЦИЯ УЛУЧШЕННОЙ ФОРМЫ 'НАЧАТЬ ОБУЧЕНИЕ'")
    print("="*60)
    print()
    
    # Показываем информацию о форме
    show_form_info()
    
    # Запускаем Flask приложение
    flask_process = start_flask_app()
    
    if flask_process:
        try:
            # Открываем браузер
            open_browser()
            
            # Показываем руководство по тестированию
            show_testing_guide()
            
            print("\n🎉 УЛУЧШЕННАЯ ФОРМА ЗАПУЩЕНА!")
            print("="*40)
            print("✅ Flask приложение работает на порту 5001")
            print("✅ Браузер открыт с улучшенной формой")
            print("✅ Все функции доступны")
            print()
            print("🔗 ДОСТУПНЫЕ СТРАНИЦЫ:")
            print("• http://localhost:5001/ - Продающий лендинг с улучшенной формой")
            print("• http://localhost:5001/learn - Основное приложение")
            print("• http://localhost:5001/original - Оригинальный лендинг")
            print()
            print("📋 ЧТО МОЖНО ПРОТЕСТИРОВАТЬ:")
            print("• Нажмите 'Начать обучение' - откроется двухстраничная форма")
            print("• Заполните страницу 1 (родитель) и нажмите 'Далее'")
            print("• Заполните страницу 2 (ребёнок) и отправьте форму")
            print("• Протестируйте валидацию и автоформатирование")
            print("• Проверьте теги увлечений и шкалу отношения к учёбе")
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


