"""
AI-powered skill suggestions and recommendations
"""
import logging
from typing import List, Dict, Set, Any

logger = logging.getLogger(__name__)

# Common skill patterns and their related skills
SKILL_CATEGORIES = {
    "frontend": ["react", "vue", "angular", "svelte", "tailwind", "bootstrap", "html", "css", "javascript", "typescript", "jquery", "webpack"],
    "backend": ["python", "java", "nodejs", "express", "django", "flask", "fastapi", "spring boot", "asp.net", "ruby", "php"],
    "fullstack": ["react", "nodejs", "express", "mongodb", "python", "django", "postgresql", "docker"],
    "devops": ["docker", "kubernetes", "jenkins", "gitlab ci", "terraform", "ansible", "aws", "gcp", "azure"],
    "data_science": ["python", "pandas", "numpy", "tensorflow", "scikit-learn", "jupyter", "sql", "matplotlib", "seaborn"],
    "ml": ["tensorflow", "pytorch", "scikit-learn", "keras", "nlp", "computer vision", "deep learning", "neural networks"],
    "cloud": ["aws", "azure", "gcp", "docker", "kubernetes", "lambda", "serverless", "terraform"],
    "mobile": ["react native", "swift", "kotlin", "java", "flutter", "typescript", "javascript"],
    "qa": ["selenium", "cypress", "jest", "pytest", "junit", "e2e testing", "unit testing", "test automation"],
    "security": ["oauth", "jwt", "ssl", "tls", "penetration testing", "security audit", "owasp", "encryption"],
    "database": ["sql", "mongodb", "postgresql", "mysql", "redis", "elasticsearch", "cassandra", "snowflake"],
}

# Keywords that indicate job types
JOB_KEYWORDS = {
    "senior": ["leadership", "mentoring", "architecture"],
    "lead": ["leadership", "team management", "agile", "scrum"],
    "architect": ["system design", "architecture", "microservices"],
    "devops": ["ci/cd", "infrastructure", "monitoring", "logging"],
    "qa": ["testing", "automation", "bug tracking"],
    "data": ["sql", "data analysis", "data visualization"],
    "ml": ["machine learning", "tensorflow", "pytorch"],
    "frontend": ["css", "ui", "ux design"],
    "backend": ["api", "database", "rest"],
}


def get_ai_suggestions(jd_text: str, current_skills: List[str], all_available_skills: List[str]) -> Dict:
    """
    Generate AI suggestions based on job description
    
    Args:
        jd_text: Job description text
        current_skills: Skills already found in resume
        all_available_skills: All available skills in database
        
    Returns:
        dict: Suggestions with commonly missing skills and recommended additions
    """
    try:
        jd_lower = jd_text.lower()
        current_skills_set = set(s.lower() for s in current_skills)
        available_skills_set = set(s.lower() for s in all_available_skills)
        
        # Find which categories are mentioned
        mentioned_categories = []
        for category, skills in SKILL_CATEGORIES.items():
            if any(skill in jd_lower for skill in skills):
                mentioned_categories.append(category)
        
        # Get suggested skills from mentioned categories
        suggested_skills = set()
        for category in mentioned_categories:
            category_skills = SKILL_CATEGORIES[category]
            for skill in category_skills:
                if skill not in current_skills_set and skill in available_skills_set:
                    suggested_skills.add(skill)
        
        # Find common missing skills
        commonly_needed = []
        for skill in ["git", "sql", "rest api", "linux", "agile", "docker", "ci/cd"]:
            if skill not in current_skills_set and skill in available_skills_set:
                commonly_needed.append(skill)
        
        # Detect job level and recommend accordingly
        job_level_skills = []
        for level, skills in JOB_KEYWORDS.items():
            if level in jd_lower:
                for skill in skills:
                    if skill not in current_skills_set and skill in available_skills_set:
                        job_level_skills.append(skill)
        
        result = {
            "suggested_skills": sorted(list(suggested_skills))[:10],  # Top 10
            "commonly_needed": commonly_needed,
            "job_level_skills": job_level_skills,
            "all_suggestions": sorted(list(set(
                list(suggested_skills) + commonly_needed + job_level_skills
            )))[:15],  # Top 15 total
            "categories_detected": mentioned_categories,
            "suggestion_count": len(set(list(suggested_skills) + commonly_needed + job_level_skills))
        }
        
        logger.info(f"Generated {result['suggestion_count']} AI suggestions")
        return result
        
    except Exception as e:
        logger.error(f"Error generating suggestions: {str(e)}")
        return {
            "suggested_skills": [],
            "commonly_needed": [],
            "job_level_skills": [],
            "all_suggestions": [],
            "categories_detected": [],
            "suggestion_count": 0
        }


def get_category_recommendations(jd_text: str) -> List[Dict[str, Any]]:
    """
    Get recommended skill categories based on job description
    
    Args:
        jd_text: Job description text
        
    Returns:
        list: Recommended skill categories
    """
    jd_lower = jd_text.lower()
    recommendations = []
    
    for category, skills in SKILL_CATEGORIES.items():
        match_count = sum(1 for skill in skills if skill in jd_lower)
        if match_count > 0:
            recommendations.append({
                "category": category.replace("_", " ").title(),
                "matches": match_count,
                "skills": [s for s in skills if s in jd_lower]
            })
    
    return sorted(recommendations, key=lambda x: x["matches"], reverse=True)
