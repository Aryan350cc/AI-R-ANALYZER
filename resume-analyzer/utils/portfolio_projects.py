"""
Portfolio projects module - Suggest portfolio projects for skill development
"""
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Portfolio project suggestions by skill
PORTFOLIO_PROJECTS = {
    "frontend": {
        "beginner": [
            {"name": "Personal Portfolio Website", "skills": ["HTML", "CSS", "JavaScript"], "duration_weeks": 2, "difficulty": "beginner"},
            {"name": "Todo List App", "skills": ["HTML", "CSS", "JavaScript"], "duration_weeks": 1, "difficulty": "beginner"},
            {"name": "Weather App", "skills": ["API Integration", "JavaScript"], "duration_weeks": 2, "difficulty": "beginner"},
        ],
        "intermediate": [
            {"name": "E-commerce Site", "skills": ["React", "State Management"], "duration_weeks": 4, "difficulty": "intermediate"},
            {"name": "Chat Application", "skills": ["React", "WebSockets", "Backend"], "duration_weeks": 5, "difficulty": "intermediate"},
            {"name": "Social Media Clone", "skills": ["React", "Firebase", "Authentication"], "duration_weeks": 6, "difficulty": "intermediate"},
        ],
        "advanced": [
            {"name": "Real-time Collaboration Tool", "skills": ["React", "WebSockets", "Graph DB"], "duration_weeks": 8, "difficulty": "advanced"},
            {"name": "Complex Dashboard", "skills": ["React", "D3.js", "Data Viz"], "duration_weeks": 6, "difficulty": "advanced"},
        ]
    },
    "backend": {
        "beginner": [
            {"name": "REST API (Todo)", "skills": ["Python/Node", "REST", "Database"], "duration_weeks": 2, "difficulty": "beginner"},
            {"name": "Blog Platform API", "skills": ["Framework", "Database", "Auth"], "duration_weeks": 3, "difficulty": "beginner"},
        ],
        "intermediate": [
            {"name": "E-commerce Backend", "skills": ["Python/Java", "Payment APIs", "Database"], "duration_weeks": 5, "difficulty": "intermediate"},
            {"name": "Authentication Service", "skills": ["OAuth", "JWT", "Security"], "duration_weeks": 3, "difficulty": "intermediate"},
            {"name": "Microservices", "skills": ["Docker", "APIs", "Deployment"], "duration_weeks": 6, "difficulty": "intermediate"},
        ],
        "advanced": [
            {"name": "Distributed System", "skills": ["Kubernetes", "Microservices", "Monitoring"], "duration_weeks": 8, "difficulty": "advanced"},
            {"name": "High-Performance API", "skills": ["Caching", "Database Optimization", "Load Balancing"], "duration_weeks": 6, "difficulty": "advanced"},
        ]
    },
    "full_stack": {
        "beginner": [
            {"name": "Blog App", "skills": ["React", "Node", "MongoDB"], "duration_weeks": 4, "difficulty": "beginner"},
        ],
        "intermediate": [
            {"name": "Social Network", "skills": ["React", "Node", "PostgreSQL", "Real-time"], "duration_weeks": 8, "difficulty": "intermediate"},
            {"name": "Project Management Tool", "skills": ["Fullstack", "Auth", "Real-time"], "duration_weeks": 7, "difficulty": "intermediate"},
        ],
        "advanced": [
            {"name": "Marketplace Platform", "skills": ["Fullstack", "Payments", "Scaling"], "duration_weeks": 10, "difficulty": "advanced"},
        ]
    },
    "devops": {
        "beginner": [
            {"name": "Docker Setup for App", "skills": ["Docker", "Containers"], "duration_weeks": 2, "difficulty": "beginner"},
        ],
        "intermediate": [
            {"name": "CI/CD Pipeline", "skills": ["Jenkins/GitLab CI", "Deployment"], "duration_weeks": 3, "difficulty": "intermediate"},
            {"name": "Kubernetes Deployment", "skills": ["K8s", "Containerization"], "duration_weeks": 4, "difficulty": "intermediate"},
        ],
        "advanced": [
            {"name": "Infrastructure as Code", "skills": ["Terraform", "AWS", "Automation"], "duration_weeks": 6, "difficulty": "advanced"},
            {"name": "Multi-region Deployment", "skills": ["Cloud", "Load Balancing", "Monitoring"], "duration_weeks": 8, "difficulty": "advanced"},
        ]
    },
    "data_science": {
        "beginner": [
            {"name": "Data Analysis Project", "skills": ["Pandas", "Matplotlib"], "duration_weeks": 2, "difficulty": "beginner"},
            {"name": "Prediction Model", "skills": ["Scikit-learn", "Python"], "duration_weeks": 3, "difficulty": "beginner"},
        ],
        "intermediate": [
            {"name": "Web Scraping & Analysis", "skills": ["Beautiful Soup", "Pandas", "Visualization"], "duration_weeks": 4, "difficulty": "intermediate"},
            {"name": "Machine Learning Model", "skills": ["TensorFlow", "Deep Learning"], "duration_weeks": 5, "difficulty": "intermediate"},
        ],
        "advanced": [
            {"name": "NLP Project", "skills": ["NLP", "BERT", "Transformers"], "duration_weeks": 6, "difficulty": "advanced"},
            {"name": "Computer Vision", "skills": ["OpenCV", "CNNs", "PyTorch"], "duration_weeks": 7, "difficulty": "advanced"},
        ]
    },
}

def get_portfolio_suggestions(missing_skills: List[str], current_level: str = "intermediate") -> Dict[str, Any]:
    """
    Get portfolio project suggestions for missing skills
    
    Args:
        missing_skills: Skills to develop
        current_level: Current experience level (beginner/intermediate/advanced)
        
    Returns:
        dict: Portfolio project suggestions
    """
    try:
        suggestions = []
        
        for skill in missing_skills[:5]:  # Top 5 missing skills
            skill_lower = skill.lower()
            
            # Find matching project category
            for category, levels in PORTFOLIO_PROJECTS.items():
                if category.replace("_", "") in skill_lower or skill_lower in category.replace("_", ""):
                    # Get projects for current level
                    projects = levels.get(current_level, levels.get("beginner", []))
                    
                    for project in projects:
                        suggestions.append({
                            "skill": skill.title(),
                            "project": project["name"],
                            "category": category.replace("_", " ").title(),
                            "required_skills": project["skills"],
                            "duration_weeks": project["duration_weeks"],
                            "difficulty": project["difficulty"],
                            "github_resources": f"Search '{project['name']} github'",
                            "portfolio_value": "High" if project["difficulty"] in ["intermediate", "advanced"] else "Medium",
                        })
        
        # Sort by difficulty and duration
        suggestions.sort(key=lambda x: (x["difficulty"], x["duration_weeks"]))
        
        result = {
            "suggestions": suggestions,
            "total_suggestions": len(suggestions),
            "estimated_total_weeks": sum(s["duration_weeks"] for s in suggestions[:3]),
            "high_impact_projects": [s for s in suggestions if s["difficulty"] == "advanced"],
            "quick_wins": [s for s in suggestions if s["duration_weeks"] <= 2],
        }
        
        logger.info(f"Generated {len(suggestions)} portfolio suggestions")
        return result
        
    except Exception as e:
        logger.error(f"Error getting portfolio suggestions: {str(e)}")
        return {
            "suggestions": [],
            "total_suggestions": 0,
            "estimated_total_weeks": 0,
            "high_impact_projects": [],
            "quick_wins": [],
        }


def get_project_details(project_name: str) -> Dict[str, Any]:
    """Get detailed information about a specific project"""
    for category, levels in PORTFOLIO_PROJECTS.items():
        for diff_level, projects in levels.items():
            for project in projects:
                if project["name"].lower() == project_name.lower():
                    return {
                        **project,
                        "category": category.replace("_", " ").title(),
                        "difficulty_level": diff_level,
                    }
    return {}


def get_projects_by_difficulty(difficulty: str) -> List[Dict[str, Any]]:
    """Get all projects of a specific difficulty"""
    projects = []
    for category, levels in PORTFOLIO_PROJECTS.items():
        if difficulty in levels:
            for project in levels[difficulty]:
                projects.append({
                    **project,
                    "category": category.replace("_", " ").title(),
                })
    return projects
