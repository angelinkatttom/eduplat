#!/usr/bin/env python3
"""
Экспорт опросников с сайта EduPlat
Выгружает все психологические тесты в текстовом формате
"""

import json
from psych_tests import PSYCHOLOGICAL_TESTS
from adaptive_tests import (
    TEACHING_STYLE_TEST, 
    VARK_TEST, 
    ATTENTION_TEST,
    PERSONALITY_DIMENSIONS_TEST,
    MOTIVATION_TEST,
    LOCUS_CONTROL_TEST,
    EMOTIONAL_ENERGY_TEST,
    COGNITIVE_ABILITIES_TEST,
    SMESHARIKI_TEST,
    TEMPERAMENT_TEST
)

def export_psych_tests():
    """Экспорт психологических тестов"""
    print("🧠 ПСИХОЛОГИЧЕСКИЕ ТЕСТЫ")
    print("="*50)
    print()
    
    for test_id, test_data in PSYCHOLOGICAL_TESTS.items():
        print(f"📋 {test_data['title']}")
        print(f"📝 {test_data['description']}")
        print()
        
        for i, question in enumerate(test_data['questions'], 1):
            print(f"❓ Вопрос {i}: {question['question']}")
            print("Варианты ответов:")
            for j, answer in enumerate(question['answers'], 1):
                print(f"   {j}. {answer['text']}")
            print()
        print("-" * 50)
        print()

def export_adaptive_tests():
    """Экспорт адаптивных тестов"""
    print("🎯 АДАПТИВНЫЕ ТЕСТЫ")
    print("="*50)
    print()
    
    tests = [
        ("teaching_style", TEACHING_STYLE_TEST),
        ("vark_learning", VARK_TEST),
        ("attention", ATTENTION_TEST),
        ("personality", PERSONALITY_DIMENSIONS_TEST),
        ("motivation", MOTIVATION_TEST),
        ("locus_control", LOCUS_CONTROL_TEST),
        ("emotional_energy", EMOTIONAL_ENERGY_TEST),
        ("cognitive_abilities", COGNITIVE_ABILITIES_TEST),
        ("smeshariki", SMESHARIKI_TEST),
        ("temperament", TEMPERAMENT_TEST)
    ]
    
    for test_id, test_data in tests:
        print(f"📋 {test_data['title']}")
        print(f"📝 {test_data['description']}")
        print(f"⏱️ Время: {test_data.get('duration', 'Не указано')}")
        print(f"🔬 Научная основа: {test_data.get('scientific_basis', 'Не указано')}")
        print()
        
        for i, question in enumerate(test_data['questions'], 1):
            print(f"❓ Вопрос {i}: {question['question']}")
            print("Варианты ответов:")
            for j, answer in enumerate(question['answers'], 1):
                print(f"   {j}. {answer['text']}")
            print()
        print("-" * 50)
        print()

def export_to_file():
    """Экспорт в файл"""
    output = []
    
    # Психологические тесты
    output.append("🧠 ПСИХОЛОГИЧЕСКИЕ ТЕСТЫ")
    output.append("="*50)
    output.append("")
    
    for test_id, test_data in PSYCHOLOGICAL_TESTS.items():
        output.append(f"📋 {test_data['title']}")
        output.append(f"📝 {test_data['description']}")
        output.append("")
        
        for i, question in enumerate(test_data['questions'], 1):
            output.append(f"❓ Вопрос {i}: {question['question']}")
            output.append("Варианты ответов:")
            for j, answer in enumerate(question['answers'], 1):
                output.append(f"   {j}. {answer['text']}")
            output.append("")
        output.append("-" * 50)
        output.append("")
    
    # Адаптивные тесты
    output.append("🎯 АДАПТИВНЫЕ ТЕСТЫ")
    output.append("="*50)
    output.append("")
    
    tests = [
        ("teaching_style", TEACHING_STYLE_TEST),
        ("vark_learning", VARK_TEST),
        ("attention", ATTENTION_TEST),
        ("personality", PERSONALITY_DIMENSIONS_TEST),
        ("motivation", MOTIVATION_TEST),
        ("locus_control", LOCUS_CONTROL_TEST),
        ("emotional_energy", EMOTIONAL_ENERGY_TEST),
        ("cognitive_abilities", COGNITIVE_ABILITIES_TEST),
        ("smeshariki", SMESHARIKI_TEST),
        ("temperament", TEMPERAMENT_TEST)
    ]
    
    for test_id, test_data in tests:
        output.append(f"📋 {test_data['title']}")
        output.append(f"📝 {test_data['description']}")
        output.append(f"⏱️ Время: {test_data.get('duration', 'Не указано')}")
        output.append(f"🔬 Научная основа: {test_data.get('scientific_basis', 'Не указано')}")
        output.append("")
        
        for i, question in enumerate(test_data['questions'], 1):
            output.append(f"❓ Вопрос {i}: {question['question']}")
            output.append("Варианты ответов:")
            for j, answer in enumerate(question['answers'], 1):
                output.append(f"   {j}. {answer['text']}")
            output.append("")
        output.append("-" * 50)
        output.append("")
    
    # Сохраняем в файл
    with open("EduPlat_Questionnaires.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(output))
    
    print("✅ Опросники экспортированы в файл: EduPlat_Questionnaires.txt")

def main():
    """Главная функция"""
    print("📋 ЭКСПОРТ ОПРОСНИКОВ EDUPLAT")
    print("Версия 1.0")
    print()
    
    # Экспорт в консоль
    export_psych_tests()
    export_adaptive_tests()
    
    # Экспорт в файл
    export_to_file()
    
    print("🎉 ГОТОВО! Все опросники экспортированы")
    print("📁 Файл: EduPlat_Questionnaires.txt")

if __name__ == "__main__":
    main()
