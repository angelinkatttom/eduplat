#!/usr/bin/env python3
"""
Пошаговое руководство по загрузке EduPlat в GitHub
"""

import webbrowser

def show_github_upload_steps():
    """Показывает пошаговые инструкции по загрузке"""
    print("🐙 ПОШАГОВОЕ РУКОВОДСТВО ПО ЗАГРУЗКЕ В GITHUB")
    print("="*60)
    print()
    print("📍 ШАГ 1: Откройте GitHub репозиторий")
    print("1. 🌐 Перейдите на: https://github.com/angelinchiktttom/virtuoso")
    print("2. 📋 Вы увидите пустой репозиторий с сообщением:")
    print("   'This repository is empty.'")
    print()
    print("📍 ШАГ 2: Найдите кнопку загрузки")
    print("3. 🔍 Ищите одну из этих кнопок:")
    print("   • 'uploading an existing file' (зеленая кнопка)")
    print("   • 'upload files' (в правом верхнем углу)")
    print("   • 'Add file' -> 'Upload files'")
    print()
    print("📍 ШАГ 3: Загрузите файлы")
    print("4. 📦 Распакуйте архив: EduPlat-GitHub-Ready.zip")
    print("5. 📁 Перетащите ВСЕ файлы в область загрузки")
    print("6. 📝 В поле 'Commit changes' введите:")
    print("   'Initial commit: EduPlat - Interactive History Learning Platform'")
    print()
    print("📍 ШАГ 4: Завершите загрузку")
    print("7. 🚀 Нажмите зеленую кнопку 'Commit changes'")
    print("8. ✅ Готово! Ваш проект в GitHub")
    print()

def show_visual_guide():
    """Показывает визуальное руководство"""
    print("👀 ВИЗУАЛЬНОЕ РУКОВОДСТВО")
    print("="*30)
    print()
    print("🔍 ЧТО ИСКАТЬ НА СТРАНИЦЕ GITHUB:")
    print()
    print("┌─────────────────────────────────────────┐")
    print("│  📁 angelinchiktttom/virtuoso          │")
    print("│                                         │")
    print("│  This repository is empty.             │")
    print("│                                         │")
    print("│  [📤 uploading an existing file] ← ЭТА  │")
    print("│                                         │")
    print("│  Care to check out the GitHub Channel  │")
    print("│  on YouTube while you wait?            │")
    print("└─────────────────────────────────────────┘")
    print()
    print("💡 АЛЬТЕРНАТИВНЫЕ МЕСТА:")
    print("• В правом верхнем углу: 'Add file' -> 'Upload files'")
    print("• В центре страницы: 'uploading an existing file'")
    print("• Зеленая кнопка с иконкой загрузки")
    print()

def show_what_to_upload():
    """Показывает что загружать"""
    print("📦 ЧТО ЗАГРУЖАТЬ")
    print("="*20)
    print()
    print("1. 📁 Распакуйте: EduPlat-GitHub-Ready.zip")
    print("2. 📋 Выберите ВСЕ файлы из папки:")
    print()
    print("✅ ОБЯЗАТЕЛЬНЫЕ ФАЙЛЫ:")
    print("   • app.py")
    print("   • models.py")
    print("   • routes.py")
    print("   • data.py")
    print("   • requirements.txt")
    print("   • Procfile")
    print("   • README.md")
    print("   • static/ (папка с обложками)")
    print("   • templates/ (папка с шаблонами)")
    print()
    print("💡 СОВЕТ: Загружайте ВСЕ файлы сразу")
    print("   GitHub автоматически создаст структуру папок")
    print()

def show_commit_message():
    """Показывает как заполнить commit message"""
    print("📝 ЗАПОЛНЕНИЕ COMMIT MESSAGE")
    print("="*35)
    print()
    print("📍 ГДЕ НАЙТИ ПОЛЕ:")
    print("• Внизу страницы загрузки")
    print("• Поле 'Commit changes'")
    print("• Два поля: 'Add an optional extended description' и 'Commit changes'")
    print()
    print("📋 ЧТО ВВЕСТИ:")
    print("┌─────────────────────────────────────────────────┐")
    print("│ Add an optional extended description:          │")
    print("│ [оставьте пустым]                              │")
    print("│                                                 │")
    print("│ Commit changes:                                 │")
    print("│ Initial commit: EduPlat - Interactive History  │")
    print("│ Learning Platform                              │")
    print("└─────────────────────────────────────────────────┘")
    print()
    print("🚀 ЗАТЕМ НАЖМИТЕ: 'Commit changes' (зеленая кнопка)")
    print()

def open_github_repo():
    """Открывает GitHub репозиторий"""
    print("🌐 Открытие GitHub репозитория...")
    webbrowser.open("https://github.com/angelinchiktttom/virtuoso")
    print("✅ GitHub репозиторий открыт в браузере")

def show_after_upload():
    """Показывает что делать после загрузки"""
    print("🚀 ПОСЛЕ ЗАГРУЗКИ В GITHUB")
    print("="*35)
    print()
    print("✅ ЧТО ПРОИЗОЙДЕТ:")
    print("• Все файлы появятся в репозитории")
    print("• README.md отобразится на главной странице")
    print("• Репозиторий станет публичным")
    print()
    print("🎯 СЛЕДУЮЩИЕ ШАГИ:")
    print("1. 🚂 Разверните на Railway:")
    print("   • https://railway.app/")
    print("   • Подключите GitHub репозиторий")
    print("   • Автоматическое развертывание")
    print()
    print("2. 🌐 Получите публичный URL")
    print("3. 🎉 Ваше приложение в интернете!")
    print()

def main():
    """Главная функция"""
    print("🐙 Руководство по загрузке EduPlat в GitHub")
    print("Версия 1.0")
    print()
    
    # Показываем пошаговые инструкции
    show_github_upload_steps()
    
    # Показываем визуальное руководство
    show_visual_guide()
    
    # Показываем что загружать
    show_what_to_upload()
    
    # Показываем как заполнить commit message
    show_commit_message()
    
    # Открываем GitHub
    open_github_repo()
    
    # Показываем что делать после загрузки
    show_after_upload()
    
    print("\n🎉 ГОТОВО! Следуйте инструкциям выше")
    print("📤 Загрузите файлы в GitHub и разверните на Railway!")

if __name__ == "__main__":
    main()


