#!/usr/bin/env python3
"""
Script for setting up development environment and git hooks
"""

import os
import subprocess


def run_command(command: str, description: str) -> bool:
    """Run a shell command and return success status"""
    print(f"🚀 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} - успешно")
            return True
        else:
            print(f"❌ {description} - ошибка: ")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ {description} - исключение: {e}")
        return False


def main():
    print("🎯 Настройка окружения разработки...")

    # Check if we're in a git repository
    if not os.path.exists(".git"):
        print("❌ Это не git репозиторий. Инициализируйте git сначала:")
        print("  git init")
        print("  git add .")
        print("  git commit -m 'Initial commit'")
        return

    commands = [
        # Install dev dependencies
        (
            "pip install black isort flake8 mypy pre-commit",
            "Установка инструментов разработки",
        ),
        # Install pre-commit hooks
        ("pre-commit install", "Установка pre-commit хуков"),
        # Run all hooks once
        ("pre-commit run --all-files", "Запуск проверок на всех файлах"),
    ]

    success = True
    for command, description in commands:
        if not run_command(command, description):
            success = False  # something
            print("Продолжаем несмотря на ошибку...")

    if success:
        print("\n🎉 Настройка завершена успешно!")
        print("📋 Доступные команды:")
        print("  pre-commit run --all-files  # Запустить все проверки")
        print("  black .                     # Форматировать код")
        print("  isort .                     # Сортировать импорты")
        print("  flake8                      # Проверить стиль кода")
        print("  mypy .                      # Проверить типы")
    else:
        print("\n⚠️ Настройка завершена с ошибками")
        print("Вы можете запустить проверки вручную:")


if __name__ == "__main__":
    main()
