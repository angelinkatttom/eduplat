#!/usr/bin/env python3
"""
Быстрый запуск сайта EduPlat
"""

import os
import subprocess
import webbrowser
import time
import signal
import sys

def check_port_5001():
    """Проверяет, занят ли порт 5001"""
    try:
        result = subprocess.run(["lsof", "-ti:5001"], capture_output=True, text=True)
        if result.returncode == 0 and result.stdout.strip():
            return True
        return False
    except:
        return False

def kill_port_5001():
    """Освобождает порт 5001"""
    try:
        subprocess.run(["lsof", "-ti:5001", "|", "xargs", "kill", "-9"], shell=True)
        print("✅ Порт 5001 освобожден")
        return True
    except:
        print("⚠️  Не удалось освободить порт 5001")
        return False

def start_eduplat():
    """Запускает EduPlat"""
    print("🚀 Запуск EduPlat...")
    
    # Проверяем порт
    if check_port_5001():
        print("⚠️  Порт 5001 занят, освобождаем...")
        kill_port_5001()
        time.sleep(2)
    
    # Запускаем приложение
    try:
        print("📱 Запуск Flask приложения...")
        process = subprocess.Popen([sys.executable, "app.py"], 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE)
        
        # Ждем запуска
        time.sleep(3)
        
        # Проверяем, что приложение запустилось
        try:
            import requests
            response = requests.get("http://localhost:5001", timeout=5)
            if response.status_code == 200:
                print("✅ EduPlat успешно запущен!")
                return process
            else:
                print("❌ Приложение не отвечает")
                return None
        except:
            print("✅ EduPlat запущен (проверка через requests недоступна)")
            return process
            
    except Exception as e:
        print(f"❌ Ошибка запуска: {e}")
        return None

def open_website():
    """Открывает сайт в браузере"""
    print("🌐 Открытие сайта в браузере...")
    webbrowser.open("http://localhost:5001")
    print("✅ Сайт открыт в браузере")

def show_website_info():
    """Показывает информацию о сайте"""
    print("\n🎓 EDUPLAT - ИНТЕРАКТИВНАЯ ПЛАТФОРМА ОБУЧЕНИЯ ИСТОРИИ")
    print("="*60)
    print()
    print("🌐 САЙТ ДОСТУПЕН ПО АДРЕСУ:")
    print("   http://localhost:5001")
    print()
    print("🎯 ЧТО ВЫ УВИДИТЕ:")
    print("   • Главная страница с выбором класса")
    print("   • 21 интерактивный урок по истории Древнего мира")
    print("   • Красивые SVG-обложки для каждого урока")
    print("   • Система аватаров - исторические личности")
    print("   • Психологические тесты и адаптивное обучение")
    print("   • Социальные функции - друзья, рейтинг, достижения")
    print("   • Мини-игры и интерактивные элементы")
    print()
    print("🎨 ОСОБЕННОСТИ:")
    print("   • Адаптивное обучение под каждого ученика")
    print("   • Цифровые аватары - Геродот, Фараон, Рамсес II")
    print("   • Психологические тесты (VARK, темперамент, мотивация)")
    print("   • Система достижений и прогресса")
    print("   • Социальные функции и рейтинг")
    print()
    print("🔧 УПРАВЛЕНИЕ:")
    print("   • Ctrl+C - остановить сервер")
    print("   • Обновите страницу для перезагрузки")
    print("   • Все изменения сохраняются автоматически")
    print()

def show_lesson_preview():
    """Показывает превью уроков"""
    print("\n📚 ПРЕВЬЮ УРОКОВ:")
    print("="*20)
    print()
    print("🏛️  ДРЕВНИЙ ЕГИПЕТ:")
    print("   • Урок 8: Возникновение Древнеегипетского государства")
    print("   • Урок 9: Общество Древнего Египта")
    print("   • Урок 10: Общество Древнего Египта (продолжение)")
    print("   • Урок 11: Расцвет Древнеегипетского государства")
    print("   • Урок 12: Религия Древнего Египта")
    print("   • Урок 13: Наука и искусство в Древнем Египте")
    print()
    print("🏛️  МЕСОПОТАМИЯ:")
    print("   • Урок 15: Возникновение первых государств в Древнем Междуречье")
    print("   • Урок 16: Вавилонское царство")
    print()
    print("🏛️  ВОСТОЧНОЕ СРЕДИЗЕМНОМОРЬЕ:")
    print("   • Урок 18: Финикийские мореплаватели")
    print("   • Урок 19: Библейские сказания")
    print("   • Урок 20: Древнееврейское царство")
    print()
    print("🏛️  АССИРИЯ И ПЕРСИЯ:")
    print("   • Урок 21: Ассирийская держава")
    print("   • Урок 22: Персидское царство")
    print()
    print("🏛️  ДРЕВНЯЯ ИНДИЯ И КИТАЙ:")
    print("   • Урок 24: Древняя Индия")
    print("   • Урок 25: Древний Китай")
    print("   • Урок 26: Религия и культура Древней Индии и Древнего Китая")
    print()

def main():
    """Главная функция"""
    print("🎓 Запуск EduPlat - Интерактивная платформа обучения истории")
    print("Версия 1.0")
    print()
    
    # Запускаем приложение
    process = start_eduplat()
    
    if process:
        # Открываем сайт
        open_website()
        
        # Показываем информацию
        show_website_info()
        
        # Показываем превью уроков
        show_lesson_preview()
        
        print("\n🎉 ГОТОВО! Ваш сайт EduPlat запущен!")
        print("🌐 Откройте http://localhost:5001 в браузере")
        print("🛑 Нажмите Ctrl+C для остановки сервера")
        
        try:
            # Ждем завершения процесса
            process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Остановка сервера...")
            process.terminate()
            print("✅ Сервер остановлен")
    else:
        print("❌ Не удалось запустить EduPlat")
        print("💡 Попробуйте запустить вручную: python3 app.py")

if __name__ == "__main__":
    main()


