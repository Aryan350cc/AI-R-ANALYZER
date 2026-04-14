#!/usr/bin/env python
"""Check for 8 errors in app.py"""

import re

with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()
    lines = content.split('\n')

print("="*70)
print("SCANNING FOR ERRORS IN app.py")
print("="*70)

errors = []

# Error 1: Check for st.session_state initialization in loops
pattern = r"for .+ in.*session_state"
if re.search(pattern, content):
    print("\n[1] FOUND: Iterating over session_state in loop (may cause issues)")
    errors.append("Session state iteration in loop")

# Error 2: Check for missing pandas import
if "pd.DataFrame" in content and "import pandas" not in content:
    print("\n[2] FOUND: Using pandas but not imported at top of file")
    errors.append("Missing pandas import")
    for i, line in enumerate(lines, 1):
        if "pd.DataFrame" in line:
            print(f"    Line {i}: {line.strip()}")

# Error 3: Check for calling functions before definition
if "get_ai_suggestions" in content:
    gi_pos = content.find("get_ai_suggestions(jd_text")
    gi_import = content.find("from utils.ai_suggestions import")
    if gi_import == -1:
        print("\n[3] FOUND: Using get_ai_suggestions but may not be imported")
        errors.append("get_ai_suggestions not imported")

# Error 4: Check for undefined variables in string formatting
undefined_vars = []
for i, line in enumerate(lines, 1):
    if "match_percentage" in line and "match_percentage =" not in line:
        if i > 280 and i < 295:  # Tab 5 area
            print(f"\n[4] WARNING: match_percentage used in Tab 5 but defined in Tab 3 (line {i})")
            errors.append("Variable scope issue: match_percentage in Tab 5")
            break

# Error 5: Check for result dict access without defaults
result_accesses = []
for i, line in enumerate(lines, 1):
    if "result['" in line and ".get(" not in line:
        if "Tab 5" not in "".join(lines[max(0, i-20):i]):
            result_accesses.append((i, line.strip()))

if result_accesses:
    print(f"\n[5] FOUND: {len(result_accesses)} instances of unsafe result dict access")
    for line_num, line_text in result_accesses[:3]:
        print(f"    Line {line_num}: {line_text[:80]}")
    errors.append(f"Unsafe result dict access ({len(result_accesses)} places)")

# Error 6: Check for ai_suggestions access without .get()
ai_sugg_accesses = []
for i, line in enumerate(lines, 1):
    if "ai_suggestions['" in line and ".get(" not in line:
        ai_sugg_accesses.append((i, line.strip()))

if ai_sugg_accesses:
    print(f"\n[6] FOUND: {len(ai_sugg_accesses)} instances of unsafe ai_suggestions access")
    for line_num, line_text in ai_sugg_accesses[:3]:
        print(f"    Line {line_num}: {line_text[:80]}")
    errors.append(f"Unsafe ai_suggestions dict access ({len(ai_sugg_accesses)} places)")

# Error 7: Check for potential None comparisons
for i, line in enumerate(lines, 1):
    if "if " in line and " None" in line and "is" not in line:
        print(f"\n[7] WARNING: Potential None comparison issue at line {i}")
        print(f"    {line.strip()}")
        errors.append("Comparison with None (should use 'is')")
        break

# Error 8: Check for list operations on potentially None values
for i, line in enumerate(lines, 1):
    if ".append(" in line or ".remove(" in line:
        if "st.session_state" in line:
            # Check if we're guarding against None
            if i > 0 and "if 'skills_to_add'" not in lines[i-2]:
                print(f"\n[8] FOUND: Potential list operation on None value at line {i}")
                print(f"    {line.strip()}")
                errors.append("Potential list operation on None")
                break

# Additional checks
print("\n" + "="*70)
print(f"FOUND {len(errors)} ERROR CATEGORIES")
print("="*70)
for i, err in enumerate(errors, 1):
    print(f"{i}. {err}")

print("\n" + "="*70)
print("RECOMMENDATIONS:")
print("="*70)
print("1. Ensure pandas is imported at the top if using pd.DataFrame")
print("2. Use .get() for all dictionary accesses with safe defaults")
print("3. Avoid iterating modifications of session_state")
print("4. Use proper variable scope - define variables before use")
print("5. Use 'is None' not '== None' for None comparisons")
print("6. Guard list operations with existence checks")
