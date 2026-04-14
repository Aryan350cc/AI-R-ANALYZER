"""
Enhanced Learning Roadmap with AI-powered diverse resources and recommendations
"""
import logging
import random
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Expanded learning strategies
LEARNING_STRATEGIES = {
    "project_based": {
        "description": "Learn by building real projects",
        "pros": ["Practical experience", "Portfolio building", "Motivation"],
        "cons": ["Time consuming", "Can get stuck"],
        "projects": 5,
    },
    "course_based": {
        "description": "Structured learning through courses",
        "pros": ["Well organized", "Expert instruction", "Certificates"],
        "cons": ["Can be passive", "Cost"],
        "duration": "6-12 weeks",
    },
    "hybrid": {
        "description": "Combine courses with projects",
        "pros": ["Best of both", "Accelerated learning"],
        "cons": ["Requires discipline"],
        "recommended": True,
    },
}

# Diverse learning resources
LEARNING_RESOURCES_EXPANDED = {
    "python": {
        "courses": [
            {"name": "Python for Everybody", "platform": "Coursera", "duration": "8 weeks", "cost": "free", "level": "beginner"},
            {"name": "Complete Python Bootcamp", "platform": "Udemy", "duration": "22 hours", "cost": "$15", "level": "beginner"},
            {"name": "Advanced Python Patterns", "platform": "DataCamp", "duration": "6 weeks", "cost": "subscription", "level": "advanced"},
        ],
        "projects": ["Build a Web Scraper", "Create a Chat Bot", "Data Analysis Tool"],
        "books": ["Python Crash Course", "Fluent Python", "Automate the Boring Stuff"],
        "communities": ["r/learnprogramming", "Python Discord", "Stack Overflow"],
        "difficulty": "beginner",
        "timeline": 3,
    },
    "react": {
        "courses": [
            {"name": "React - The Complete Guide", "platform": "Udemy", "duration": "49 hours", "cost": "$15", "level": "intermediate"},
            {"name": "React Fundamentals", "platform": "egghead", "duration": "2 hours", "cost": "free", "level": "beginner"},
            {"name": "Advanced React Patterns", "platform": "egghead", "duration": "4 hours", "cost": "subscription", "level": "advanced"},
        ],
        "projects": ["Build a Todo App", "Create Weather App", "Build E-commerce Store"],
        "books": ["Learning React", "React Up and Running"],
        "communities": ["React Discord", "Reactiflux", "Dev.to React tag"],
        "difficulty": "intermediate",
        "timeline": 4,
    },
    "kubernetes": {
        "courses": [
            {"name": "Kubernetes for Beginners", "platform": "Udemy", "duration": "16 hours", "cost": "$15", "level": "intermediate"},
            {"name": "CKA Course", "platform": "Linux Academy", "duration": "24 hours", "cost": "$30/mo", "level": "advanced"},
            {"name": "Kubernetes Documentation", "platform": "kubernetes.io", "duration": "self-paced", "cost": "free", "level": "all"},
        ],
        "projects": ["Deploy an App to K8s", "Setup Multi-node Cluster", "Create Helm Charts"],
        "books": ["Kubernetes in Action"],
        "communities": ["Kubernetes Slack", "Stack Overflow K8s tag"],
        "difficulty": "advanced",
        "timeline": 6,
    },
}

def generate_advanced_learning_roadmap(missing_skills: List[str], 
                                     time_available_weeks: int = 12,
                                     learning_style: str = "hybrid") -> Dict[str, Any]:
    """
    Generate advanced, AI-powered learning roadmap with diverse resources
    
    Args:
        missing_skills: Skills to learn
        time_available_weeks: Time available
        learning_style: Preferred learning style
        
    Returns:
        dict: Comprehensive learning roadmap
    """
    try:
        roadmap = {
            "skills": [],
            "total_duration_weeks": 0,
            "weekly_commitment": 0,
            "learning_style": learning_style,
            "strategies": LEARNING_STRATEGIES.get(learning_style, LEARNING_STRATEGIES["hybrid"]),
            "monthly_milestones": [],
            "resources_by_type": {},
        }
        
        weeks_per_skill = max(time_available_weeks / max(len(missing_skills), 1), 2)
        
        for idx, skill in enumerate(missing_skills[:10]):
            skill_lower = skill.lower()
            resources = LEARNING_RESOURCES_EXPANDED.get(skill_lower, _generate_default_resources(skill))
            
            weeks_needed = resources.get("timeline", 3) * 4
            if weeks_needed > weeks_per_skill:
                weeks_needed = int(weeks_per_skill)
            
            # Personalize learning path based on learning style
            if learning_style == "project_based":
                primary_resource = "projects"
                secondary_resource = "communities"
            elif learning_style == "course_based":
                primary_resource = "courses"
                secondary_resource = "books"
            else:  # hybrid
                primary_resource = ["courses", "projects"]
                secondary_resource = ["books", "communities"]
            
            skill_path = {
                "skill": skill.title(),
                "difficulty": resources.get("difficulty", "intermediate"),
                "duration_weeks": weeks_needed,
                "start_week": idx * int(weeks_per_skill) + 1,
                "end_week": (idx + 1) * int(weeks_per_skill),
                "resources": _select_resources(resources, primary_resource, secondary_resource),
                "priority": "high" if idx < 2 else "medium" if idx < 5 else "low",
                "milestones": _generate_milestones(skill, weeks_needed),
                "success_metrics": _generate_success_metrics(skill),
            }
            
            roadmap["skills"].append(skill_path)
            roadmap["total_duration_weeks"] += weeks_needed
        
        # Generate monthly milestones
        roadmap["monthly_milestones"] = _generate_monthly_milestones(roadmap["skills"])
        
        roadmap["weekly_commitment"] = int(15 + (len(missing_skills) * 2))
        roadmap["recommendation"] = f"Commit {roadmap['weekly_commitment']} hours/week using {learning_style} approach to complete in {time_available_weeks} weeks"
        
        logger.info(f"Generated advanced roadmap for {len(missing_skills)} skills")
        return roadmap
        
    except Exception as e:
        logger.error(f"Error generating learning roadmap: {str(e)}")
        return {
            "skills": [],
            "total_duration_weeks": 0,
            "weekly_commitment": 0,
            "learning_style": learning_style,
            "strategies": {},
            "monthly_milestones": [],
            "resources_by_type": {},
        }


def _select_resources(resources: Dict, primary: any, secondary: any) -> Dict[str, list]:
    """Intelligently select resources based on learning style"""
    selected = {}
    
    if isinstance(primary, list):
        for resource_type in primary:
            selected[resource_type] = resources.get(resource_type, [])[:3]
    else:
        selected[primary] = resources.get(primary, [])[:3]
    
    if isinstance(secondary, list):
        for resource_type in secondary:
            selected[resource_type] = resources.get(resource_type, [])[:2]
    else:
        selected[secondary] = resources.get(secondary, [])[:2]
    
    return selected


def _generate_milestones(skill: str, duration_weeks: int) -> List[str]:
    """Generate personalized milestones"""
    return [
        f"Week 1-2: Understand core concepts of {skill}",
        f"Week 2-3: Complete first mini-project using {skill}",
        f"Week 3+: Build production-ready project",
        f"Final: Can explain {skill} to others and solve complex problems",
    ]


def _generate_success_metrics(skill: str) -> List[str]:
    """Generate success metrics for learning"""
    return [
        f"✓ Understand {skill} core concepts and best practices",
        f"✓ Completed at least 2 projects using {skill}",
        f"✓ Can troubleshoot common {skill} issues",
        f"✓ Stay updated with {skill} community",
        f"✓ Can teach {skill} to beginners",
    ]


def _generate_monthly_milestones(skills: List[Dict]) -> List[Dict]:
    """Generate monthly learning milestones"""
    milestones = []
    month = 1
    weeks_counter = 0
    
    for skill in skills:
        weeks_counter += skill["duration_weeks"]
        if weeks_counter >= 4:
            milestones.append({
                "month": month,
                "target": f"Master {skill['skill']}",
                "deliverable": f"Complete project or certification",
            })
            month += 1
            weeks_counter = 0
    
    return milestones


def _generate_default_resources(skill: str) -> Dict[str, Any]:
    """Generate default resources for skills not in predefined list"""
    return {
        "courses": [
            {"name": f"{skill} Fundamentals", "platform": "Udemy", "duration": "20 hours", "cost": "$15", "level": "beginner"},
            {"name": f"Advanced {skill}", "platform": "Coursera", "duration": "8 weeks", "cost": "subscription", "level": "advanced"},
        ],
        "projects": [f"Build basic project with {skill}", f"Advanced {skill} project"],
        "books": [f"{skill} Handbook", f"Mastering {skill}"],
        "communities": [f"r/{skill.lower()}", f"{skill} Discord", "Stack Overflow"],
        "difficulty": "intermediate",
        "timeline": 3,
    }
