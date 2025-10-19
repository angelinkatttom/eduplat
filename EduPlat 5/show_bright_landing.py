#!/usr/bin/env python3
"""
Демонстрация яркой главной страницы EduPlat с красочным фоном
"""

import webbrowser
import time

def show_bright_landing_info():
    """Показывает информацию о яркой главной странице"""
    print("🎨 ЯРКАЯ ГЛАВНАЯ СТРАНИЦА EDUPLAT")
    print("="*45)
    print()
    print("🌐 АДРЕС: http://localhost:5001")
    print()
    print("🎯 ЧТО ИЗМЕНИЛОСЬ:")
    print("   • Убран темный фон")
    print("   • Добавлен яркий градиентный фон")
    print("   • Анимированный градиент")
    print("   • Стеклянные карточки")
    print("   • Яркие неоновые эффекты")
    print()
    print("🌈 ЦВЕТОВАЯ ПАЛИТРА:")
    print("   • #667eea - синий")
    print("   • #764ba2 - фиолетовый")
    print("   • #f093fb - розовый")
    print("   • #f5576c - красный")
    print("   • #4facfe - голубой")
    print()

def show_background_effects():
    """Показывает эффекты фона"""
    print("✨ ЭФФЕКТЫ ФОНА:")
    print("="*20)
    print()
    print("🌈 ГРАДИЕНТНЫЙ ФОН:")
    print("   • 5 цветов в градиенте")
    print("   • Анимация сдвига градиента")
    print("   • Плавные переходы цветов")
    print("   • Размер 400% x 400%")
    print()
    print("💫 ЧАСТИЦЫ:")
    print("   • Белые полупрозрачные частицы")
    print("   • Анимация плавания")
    print("   • Разные размеры и задержки")
    print("   • Случайное расположение")
    print()
    print("🔮 СТЕКЛЯННЫЕ ЭФФЕКТЫ:")
    print("   • backdrop-filter: blur(20px)")
    print("   • Полупрозрачный фон")
    print("   • Белые границы")
    print("   • Тени для глубины")
    print()

def show_card_styles():
    """Показывает стили карточек"""
    print("🎨 СТИЛИ КАРТОЧЕК:")
    print("="*25)
    print()
    print("💎 СТЕКЛЯННЫЕ КАРТОЧКИ:")
    print("   • background: rgba(255, 255, 255, 0.2)")
    print("   • backdrop-filter: blur(20px)")
    print("   • border: 1px solid rgba(255, 255, 255, 0.3)")
    print("   • box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1)")
    print()
    print("🌟 АНИМАЦИИ:")
    print("   • sparkle - мерцание иконок")
    print("   • bounce - подпрыгивание")
    print("   • float - плавание")
    print("   • rotate - вращение")
    print()
    print("🎯 HOVER ЭФФЕКТЫ:")
    print("   • translateY(-5px) - подъем")
    print("   • box-shadow - тени")
    print("   • transform - масштабирование")
    print("   • transition - плавные переходы")
    print()

def show_technical_details():
    """Показывает технические детали"""
    print("🔧 ТЕХНИЧЕСКИЕ ДЕТАЛИ:")
    print("="*30)
    print()
    print("📁 ИЗМЕНЕННЫЕ ФАЙЛЫ:")
    print("   • templates/landing.html - яркий фон")
    print("   • Добавлены CSS анимации")
    print("   • Обновлены стили карточек")
    print()
    print("🎨 CSS СВОЙСТВА:")
    print("   • background: linear-gradient()")
    print("   • background-size: 400% 400%")
    print("   • animation: gradientShift 8s")
    print("   • backdrop-filter: blur()")
    print("   • rgba() для прозрачности")
    print()
    print("⚡ ПРОИЗВОДИТЕЛЬНОСТЬ:")
    print("   • CSS анимации (GPU ускорение)")
    print("   • backdrop-filter (современные браузеры)")
    print("   • Плавные переходы")
    print("   • Оптимизированные эффекты")
    print()

def show_color_scheme():
    """Показывает цветовую схему"""
    print("🎨 ЦВЕТОВАЯ СХЕМА:")
    print("="*20)
    print()
    print("🌈 ОСНОВНЫЕ ЦВЕТА:")
    print("   • #667eea - синий (0%)")
    print("   • #764ba2 - фиолетовый (25%)")
    print("   • #f093fb - розовый (50%)")
    print("   • #f5576c - красный (75%)")
    print("   • #4facfe - голубой (100%)")
    print()
    print("💫 ДОПОЛНИТЕЛЬНЫЕ ЭФФЕКТЫ:")
    print("   • Белые частицы")
    print("   • Стеклянные карточки")
    print("   • Неоновые границы")
    print("   • Анимированные иконки")
    print()

def main():
    """Главная функция"""
    print("🎨 Демонстрация яркой главной страницы EduPlat")
    print("Версия 1.2 - Яркий красочный фон")
    print()
    
    # Показываем информацию
    show_bright_landing_info()
    show_background_effects()
    show_card_styles()
    show_technical_details()
    show_color_scheme()
    
    print("🌐 ОТКРЫТИЕ ЯРКОЙ ГЛАВНОЙ СТРАНИЦЫ...")
    webbrowser.open("http://localhost:5001")
    print("✅ Яркая главная страница открыта в браузере")
    
    print("\n🎉 ГОТОВО! Яркая главная страница работает!")
    print("📱 Проверьте http://localhost:5001 в браузере")
    print("🌈 Наслаждайтесь ярким красочным фоном!")
    print("✨ Стеклянные карточки и анимированные иконки!")
    print("🚀 Нажмите 'Начать обучение прямо сейчас' для перехода к функциональной части")

if __name__ == "__main__":
    main()


