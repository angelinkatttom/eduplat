#!/usr/bin/env python3
"""
Загрузка EduPlat в GitHub репозиторий
"""

import os
import subprocess
import webbrowser

def show_upload_instructions():
    """Показывает инструкции по загрузке"""
    print("🐙 ЗАГРУЗКА EDUPLAT В GITHUB")
    print("="*50)
    print()
    print("📋 ИНСТРУКЦИИ ПО ЗАГРУЗКЕ:")
    print()
    print("1. 🔑 Настройте аутентификацию GitHub:")
    print("   • Личный токен доступа (рекомендуется)")
    print("   • SSH ключи")
    print("   • GitHub CLI")
    print()
    print("2. 🚀 Выберите способ загрузки:")
    print("   • Через GitHub CLI (gh)")
    print("   • Через Git с токеном")
    print("   • Через веб-интерфейс")
    print()

def setup_github_auth():
    """Настраивает аутентификацию GitHub"""
    print("🔑 НАСТРОЙКА АУТЕНТИФИКАЦИИ GITHUB")
    print("="*40)
    print()
    print("Способ 1: Личный токен доступа (рекомендуется)")
    print("1. Зайдите на https://github.com/settings/tokens")
    print("2. Нажмите 'Generate new token' -> 'Generate new token (classic)'")
    print("3. Выберите права: 'repo' (полный доступ к репозиториям)")
    print("4. Скопируйте токен")
    print("5. Выполните: git config --global credential.helper store")
    print("6. При следующем push введите username и токен")
    print()
    print("Способ 2: GitHub CLI")
    print("1. Установите: brew install gh")
    print("2. Выполните: gh auth login")
    print("3. Следуйте инструкциям")
    print()

def upload_with_token():
    """Загрузка с использованием токена"""
    print("🔑 ЗАГРУЗКА С ТОКЕНОМ")
    print("="*30)
    print()
    print("1. Получите токен на https://github.com/settings/tokens")
    print("2. Выполните команды:")
    print()
    print("git config --global credential.helper store")
    print("git push -u origin main")
    print()
    print("3. При запросе введите:")
    print("   Username: angelinchiktttom")
    print("   Password: [ваш токен]")
    print()

def upload_with_github_cli():
    """Загрузка с GitHub CLI"""
    print("🚀 ЗАГРУЗКА С GITHUB CLI")
    print("="*30)
    print()
    print("1. Установите GitHub CLI:")
    print("   brew install gh")
    print()
    print("2. Авторизуйтесь:")
    print("   gh auth login")
    print()
    print("3. Загрузите код:")
    print("   gh repo create angelinchiktttom/virtuoso --source=. --public --push")
    print()

def upload_manually():
    """Ручная загрузка через веб-интерфейс"""
    print("🌐 РУЧНАЯ ЗАГРУЗКА")
    print("="*20)
    print()
    print("1. Откройте https://github.com/angelinchiktttom/virtuoso")
    print("2. Нажмите 'uploading an existing file'")
    print("3. Перетащите все файлы проекта")
    print("4. Добавьте commit message: 'Initial commit: EduPlat project'")
    print("5. Нажмите 'Commit changes'")
    print()

def show_ready_commands():
    """Показывает готовые команды"""
    print("\n🔧 ГОТОВЫЕ КОМАНДЫ:")
    print("="*30)
    print()
    print("# Проверить статус")
    print("git status")
    print()
    print("# Загрузить код")
    print("git push -u origin main")
    print()
    print("# Если ошибка аутентификации:")
    print("git config --global credential.helper store")
    print("git push -u origin main")
    print()

def main():
    """Главная функция"""
    print("🐙 Загрузка EduPlat в GitHub репозиторий")
    print("Репозиторий: https://github.com/angelinchiktttom/virtuoso")
    print()
    
    # Показываем инструкции
    show_upload_instructions()
    
    # Настраиваем аутентификацию
    setup_github_auth()
    
    # Показываем способы загрузки
    print("\n🚀 СПОСОБЫ ЗАГРУЗКИ:")
    print("="*30)
    print()
    print("1. 🔑 С токеном (рекомендуется)")
    upload_with_token()
    print()
    print("2. 🚀 С GitHub CLI")
    upload_with_github_cli()
    print()
    print("3. 🌐 Ручная загрузка")
    upload_manually()
    
    # Показываем готовые команды
    show_ready_commands()
    
    print("\n🎯 СЛЕДУЮЩИЕ ШАГИ:")
    print("1. Настройте аутентификацию")
    print("2. Загрузите код")
    print("3. Разверните на Railway/Heroku")
    print("4. Получите публичный URL")

if __name__ == "__main__":
    main()


