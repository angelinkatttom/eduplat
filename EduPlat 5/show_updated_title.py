#!/usr/bin/env python3
"""
Демонстрация обновленного заголовка на главной странице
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
        print("✅ Браузер открыт с обновленным заголовком")
    except Exception as e:
        print(f"❌ Ошибка открытия браузера: {e}")

def show_title_info():
    """Показывает информацию об обновленном заголовке"""
    print("\n" + "="*60)
    print("📝 ОБНОВЛЕННЫЙ ЗАГОЛОВОК НА ГЛАВНОЙ СТРАНИЦЕ")
    print("="*60)
    print()
    print("🔄 ИЗМЕНЕНИЯ:")
    print("✅ Обновлен текст заголовка")
    print("✅ Добавлены стили для привлечения внимания")
    print("✅ Центрирование и крупный шрифт")
    print("✅ Яркий цвет акцента")
    print()
    print("📝 НОВЫЙ ЗАГОЛОВОК:")
    print("✅ Текст: 'Виртуозо — персональное развитие каждого ребёнка с интерактивным обучением, таким же увлекательным, как любимые соцсети'")
    print()
    print("🎨 СТИЛИ:")
    print("✅ По центру: text-align: center")
    print("✅ Крупный шрифт: font-size: 2.5rem")
    print("✅ Яркий цвет акцента: градиент из 4 цветов")
    print("✅ Анимация: gradientShift 4s")
    print("✅ Тень текста: text-shadow с неоновым эффектом")
    print("✅ Адаптивность: 1.8rem на мобильных")
    print()
    print("🎯 ЦЕЛЬ:")
    print("• Сразу привлечь внимание родителей")
    print("• Подчеркнуть персонализацию")
    print("• Показать современный подход")
    print("• Сравнить с соцсетями для понимания")
    print()

def show_testing_guide():
    """Показывает руководство по тестированию"""
    print("\n" + "="*50)
    print("🧪 РУКОВОДСТВО ПО ТЕСТИРОВАНИЮ")
    print("="*50)
    print()
    print("📋 КАК ПРОТЕСТИРОВАТЬ ОБНОВЛЕННЫЙ ЗАГОЛОВОК:")
    print()
    print("1️⃣ ОТКРОЙТЕ ГЛАВНУЮ СТРАНИЦУ:")
    print("   • Перейдите на http://localhost:5001/")
    print("   • Заголовок должен быть в верхней части страницы")
    print()
    print("2️⃣ ПРОВЕРЬТЕ ТЕКСТ:")
    print("   • Должен быть текст: 'Виртуозо — персональное развитие каждого ребёнка с интерактивным обучением, таким же увлекательным, как любимые соцсети'")
    print("   • Текст должен быть по центру")
    print("   • Шрифт должен быть крупным")
    print()
    print("3️⃣ ПРОВЕРЬТЕ СТИЛИ:")
    print("   • Цвет должен быть градиентным (синий → розовый → оранжевый → зеленый)")
    print("   • Должна быть анимация смены цветов")
    print("   • Должна быть тень текста с неоновым эффектом")
    print("   • Текст должен быть по центру")
    print()
    print("4️⃣ ПРОВЕРЬТЕ АДАПТИВНОСТЬ:")
    print("   • На мобильных устройствах шрифт должен быть меньше (1.8rem)")
    print("   • Текст должен оставаться читаемым")
    print("   • Центрирование должно сохраняться")
    print()
    print("5️⃣ ПРОВЕРЬТЕ ВОЗДЕЙСТВИЕ:")
    print("   • Заголовок должен сразу привлекать внимание")
    print("   • Должен подчеркивать персонализацию")
    print("   • Должен показывать современный подход")
    print("   • Сравнение с соцсетями должно быть понятным")
    print()
    print("🎯 ОЖИДАЕМЫЕ РЕЗУЛЬТАТЫ:")
    print("✅ Крупный, яркий заголовок по центру")
    print("✅ Градиентная анимация цветов")
    print("✅ Неоновая тень текста")
    print("✅ Адаптивность на всех устройствах")
    print("✅ Привлечение внимания родителей")
    print("✅ Подчеркивание персонализации")
    print()

def main():
    """Главная функция"""
    print("📝 ДЕМОНСТРАЦИЯ ОБНОВЛЕННОГО ЗАГОЛОВКА")
    print("="*50)
    print()
    
    # Показываем информацию об изменениях
    show_title_info()
    
    # Запускаем Flask приложение
    flask_process = start_flask_app()
    
    if flask_process:
        try:
            # Открываем браузер
            open_browser()
            
            # Показываем руководство по тестированию
            show_testing_guide()
            
            print("\n🎉 ОБНОВЛЕННЫЙ ЗАГОЛОВОК ЗАПУЩЕН!")
            print("="*50)
            print("✅ Flask приложение работает на порту 5001")
            print("✅ Браузер открыт с обновленным заголовком")
            print("✅ Заголовок обновлен и стилизован")
            print()
            print("🔗 ДОСТУПНЫЕ СТРАНИЦЫ:")
            print("• http://localhost:5001/ - Главная страница с новым заголовком")
            print("• http://localhost:5001/learn - Основное приложение")
            print("• http://localhost:5001/original - Оригинальный лендинг")
            print()
            print("📋 ЧТО МОЖНО ПРОТЕСТИРОВАТЬ:")
            print("• Посмотрите на новый заголовок на главной странице")
            print("• Проверьте стили и анимацию")
            print("• Протестируйте адаптивность на разных устройствах")
            print("• Убедитесь в привлекательности для родителей")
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


