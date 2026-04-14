"""
Market insights module - Job market trends and skill demand analysis
"""
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

# Market demand data for skills
MARKET_DEMAND = {
    "python": {"demand": 95, "trend": "rising", "market_share": "28%", "avg_salary": 120000},
    "javascript": {"demand": 92, "trend": "stable", "market_share": "25%", "avg_salary": 115000},
    "java": {"demand": 88, "trend": "stable", "market_share": "20%", "avg_salary": 125000},
    "react": {"demand": 94, "trend": "rising", "market_share": "22%", "avg_salary": 130000},
    "kubernetes": {"demand": 89, "trend": "rising", "market_share": "12%", "avg_salary": 145000},
    "aws": {"demand": 91, "trend": "rising", "market_share": "18%", "avg_salary": 135000},
    "docker": {"demand": 87, "trend": "rising", "market_share": "16%", "avg_salary": 130000},
    "machine_learning": {"demand": 85, "trend": "rising", "market_share": "10%", "avg_salary": 150000},
    "tensorflow": {"demand": 78, "trend": "rising", "market_share": "8%", "avg_salary": 155000},
    "sql": {"demand": 96, "trend": "stable", "market_share": "35%", "avg_salary": 110000},
    "go": {"demand": 72, "trend": "rising", "market_share": "5%", "avg_salary": 140000},
    "rust": {"demand": 68, "trend": "rising", "market_share": "4%", "avg_salary": 145000},
    "typescript": {"demand": 86, "trend": "rising", "market_share": "18%", "avg_salary": 125000},
    "nodejs": {"demand": 84, "trend": "stable", "market_share": "15%", "avg_salary": 120000},
    "devops": {"demand": 90, "trend": "rising", "market_share": "14%", "avg_salary": 140000},
}

# Trending skills
TRENDING_SKILLS = [
    ("AI/Machine Learning", 98, "⬆️ Rapidly growing"),
    ("Cloud Computing", 94, "⬆️ Rapidly growing"),
    ("DevOps", 90, "⬆️ Growing"),
    ("Data Engineering", 88, "⬆️ Growing"),
    ("Cybersecurity", 87, "⬆️ Growing"),
    ("Blockchain", 65, "⬆️ Emerging"),
    ("IoT/Edge Computing", 72, "⬆️ Growing"),
    ("RPA (Automation)", 68, "⬆️ Growing"),
    ("WebAssembly", 45, "⬆️ Emerging"),
    ("Quantum Computing", 30, "⬆️ Emerging"),
]

# Declining skills
DECLINING_SKILLS = [
    ("Flash/ActionScript", 5, "⬇️ Declining"),
    ("COBOL", 15, "⬇️ Legacy only"),
    ("Cold Fusion", 8, "⬇️ Declining"),
    ("VB.NET", 25, "⬇️ Declining"),
    ("jQuery", 35, "➡️ Stable/Declining"),
]

# Industry insights
INDUSTRY_INSIGHTS = {
    "fintech": {
        "hot_skills": ["Python", "Java", "Financial APIs", "Blockchain"],
        "growth": "⬆️ 25% YoY",
        "avg_salary": 135000,
        "demand": "High"
    },
    "healthcare": {
        "hot_skills": ["Python", "R", "SQL", "HIPAA Compliance"],
        "growth": "⬆️ 18% YoY",
        "avg_salary": 125000,
        "demand": "High"
    },
    "ecommerce": {
        "hot_skills": ["React", "Node.js", "AWS", "Payment APIs"],
        "growth": "⬆️ 22% YoY",
        "avg_salary": 120000,
        "demand": "Very High"
    },
    "enterprise": {
        "hot_skills": ["Java", "Kubernetes", "Enterprise DevOps", "Microservices"],
        "growth": "⬆️ 12% YoY",
        "avg_salary": 140000,
        "demand": "High"
    },
    "startup": {
        "hot_skills": ["JavaScript", "React", "AWS", "Python"],
        "growth": "⬆️ 35% YoY",
        "avg_salary": 110000,
        "demand": "High"
    },
}

def get_market_insights(skills: List[str]) -> Dict[str, Any]:
    """
    Get market insights for specific skills
    
    Args:
        skills: List of skills to analyze
        
    Returns:
        dict: Market demand and trends
    """
    try:
        skill_insights = []
        
        for skill in skills:
            skill_lower = skill.lower()
            demand_data = MARKET_DEMAND.get(skill_lower, {
                "demand": 50,
                "trend": "stable",
                "market_share": "unknown",
                "avg_salary": 100000
            })
            
            skill_insights.append({
                "skill": skill.title(),
                "demand_score": demand_data["demand"],
                "trend": demand_data["trend"],
                "market_share": demand_data["market_share"],
                "avg_salary": demand_data["avg_salary"],
                "recommendation": _get_skill_recommendation(demand_data["demand"], demand_data["trend"]),
            })
        
        # Sort by demand
        skill_insights.sort(key=lambda x: x["demand_score"], reverse=True)
        
        result = {
            "skills_analysis": skill_insights,
            "trending_skills": TRENDING_SKILLS,
            "declining_skills": DECLINING_SKILLS,
            "top_in_demand": skill_insights[:5] if skill_insights else [],
            "market_saturation": _analyze_saturation(skill_insights),
            "industry_insights": INDUSTRY_INSIGHTS,
            "overall_outlook": _generate_market_outlook(skill_insights),
        }
        
        logger.info(f"Generated market insights for {len(skills)} skills")
        return result
        
    except Exception as e:
        logger.error(f"Error getting market insights: {str(e)}")
        return {
            "skills_analysis": [],
            "trending_skills": [],
            "declining_skills": [],
            "top_in_demand": [],
            "market_saturation": {},
            "industry_insights": {},
            "overall_outlook": [],
        }


def _get_skill_recommendation(demand: int, trend: str) -> str:
    """Get recommendation based on demand and trend"""
    if demand >= 90 and trend == "rising":
        return "🌟 Highly recommended - Strong demand and growing"
    elif demand >= 80 and trend in ["rising", "stable"]:
        return "✅ Recommended - Good demand"
    elif demand >= 70:
        return "📌 Worth learning - Moderate demand"
    elif trend == "rising":
        return "🚀 Emerging - Future potential"
    else:
        return "⚠️ Limited demand - Consider alternatives"


def _analyze_saturation(skills_data: List[Dict]) -> Dict[str, str]:
    """Analyze market saturation"""
    if not skills_data:
        return {}
    
    avg_demand = sum(s["demand_score"] for s in skills_data) / len(skills_data)
    
    return {
        "average_demand": round(avg_demand, 1),
        "status": "Competitive" if avg_demand > 80 else "Moderate" if avg_demand > 60 else "Niche",
        "advice": "Your skillset is in high demand!" if avg_demand > 80 else "Good mix of skills" if avg_demand > 60 else "Focus on specialization"
    }


def _generate_market_outlook(skills_data: List[Dict]) -> List[str]:
    """Generate market outlook insights"""
    insights = []
    
    if not skills_data:
        return ["Market analysis unavailable"]
    
    rising_count = sum(1 for s in skills_data if s["trend"] == "rising")
    declining_count = sum(1 for s in skills_data if s["trend"] == "declining")
    
    if rising_count > len(skills_data) / 2:
        insights.append("🚀 Most of your skills are in rising demand")
    
    if declining_count > 0:
        insights.append(f"⚠️ {declining_count} skill(s) showing declining demand - consider diversifying")
    
    avg_salary = sum(s["avg_salary"] for s in skills_data) / len(skills_data)
    insights.append(f"💰 Average salary potential: ${avg_salary:,.0f}")
    
    insights.append("📊 Focus on cloud and DevOps skills for maximum career growth")
    
    return insights
