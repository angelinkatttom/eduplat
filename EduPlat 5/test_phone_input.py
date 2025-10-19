#!/usr/bin/env python3
"""
Тестирование исправленного ввода телефона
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
    """Открывает браузер с формой"""
    print("🌐 Открытие браузера...")
    time.sleep(2)
    
    try:
        webbrowser.open('http://localhost:5001/')
        print("✅ Браузер открыт с формой")
    except Exception as e:
        print(f"❌ Ошибка открытия браузера: {e}")

def show_testing_guide():
    """Показывает руководство по тестированию телефона"""
    print("\n" + "="*60)
    print("📱 ТЕСТИРОВАНИЕ ВВОДА ТЕЛЕФОНА")
    print("="*60)
    print()
    print("🔧 ИСПРАВЛЕНИЯ:")
    print("✅ Улучшена логика автоформатирования")
    print("✅ Добавлена обработка клавиш Backspace/Delete")
    print("✅ Ограничен ввод только цифрами")
    print("✅ Добавлен maxlength=18 для поля")
    print("✅ Улучшена валидация формата")
    print()
    print("📋 КАК ПРОТЕСТИРОВАТЬ:")
    print()
    print("1️⃣ ОТКРОЙТЕ ФОРМУ:")
    print("   • Перейдите на http://localhost:5001/")
    print("   • Нажмите 'Начать обучение'")
    print("   • Откроется форма с полем телефона")
    print()
    print("2️⃣ ТЕСТИРУЙТЕ ВВОД ТЕЛЕФОНА:")
    print("   • Попробуйте ввести: 8XXXXXXXXXX")
    print("   • Должно автоматически стать: +7 (XXX) XXX-XX-XX")
    print("   • Попробуйте ввести: 7XXXXXXXXXX")
    print("   • Должно автоматически стать: +7 (XXX) XXX-XX-XX")
    print("   • Попробуйте ввести: +7XXXXXXXXXX")
    print("   • Должно автоматически стать: +7 (XXX) XXX-XX-XX")
    print()
    print("3️⃣ ТЕСТИРУЙТЕ УДАЛЕНИЕ:")
    print("   • Используйте Backspace для удаления")
    print("   • Используйте Delete для удаления")
    print("   • Используйте Ctrl+A для выделения всего")
    print("   • Проверьте, что форматирование работает корректно")
    print()
    print("4️⃣ ТЕСТИРУЙТЕ ВАЛИДАЦИЮ:")
    print("   • Введите неполный номер (например, +7 (999) 123)")
    print("   • Должна появиться ошибка при потере фокуса")
    print("   • Введите полный номер: +7 (999) 123-45-67")
    print("   • Ошибка должна исчезнуть")
    print()
    print("5️⃣ ТЕСТИРУЙТЕ ОГРАНИЧЕНИЯ:")
    print("   • Попробуйте ввести больше 11 цифр")
    print("   • Должно ограничиться 11 цифрами")
    print("   • Попробуйте ввести буквы")
    print("   • Должны блокироваться")
    print()
    print("🎯 ОЖИДАЕМЫЕ РЕЗУЛЬТАТЫ:")
    print("✅ Ввод 8XXXXXXXXXX → +7 (XXX) XXX-XX-XX")
    print("✅ Ввод 7XXXXXXXXXX → +7 (XXX) XXX-XX-XX")
    print("✅ Ввод +7XXXXXXXXXX → +7 (XXX) XXX-XX-XX")
    print("✅ Backspace/Delete работают корректно")
    print("✅ Ввод только цифр разрешен")
    print("✅ Максимум 11 цифр")
    print("✅ Валидация формата работает")
    print()

def main():
    """Главная функция"""
    print("📱 ТЕСТИРОВАНИЕ ИСПРАВЛЕННОГО ВВОДА ТЕЛЕФОНА")
    print("="*50)
    print()
    
    # Показываем руководство по тестированию
    show_testing_guide()
    
    # Запускаем Flask приложение
    flask_process = start_flask_app()
    
    if flask_process:
        try:
            # Открываем браузер
            open_browser()
            
            print("\n🎉 ФОРМА ЗАПУЩЕНА ДЛЯ ТЕСТИРОВАНИЯ!")
            print("="*40)
            print("✅ Flask приложение работает на порту 5001")
            print("✅ Браузер открыт с формой")
            print("✅ Поле телефона исправлено")
            print()
            print("🔗 ДОСТУПНЫЕ СТРАНИЦЫ:")
            print("• http://localhost:5001/ - Продающий лендинг с формой")
            print("• http://localhost:5001/learn - Основное приложение")
            print("• http://localhost:5001/original - Оригинальный лендинг")
            print()
            print("📋 ЧТО МОЖНО ПРОТЕСТИРОВАТЬ:")
            print("• Нажмите 'Начать обучение' - откроется форма")
            print("• Протестируйте ввод телефона в поле 'Телефон родителя'")
            print("• Проверьте автоформатирование")
            print("• Протестируйте удаление и редактирование")
            print("• Проверьте валидацию")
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


