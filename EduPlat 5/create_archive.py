#!/usr/bin/env python3
"""
Создание архива EduPlat для загрузки в GitHub
"""

import os
import shutil
import zipfile
import webbrowser

def create_project_archive():
    """Создает архив проекта"""
    print("📦 Создание архива EduPlat...")
    
    # Создаем папку для архива
    archive_dir = "EduPlat-Archive"
    if os.path.exists(archive_dir):
        shutil.rmtree(archive_dir)
    os.makedirs(archive_dir)
    
    # Копируем все файлы проекта
    files_to_copy = [
        "app.py", "models.py", "routes.py", "data.py", "main.py",
        "adaptive_models.py", "avatar_service.py", "adaptive_learning.py",
        "psych_tests.py", "adaptive_tests.py", "did_service.py",
        "requirements.txt", "Procfile", "runtime.txt", "railway.json",
        "README.md", "DEPLOYMENT_GUIDE.md", "FINAL_DEPLOYMENT_REPORT.md",
        "GITHUB_READY_REPORT.md", "AUTO_GENERATION_REPORT.md",
        "COLORFUL_COVERS_REPORT.md", "LESSON_COVERS_REPORT.md",
        "AVATAR_GENERATION_GUIDE.md", "ADAPTIVE_SYSTEM_DOCUMENTATION.md"
    ]
    
    # Копируем основные файлы
    for file in files_to_copy:
        if os.path.exists(file):
            shutil.copy2(file, archive_dir)
            print(f"✅ Скопирован: {file}")
    
    # Копируем папки
    folders_to_copy = ["static", "templates", "attached_assets"]
    for folder in folders_to_copy:
        if os.path.exists(folder):
            shutil.copytree(folder, os.path.join(archive_dir, folder))
            print(f"✅ Скопирована папка: {folder}")
    
    # Копируем скрипты
    scripts = [
        "create_svg_covers.py", "auto_generate_images.py", "generate_images_with_perplexity.py",
        "generate_images_alternative.py", "create_lesson_covers.py", "generate_colorful_covers.py",
        "manage_covers.py", "quick_generate.py", "deploy.py", "auto_deploy.py",
        "railway_deploy.py", "quick_deploy.py", "setup_github.py", "create_github_repo.py",
        "quick_github_deploy.py", "upload_to_github.py", "create_archive.py"
    ]
    
    for script in scripts:
        if os.path.exists(script):
            shutil.copy2(script, archive_dir)
            print(f"✅ Скопирован скрипт: {script}")
    
    # Создаем ZIP архив
    zip_filename = "EduPlat-Complete-Project.zip"
    if os.path.exists(zip_filename):
        os.remove(zip_filename)
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(archive_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, archive_dir)
                zipf.write(file_path, arcname)
    
    print(f"✅ Создан архив: {zip_filename}")
    
    # Удаляем временную папку
    shutil.rmtree(archive_dir)
    
    return zip_filename

def show_upload_instructions():
    """Показывает инструкции по загрузке"""
    print("\n🌐 ИНСТРУКЦИИ ПО ЗАГРУЗКЕ В GITHUB")
    print("="*50)
    print()
    print("1. 📦 Архив создан: EduPlat-Complete-Project.zip")
    print()
    print("2. 🌐 Откройте GitHub репозиторий:")
    print("   https://github.com/angelinchiktttom/virtuoso")
    print()
    print("3. 📤 Загрузите файлы:")
    print("   • Нажмите 'uploading an existing file'")
    print("   • Перетащите все файлы из архива")
    print("   • Или загрузите ZIP и распакуйте")
    print()
    print("4. 📝 Добавьте commit message:")
    print("   'Initial commit: EduPlat - Interactive History Learning Platform'")
    print()
    print("5. 🚀 Нажмите 'Commit changes'")
    print()
    print("6. ✅ Готово! Ваш проект будет в GitHub")

def open_github_repo():
    """Открывает GitHub репозиторий"""
    print("\n🌐 Открытие GitHub репозитория...")
    webbrowser.open("https://github.com/angelinchiktttom/virtuoso")
    print("✅ GitHub репозиторий открыт в браузере")

def show_deployment_after_upload():
    """Показывает инструкции по развертыванию после загрузки"""
    print("\n🚀 РАЗВЕРТЫВАНИЕ ПОСЛЕ ЗАГРУЗКИ")
    print("="*40)
    print()
    print("После загрузки в GitHub:")
    print()
    print("1. 🚂 Railway (рекомендуется):")
    print("   • https://railway.app/")
    print("   • Подключите GitHub репозиторий")
    print("   • Автоматическое развертывание")
    print()
    print("2. 🌟 Heroku:")
    print("   • https://heroku.com/")
    print("   • Подключите GitHub репозиторий")
    print("   • Нажмите 'Deploy'")
    print()
    print("3. 🎨 Render:")
    print("   • https://render.com/")
    print("   • Подключите GitHub репозиторий")
    print("   • Автоматическое развертывание")
    print()

def main():
    """Главная функция"""
    print("📦 Создание архива EduPlat для GitHub")
    print("Версия 1.0")
    print()
    
    # Создаем архив
    zip_filename = create_project_archive()
    
    # Показываем инструкции
    show_upload_instructions()
    
    # Открываем GitHub
    open_github_repo()
    
    # Показываем развертывание
    show_deployment_after_upload()
    
    print(f"\n🎉 ГОТОВО! Архив создан: {zip_filename}")
    print("📤 Загрузите файлы в GitHub и разверните на Railway!")

if __name__ == "__main__":
    main()


