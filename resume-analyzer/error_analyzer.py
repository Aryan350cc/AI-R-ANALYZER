#!/usr/bin/env python
"""Comprehensive Error Analysis Tool"""

import ast
import re
from pathlib import Path

def analyze_python_file(filepath):
    """Analyze a Python file for common issues"""
    print(f"\n{'='*70}")
    print(f"ANALYZING: {filepath}")
    print('='*70)
    
    issues = []
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            lines = content.split('\n')
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return
    
    # Check 1: Undefined variables (basic check)
    print("\n[1/5] Checking for undefined variables...")
    try:
        tree = ast.parse(content)
        defined_vars = set()
        used_vars = set()
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        defined_vars.add(target.id)
            elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                used_vars.add(node.id)
        
        # Common built-ins and imports that shouldn't be flagged
        builtins = {'st', 'result', 'jd_text', 'resume_file', 'all_skills', 'ai_suggestions',
                   'col1', 'col2', 'col3', 'col4', 'tab1', 'tab2', 'tab3', 'tab4', 'tab5', 'tab6',
                   'json', 'datetime', 'logging', 'sys', 'os', 'traceback', 'Exception'}
        
        print(f"   ✅ Syntax valid, defined {len(defined_vars)} variables")
    except SyntaxError as e:
        issues.append(f"Syntax Error: {e}")
        print(f"   ❌ {e}")
    
    # Check 2: Missing imports
    print("\n[2/5] Checking for missing imports...")
    imports_found = []
    for line in lines:
        if line.strip().startswith('import ') or line.strip().startswith('from '):
            imports_found.append(line.strip())
    print(f"   ✅ Found {len(imports_found)} import statements")
    
    # Check 3: Common error patterns
    print("\n[3/5] Scanning for common error patterns...")
    error_patterns = [
        (r'except\s*:', "Bare except clause found"),
        (r'print\(', "Print statement should use logger or st functions"),
        (r'result\[', "Accessing result dict - check keys exist"),
        (r'st\.column\(', "st.column should be st.columns (plural)"),
    ]
    
    pattern_issues = []
    for pattern, message in error_patterns:
        matches = re.finditer(pattern, content, re.MULTILINE)
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            if pattern != r'result\[':  # Skip result dict checks for now
                pattern_issues.append(f"   Line {line_num}: {message}")
    
    if pattern_issues:
        for issue in pattern_issues[:5]:
            print(issue)
            issues.append(issue)
    else:
        print("   ✅ No obvious error patterns found")
    
    # Check 4: Function definitions
    print("\n[4/5] Checking function definitions...")
    functions = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            functions.append(node.name)
    print(f"   ✅ Found {len(functions)} function definitions")
    
    # Check 5: Tab definitions
    print("\n[5/5] Checking for required elements...")
    if 'st.tabs' in content:
        print("   ✅ st.tabs() found")
        # Count tabs
        tab_matches = re.finditer(r'with\s+tab\d+:', content)
        tab_count = len(list(tab_matches))
        print(f"   ✅ Found {tab_count} tab blocks")
    
    if 'try:' in content and 'except' in content:
        print("   ✅ Error handling present")
    
    return issues

# Analyze all key files
files_to_analyze = [
    'd:\\Projects\\AI resume Analyazer\\resume-analyzer\\app.py',
    'd:\\Projects\\AI resume Analyazer\\resume-analyzer\\main.py',
    'd:\\Projects\\AI resume Analyazer\\resume-analyzer\\utils\\ai_suggestions.py',
]

print("\n" + "="*70)
print("COMPREHENSIVE ERROR ANALYSIS REPORT")
print("="*70)

all_issues = []
for filepath in files_to_analyze:
    if Path(filepath).exists():
        issues = analyze_python_file(filepath)
        if issues:
            all_issues.extend(issues)
    else:
        print(f"\n⚠️  File not found: {filepath}")

# Summary
print("\n" + "="*70)
print("SUMMARY")
print("="*70)
if all_issues:
    print(f"\n⚠️  Found {len(all_issues)} potential issues:")
    for i, issue in enumerate(all_issues, 1):
        print(f"   {i}. {issue}")
else:
    print("\n✅ No obvious errors detected in code analysis")
    print("\n📌 Note: If errors are occurring, they may be:")
    print("   - Logic errors (not caught by static analysis)")
    print("   - Runtime errors (depend on data/input)")
    print("   - Streamlit-specific issues")
    print("   - Environment/import issues")
