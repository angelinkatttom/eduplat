#!/usr/bin/env python3
"""
Демонстрация обновленного заголовка секции
"""

import subprocess
import webbrowser
import time
import os

def main():
    print("❓ ДЕМОНСТРАЦИЯ ОБНОВЛЕННОГО ЗАГОЛОВКА СЕКЦИИ")
    print("=" * 60)
    
    # Запуск Flask приложения
    print("📱 Запуск Flask приложения...")
    try:
        # Запуск в фоновом режиме
        process = subprocess.Popen([
            'python3', 'app.py'
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Ждем запуска
        time.sleep(3)
        
        print("✅ Flask приложение запущено на порту 5000")
        print("✅ Обновлен заголовок секции")
        print("")
        
        print("📝 ОБНОВЛЕНИЕ ЗАГОЛОВКА:")
        print("• Старый заголовок: 'Почему Виртуозо работает'")
        print("• Новый заголовок: 'Почему мы?'")
        print("")
        
        print("🎯 ПРЕИМУЩЕСТВА НОВОГО ЗАГОЛОВКА:")
        print("• Более личный и доверительный тон")
        print("• Короче и лаконичнее")
        print("• Создает ощущение диалога с родителями")
        print("• Подчеркивает человеческий фактор")
        print("• Более современный и дружелюбный")
        print("")
        
        print("💡 ПСИХОЛОГИЧЕСКИЙ ЭФФЕКТ:")
        print("• 'Почему мы?' звучит как личная рекомендация")
        print("• Родители чувствуют, что с ними разговаривают")
        print("• Убирает формальность и добавляет теплоты")
        print("• Создает ощущение выбора и доверия")
        print("• Более эмоционально вовлекает")
        print("")
        
        print("🔍 Проверяем доступность...")
        try:
            import requests
            response = requests.get('http://localhost:5000', timeout=5)
            if response.status_code == 200:
                print("✅ Главная страница доступна")
            else:
                print(f"⚠️ Статус: {response.status_code}")
        except:
            print("⚠️ Не удалось проверить доступность")
        
        print("")
        print("🌐 Открываем браузер...")
        webbrowser.open('http://localhost:5000')
        
        print("")
        print("📋 ИНСТРУКЦИИ ДЛЯ ТЕСТИРОВАНИЯ:")
        print("1. Прокрутите страницу вниз до секции 'Почему мы?'")
        print("2. Убедитесь, что заголовок изменился")
        print("3. Проверьте, что новый заголовок звучит более лично")
        print("4. Убедитесь, что секция остается читаемой")
        print("5. Протестируйте на мобильных устройствах")
        
        print("")
        print("⏹️ Для остановки нажмите Ctrl+C")
        
        try:
            process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Остановка приложения...")
            process.terminate()
            print("✅ Приложение остановлено")
            
    except Exception as e:
        print(f"❌ Ошибка запуска: {e}")

if __name__ == "__main__":
    main()


