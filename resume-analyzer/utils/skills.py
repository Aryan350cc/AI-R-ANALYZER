"""
Skill extraction logic
"""
import os


def load_skills(skills_file=None):
    """
    Load predefined skills list from file
    
    Args:
        skills_file: Path to skills file (optional)
        
    Returns:
        list: List of skills
    """
    if skills_file is None:
        skills_file = os.path.join(os.path.dirname(__file__), '..', 'data', 'skills_list.txt')
    
    try:
        with open(skills_file, 'r') as f:
            skills = [line.strip().lower() for line in f if line.strip()]
        return skills
    except FileNotFoundError:
        print(f"Skills file not found: {skills_file}")
        return []


def extract_skills(text, skills_list=None):
    """
    Extract skills from text by matching against skills list
    
    Args:
        text: Cleaned text
        skills_list: List of skills to match (optional, loads default if None)
        
    Returns:
        list: Found skills (deduplicated)
    """
    if skills_list is None:
        skills_list = load_skills()
    
    text_lower = text.lower()
    found_skills = []
    
    for skill in skills_list:
        if skill.lower() in text_lower:
            found_skills.append(skill)
    
    # Remove duplicates while preserving order
    return list(dict.fromkeys(found_skills))


# Legacy class interface for backward compatibility
class SkillExtractor:
    """Extract skills from text"""
    
    def __init__(self, skills_file=None):
        """Initialize skill extractor"""
        self.skills_list = load_skills(skills_file)
    
    def extract(self, text):
        """Extract skills from text"""
        return extract_skills(text, self.skills_list)
    
    def add_skill(self, skill):
        """Add a skill to the list"""
        if skill.lower() not in self.skills_list:
            self.skills_list.append(skill.lower())


def save_custom_skill(skill, skills_file=None):
    """
    Add a custom skill to the skills database file
    
    Args:
        skill: Skill name to add
        skills_file: Path to skills file (optional)
        
    Returns:
        bool: True if successful, False otherwise
    """
    if skills_file is None:
        skills_file = os.path.join(os.path.dirname(__file__), '..', 'data', 'skills_list.txt')
    
    try:
        # Normalize skill
        skill_lower = skill.lower().strip()
        
        if not skill_lower:
            return False
        
        # Load existing skills
        current_skills = load_skills(skills_file)
        
        # Check if skill already exists
        if skill_lower in current_skills:
            return False
        
        # Append new skill
        with open(skills_file, 'a') as f:
            f.write(f"\n{skill_lower}")
        
        return True
        
    except Exception as e:
        print(f"Error saving custom skill: {e}")
        return False
