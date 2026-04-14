"""
Learning roadmap module - Create personalized learning paths for missing skills
"""
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Learning resources by skill
LEARNING_RESOURCES = {
    "python": {
        "courses": [
            {"name": "Python for Everybody", "platform": "Coursera", "duration": "8 weeks", "cost": "free"},
            {"name": "Complete Python Bootcamp", "platform": "Udemy", "duration": "22 hours", "cost": "$15"},
            {"name": "Python Design Patterns", "platform": "Udemy", "duration": "20 hours", "cost": "$15"},
        ],
        "books": ["Fluent Python", "Python Crash Course"],
        "practice": ["LeetCode", "HackerRank", "CodeWars"],
        "duration_months": 2,
        "difficulty": "beginner"
    },
    "react": {
        "courses": [
            {"name": "React - The Complete Guide", "platform": "Udemy", "duration": "49 hours", "cost": "$15"},
            {"name": "React for Beginners", "platform": "Scrimba", "duration": "12 hours", "cost": "free"},
            {"name": "Advanced React Patterns", "platform": "egghead.io", "duration": "2 hours", "cost": "$30/mo"},
        ],
        "books": ["React Up and Running", "Learning React"],
        "practice": ["Build a Todo App", "Weather App", "E-commerce Site"],
        "duration_months": 3,
        "difficulty": "intermediate"
    },
    "docker": {
        "courses": [
            {"name": "Docker for Beginners", "platform": "Udemy", "duration": "13 hours", "cost": "$15"},
            {"name": "Docker & Kubernetes", "platform": "Udemy", "duration": "22 hours", "cost": "$15"},
            {"name": "Docker Official Course", "platform": "docker.com", "duration": "4 hours", "cost": "free"},
        ],
        "books": ["Docker in Action"],
        "practice": ["Containerize an App", "Docker Compose", "Multi-container Setup"],
        "duration_months": 1,
        "difficulty": "intermediate"
    },
    "kubernetes": {
        "courses": [
            {"name": "Kubernetes for Beginners", "platform": "Udemy", "duration": "16 hours", "cost": "$15"},
            {"name": "Linux Academy Kubernetes", "platform": "Linux Academy", "duration": "24 hours", "cost": "$30/mo"},
            {"name": "Official Kubernetes Docs", "platform": "kubernetes.io", "duration": "self-paced", "cost": "free"},
        ],
        "books": ["Kubernetes in Action"],
        "practice": ["Deploy an App to K8s", "Setup Cluster", "Use Helm Charts"],
        "duration_months": 2,
        "difficulty": "advanced"
    },
    "aws": {
        "courses": [
            {"name": "AWS Fundamentals", "platform": "Udemy", "duration": "20 hours", "cost": "$15"},
            {"name": "AWS Solutions Architect Associate", "platform": "A Cloud Guru", "duration": "30 hours", "cost": "$50/mo"},
            {"name": "AWS Free Tier Hands-on", "platform": "aws.amazon.com", "duration": "self-paced", "cost": "free"},
        ],
        "books": ["AWS Well-Architected Framework"],
        "practice": ["Deploy EC2 Instance", "Create S3 Bucket", "Setup Lambda"],
        "duration_months": 2,
        "difficulty": "intermediate"
    },
}

# Default learning path for generic skills
DEFAULT_RESOURCE = {
    "courses": [
        {"name": "Skill Fundamentals on Udemy", "platform": "Udemy", "duration": "varies", "cost": "$15"},
        {"name": "LinkedIn Learning Course", "platform": "LinkedIn Learning", "duration": "varies", "cost": "$40/mo"},
    ],
    "books": ["Search on Amazon/O'Reilly"],
    "practice": ["Build projects", "Contribute to Open Source"],
    "duration_months": 1,
    "difficulty": "varies"
}

def get_learning_roadmap(missing_skills: List[str], time_available_weeks: int = 12) -> Dict[str, Any]:
    """
    Create personalized learning roadmap for missing skills
    
    Args:
        missing_skills: List of skills to learn
        time_available_weeks: Time available to learn (default 3 months)
        
    Returns:
        dict: Personalized learning roadmap
    """
    try:
        roadmap = {
            "skills": [],
            "total_duration_weeks": 0,
            "weekly_commitment": 0,
            "schedule": [],
            "resources_summary": {}
        }
        
        weeks_per_skill = time_available_weeks / max(len(missing_skills), 1)
        
        for idx, skill in enumerate(missing_skills[:10]):  # Top 10 missing skills
            skill_lower = skill.lower()
            resources = LEARNING_RESOURCES.get(skill_lower, DEFAULT_RESOURCE)
            
            weeks_needed = resources.get("duration_months", 1) * 4
            if weeks_needed > weeks_per_skill:
                weeks_needed = int(weeks_per_skill)
            
            skill_roadmap = {
                "skill": skill.title(),
                "difficulty": resources.get("difficulty", "intermediate"),
                "duration_weeks": weeks_needed,
                "start_week": idx * int(weeks_per_skill) + 1,
                "end_week": (idx + 1) * int(weeks_per_skill),
                "courses": resources.get("courses", []),
                "books": resources.get("books", []),
                "practice": resources.get("practice", []),
                "priority": "high" if idx < 3 else "medium" if idx < 6 else "low",
            }
            
            roadmap["skills"].append(skill_roadmap)
            roadmap["total_duration_weeks"] += weeks_needed
            roadmap["resources_summary"][skill.title()] = {
                "courses": len(resources.get("courses", [])),
                "books": len(resources.get("books", [])),
                "practice_projects": len(resources.get("practice", [])),
            }
        
        roadmap["weekly_commitment"] = int(15 + (len(missing_skills) * 2))  # Hours per week
        roadmap["recommendation"] = f"Spend {roadmap['weekly_commitment']} hours/week to complete in {time_available_weeks} weeks"
        
        logger.info(f"Generated roadmap for {len(missing_skills)} skills")
        return roadmap
        
    except Exception as e:
        logger.error(f"Error generating learning roadmap: {str(e)}")
        return {
            "skills": [],
            "total_duration_weeks": 0,
            "weekly_commitment": 0,
            "schedule": [],
            "resources_summary": {}
        }


def get_skill_resources(skill: str) -> Dict[str, Any]:
    """Get detailed resources for a specific skill"""
    skill_lower = skill.lower()
    return LEARNING_RESOURCES.get(skill_lower, DEFAULT_RESOURCE)
