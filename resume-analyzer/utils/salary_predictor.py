"""
Salary prediction module - Estimate salary based on skills and location
"""
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

# Base salaries by role and experience level
SALARY_DATA = {
    "junior_developer": {"base": 60000, "range": (50000, 75000)},
    "mid_developer": {"base": 100000, "range": (85000, 120000)},
    "senior_developer": {"base": 140000, "range": (120000, 170000)},
    "frontend_engineer": {"base": 95000, "range": (75000, 130000)},
    "backend_engineer": {"base": 105000, "range": (85000, 140000)},
    "fullstack_engineer": {"base": 110000, "range": (90000, 145000)},
    "data_scientist": {"base": 120000, "range": (95000, 160000)},
    "devops_engineer": {"base": 115000, "range": (95000, 150000)},
    "qa_engineer": {"base": 80000, "range": (65000, 105000)},
    "security_engineer": {"base": 130000, "range": (110000, 170000)},
}

# Skill premium (percentage increase)
SKILL_PREMIUM = {
    "python": 5,
    "java": 5,
    "javascript": 3,
    "react": 7,
    "kubernetes": 12,
    "aws": 10,
    "azure": 10,
    "gcp": 10,
    "machine_learning": 15,
    "tensorflow": 12,
    "pytorch": 12,
    "docker": 8,
    "jenkins": 6,
    "golang": 8,
    "rust": 12,
    "scala": 10,
    "spark": 10,
    "hadoop": 8,
    "postgresql": 5,
    "mongodb": 5,
    "redis": 6,
    "elasticsearch": 7,
}

# Location salary multiplier
LOCATION_MULTIPLIER = {
    "san_francisco": 1.35,
    "new_york": 1.30,
    "seattle": 1.25,
    "boston": 1.20,
    "los_angeles": 1.20,
    "austin": 1.10,
    "denver": 1.05,
    "chicago": 1.05,
    "remote": 1.15,
    "other": 1.0,
}

def predict_salary(matched_skills: List[str], missing_skills: List[str], 
                  experience_level: str = "mid", location: str = "other") -> Dict[str, Any]:
    """
    Predict salary based on skills match and experience
    
    Args:
        matched_skills: Skills found in resume
        missing_skills: Missing skills for the role
        experience_level: Experience level (junior/mid/senior)
        location: Job location
        
    Returns:
        dict: Salary prediction with range
    """
    try:
        # Get base salary
        role_key = f"{experience_level}_developer"
        base_data = SALARY_DATA.get(role_key, SALARY_DATA["mid_developer"])
        base_salary = base_data["base"]
        
        # Calculate skill premium
        skill_premium = 0
        for skill in matched_skills:
            skill_lower = skill.lower()
            skill_premium += SKILL_PREMIUM.get(skill_lower, 0)
        
        # Apply missing skills penalty
        missing_penalty = len(missing_skills) * 2
        
        # Apply location multiplier
        location_lower = location.lower().replace(" ", "_")
        multiplier = LOCATION_MULTIPLIER.get(location_lower, 1.0)
        
        # Calculate final salary
        skill_adjusted = base_salary * (1 + (skill_premium - missing_penalty) / 100)
        final_salary = skill_adjusted * multiplier
        
        # Calculate range
        range_min = final_salary * 0.9
        range_max = final_salary * 1.1
        
        result = {
            "estimated_salary": round(final_salary, -3),  # Round to nearest 1k
            "salary_range": [round(range_min, -3), round(range_max, -3)],
            "base_salary": base_salary,
            "skill_premium": skill_premium,
            "missing_skills_penalty": missing_penalty,
            "location_multiplier": multiplier,
            "experience_level": experience_level,
            "location": location,
            "breakdown": {
                "base": base_salary,
                "after_skills": round(skill_adjusted, -3),
                "after_location": round(final_salary, -3),
            },
            "insights": _generate_salary_insights(skill_premium, missing_penalty, experience_level, location)
        }
        
        logger.info(f"Predicted salary: ${result['estimated_salary']:,.0f}")
        return result
        
    except Exception as e:
        logger.error(f"Error predicting salary: {str(e)}")
        return {
            "estimated_salary": 0,
            "salary_range": [0, 0],
            "breakdown": {},
            "insights": []
        }


def _generate_salary_insights(skill_premium: int, missing_penalty: int, 
                             experience_level: str, location: str) -> List[str]:
    """Generate insights about salary prediction"""
    insights = []
    
    if experience_level == "junior":
        insights.append("💡 Consider pursuing senior roles as you gain experience")
    elif experience_level == "senior":
        insights.append("🎯 You're in a high-demand senior role - negotiate strongly")
    
    if skill_premium > 25:
        insights.append(f"⭐ Your skills are highly valuable (+{skill_premium}% premium)")
    elif skill_premium > 10:
        insights.append(f"✅ Good skill set (+{skill_premium}% premium)")
    
    if missing_penalty > 5:
        insights.append(f"📚 Learning missing skills could boost salary by ${missing_penalty * 1000:,.0f}")
    
    multiplier = LOCATION_MULTIPLIER.get(location.lower().replace(" ", "_"), 1.0)
    if multiplier > 1.15:
        insights.append(f"📍 {location} pays a premium ({int((multiplier-1)*100)}% higher)")
    elif multiplier < 0.95:
        insights.append(f"📍 {location} has lower salaries ({int((1-multiplier)*100)}% below average)")
    
    insights.append("💼 Salary is negotiable - use this as a starting point")
    
    return insights


def get_salary_by_location(base_salary: float, location: str) -> float:
    """Get adjusted salary for a specific location"""
    multiplier = LOCATION_MULTIPLIER.get(location.lower().replace(" ", "_"), 1.0)
    return round(base_salary * multiplier, -3)


def compare_roles(skill_match_percentage: float) -> Dict[str, Any]:
    """
    Compare potential roles and salary expectations
    
    Args:
        skill_match_percentage: Percentage of required skills matched
        
    Returns:
        dict: Role comparisons
    """
    roles = []
    
    for role, salary_info in SALARY_DATA.items():
        # Adjust based on skill match
        adjusted_salary = salary_info["base"] * (skill_match_percentage / 100)
        roles.append({
            "role": role.replace("_", " ").title(),
            "base_salary": salary_info["base"],
            "expected_for_match": round(adjusted_salary, -3),
            "range": salary_info["range"]
        })
    
    return {
        "roles": sorted(roles, key=lambda x: x["expected_for_match"], reverse=True),
        "best_match": roles[0] if roles else None
    }
