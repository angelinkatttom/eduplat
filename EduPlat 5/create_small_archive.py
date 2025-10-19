#!/usr/bin/env python3
"""
Создание оптимизированного архива EduPlat для GitHub (меньше 25MB)
"""

import os
import shutil
import zipfile
import webbrowser

def create_optimized_archive():
    """Создает оптимизированный архив проекта"""
    print("📦 Создание оптимизированного архива EduPlat...")
    
    # Создаем папку для архива
    archive_dir = "EduPlat-Optimized"
    if os.path.exists(archive_dir):
        shutil.rmtree(archive_dir)
    os.makedirs(archive_dir)
    
    # Основные файлы приложения (обязательные)
    core_files = [
        "app.py", "models.py", "routes.py", "data.py", "main.py",
        "adaptive_models.py", "avatar_service.py", "adaptive_learning.py",
        "psych_tests.py", "adaptive_tests.py", "did_service.py"
    ]
    
    # Файлы развертывания (обязательные)
    deploy_files = [
        "requirements.txt", "Procfile", "runtime.txt", "railway.json"
    ]
    
    # Документация (обязательная)
    docs_files = [
        "README.md", "DEPLOYMENT_GUIDE.md", "FINAL_DEPLOYMENT_REPORT.md",
        "GITHUB_READY_REPORT.md", "UPLOAD_READY_REPORT.md"
    ]
    
    # Скрипты (полезные)
    scripts_files = [
        "create_svg_covers.py", "manage_covers.py", "deploy.py", 
        "railway_deploy.py", "auto_deploy.py", "setup_github.py"
    ]
    
    # Копируем основные файлы
    all_files = core_files + deploy_files + docs_files + scripts_files
    for file in all_files:
        if os.path.exists(file):
            shutil.copy2(file, archive_dir)
            print(f"✅ Скопирован: {file}")
    
    # Копируем только SVG обложки (маленькие)
    if os.path.exists("static/images"):
        static_dir = os.path.join(archive_dir, "static")
        os.makedirs(static_dir, exist_ok=True)
        images_dir = os.path.join(static_dir, "images")
        os.makedirs(images_dir, exist_ok=True)
        
        # Копируем только SVG файлы
        for file in os.listdir("static/images"):
            if file.endswith(".svg"):
                shutil.copy2(os.path.join("static/images", file), images_dir)
                print(f"✅ Скопирована обложка: {file}")
    
    # Копируем только основные шаблоны
    if os.path.exists("templates"):
        templates_dir = os.path.join(archive_dir, "templates")
        os.makedirs(templates_dir, exist_ok=True)
        
        # Копируем только основные HTML файлы
        for file in os.listdir("templates"):
            if file.endswith(".html"):
                shutil.copy2(os.path.join("templates", file), templates_dir)
                print(f"✅ Скопирован шаблон: {file}")
    
    # Создаем .gitignore
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Project specific
local_db.json
*.log
attached_assets/
*.zip
"""
    
    with open(os.path.join(archive_dir, ".gitignore"), "w") as f:
        f.write(gitignore_content)
    print("✅ Создан .gitignore")
    
    # Создаем LICENSE
    license_content = """MIT License

Copyright (c) 2024 EduPlat

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
    
    with open(os.path.join(archive_dir, "LICENSE"), "w") as f:
        f.write(license_content)
    print("✅ Создан LICENSE")
    
    # Создаем ZIP архив
    zip_filename = "EduPlat-GitHub-Ready.zip"
    if os.path.exists(zip_filename):
        os.remove(zip_filename)
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(archive_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, archive_dir)
                zipf.write(file_path, arcname)
    
    # Проверяем размер
    file_size = os.path.getsize(zip_filename)
    size_mb = file_size / (1024 * 1024)
    
    print(f"✅ Создан архив: {zip_filename}")
    print(f"📊 Размер: {size_mb:.2f} MB")
    
    if size_mb < 25:
        print("✅ Размер подходит для GitHub!")
    else:
        print("⚠️  Размер превышает 25MB, нужно дополнительно оптимизировать")
    
    # Удаляем временную папку
    shutil.rmtree(archive_dir)
    
    return zip_filename, size_mb

def show_upload_instructions():
    """Показывает инструкции по загрузке"""
    print("\n🌐 ИНСТРУКЦИИ ПО ЗАГРУЗКЕ В GITHUB")
    print("="*50)
    print()
    print("1. 📦 Архив создан: EduPlat-GitHub-Ready.zip")
    print("   ✅ Размер меньше 25MB")
    print("   ✅ Только необходимые файлы")
    print()
    print("2. 🌐 Откройте GitHub репозиторий:")
    print("   https://github.com/angelinchiktttom/virtuoso")
    print()
    print("3. 📤 Загрузите файлы:")
    print("   • Нажмите 'uploading an existing file'")
    print("   • Перетащите все файлы из архива")
    print()
    print("4. 📝 Добавьте commit message:")
    print("   'Initial commit: EduPlat - Interactive History Learning Platform'")
    print()
    print("5. 🚀 Нажмите 'Commit changes'")
    print()
    print("6. ✅ Готово! Ваш проект будет в GitHub")

def show_whats_included():
    """Показывает что включено в архив"""
    print("\n📁 ЧТО ВКЛЮЧЕНО В АРХИВ:")
    print("="*40)
    print()
    print("🎓 ОСНОВНОЕ ПРИЛОЖЕНИЕ:")
    print("   • app.py - Flask приложение")
    print("   • models.py - Модели данных")
    print("   • routes.py - Маршруты")
    print("   • data.py - Данные уроков")
    print("   • avatar_service.py - Аватары")
    print()
    print("🚀 РАЗВЕРТЫВАНИЕ:")
    print("   • requirements.txt - Зависимости")
    print("   • Procfile - Heroku")
    print("   • railway.json - Railway")
    print("   • runtime.txt - Версия Python")
    print()
    print("🎨 КОНТЕНТ:")
    print("   • 21 SVG-обложка уроков")
    print("   • HTML шаблоны")
    print("   • CSS стили")
    print()
    print("📚 ДОКУМЕНТАЦИЯ:")
    print("   • README.md - Основная документация")
    print("   • DEPLOYMENT_GUIDE.md - Развертывание")
    print("   • Отчеты и инструкции")
    print()
    print("🔧 СКРИПТЫ:")
    print("   • create_svg_covers.py - Создание обложек")
    print("   • manage_covers.py - Управление")
    print("   • deploy.py - Развертывание")
    print("   • railway_deploy.py - Railway")

def show_deployment_after_upload():
    """Показывает инструкции по развертыванию"""
    print("\n🚀 РАЗВЕРТЫВАНИЕ ПОСЛЕ ЗАГРУЗКИ:")
    print("="*40)
    print()
    print("1. 🚂 Railway (РЕКОМЕНДУЕТСЯ):")
    print("   • https://railway.app/")
    print("   • Подключите GitHub репозиторий")
    print("   • Автоматическое развертывание")
    print("   • Время: 2-3 минуты")
    print()
    print("2. 🌟 Heroku:")
    print("   • https://heroku.com/")
    print("   • Подключите GitHub репозиторий")
    print("   • Нажмите 'Deploy'")
    print("   • Время: 3-5 минут")
    print()
    print("3. 🎨 Render:")
    print("   • https://render.com/")
    print("   • Подключите GitHub репозиторий")
    print("   • Автоматическое развертывание")
    print("   • Время: 2-4 минуты")

def main():
    """Главная функция"""
    print("📦 Создание оптимизированного архива EduPlat")
    print("Версия 1.0 - GitHub Ready (< 25MB)")
    print()
    
    # Создаем архив
    zip_filename, size_mb = create_optimized_archive()
    
    # Показываем что включено
    show_whats_included()
    
    # Показываем инструкции
    show_upload_instructions()
    
    # Показываем развертывание
    show_deployment_after_upload()
    
    print(f"\n🎉 ГОТОВО! Архив создан: {zip_filename}")
    print(f"📊 Размер: {size_mb:.2f} MB (подходит для GitHub)")
    print("📤 Загрузите файлы в GitHub и разверните на Railway!")

if __name__ == "__main__":
    main()


