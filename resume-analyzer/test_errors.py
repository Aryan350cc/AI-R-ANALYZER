#!/usr/bin/env python
"""Test file to check for errors"""

import sys
import traceback

errors_found = []

# Test 1: All imports
print("=" * 60)
print("TEST 1: Checking All Imports")
print("=" * 60)
try:
    from main import analyze_resume, load_skills_list
    from utils.parser import extract_text
    from utils.preprocess import clean_text
    from utils.skills import extract_skills, load_skills, save_custom_skill
    from models.similarity import compute_similarity
    from utils.ai_suggestions import get_ai_suggestions, get_category_recommendations
    print("✅ All core modules imported successfully\n")
except Exception as e:
    print(f"❌ Import Error: {e}\n")
    traceback.print_exc()
    errors_found.append(f"Import Error: {e}")

# Test 2: AI suggestions function
print("=" * 60)
print("TEST 2: Testing AI Suggestions Function")
print("=" * 60)
try:
    skills = load_skills()
    result = get_ai_suggestions("Python Django REST API Docker SQL database", ["python"], skills)
    print(f"✅ AI suggestions function works: {result['suggestion_count']} suggestions\n")
except Exception as e:
    print(f"❌ AI Suggestions Error: {e}\n")
    traceback.print_exc()
    errors_found.append(f"AI Suggestions Error: {e}")

# Test 3: Category recommendations
print("=" * 60)
print("TEST 3: Testing Category Recommendations")
print("=" * 60)
try:
    categories = get_category_recommendations("Python Django React Docker SQL")
    print(f"✅ Category recommendations works: {len(categories)} categories found\n")
except Exception as e:
    print(f"❌ Category Error: {e}\n")
    traceback.print_exc()
    errors_found.append(f"Category Error: {e}")

# Test 4: Skill loading and saving
print("=" * 60)
print("TEST 4: Testing Skill Management")
print("=" * 60)
try:
    all_skills = load_skills()
    print(f"✅ Total skills loaded: {len(all_skills)}\n")
except Exception as e:
    print(f"❌ Skill Loading Error: {e}\n")
    traceback.print_exc()
    errors_found.append(f"Skill Loading Error: {e}")

# Test 5: Similarity computation
print("=" * 60)
print("TEST 5: Testing Similarity Computation")
print("=" * 60)
try:
    score = compute_similarity("Python Django REST API", "Python Flask SQL Database")
    print(f"✅ Similarity score computed: {score}%\n")
except Exception as e:
    print(f"❌ Similarity Error: {e}\n")
    traceback.print_exc()
    errors_found.append(f"Similarity Error: {e}")

# Summary
print("=" * 60)
print("SUMMARY")
print("=" * 60)
if errors_found:
    print(f"❌ Found {len(errors_found)} errors:")
    for i, error in enumerate(errors_found, 1):
        print(f"  {i}. {error}")
    sys.exit(1)
else:
    print("✅ All tests passed! No errors found.")
    sys.exit(0)
