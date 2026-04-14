"""
Certifications module - Recommend certifications for skill development
"""
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Certification data
CERTIFICATIONS = {
    "aws": [
        {"name": "AWS Solutions Architect Associate", "cost": 150, "duration_weeks": 6, "difficulty": "intermediate", "value": "high"},
        {"name": "AWS Developer Associate", "cost": 150, "duration_weeks": 8, "difficulty": "intermediate", "value": "high"},
        {"name": "AWS Solutions Architect Professional", "cost": 150, "duration_weeks": 12, "difficulty": "advanced", "value": "high"},
        {"name": "AWS Cloud Practitioner", "cost": 100, "duration_weeks": 2, "difficulty": "beginner", "value": "medium"},
    ],
    "kubernetes": [
        {"name": "CKA - Certified Kubernetes Administrator", "cost": 395, "duration_weeks": 8, "difficulty": "advanced", "value": "high"},
        {"name": "CKAD - Certified Kubernetes Application Developer", "cost": 395, "duration_weeks": 6, "difficulty": "advanced", "value": "high"},
    ],
    "docker": [
        {"name": "Docker Certified Associate", "cost": 300, "duration_weeks": 6, "difficulty": "intermediate", "value": "high"},
    ],
    "python": [
        {"name": "PCAP - Certified Associate Python Programmer", "cost": 59, "duration_weeks": 4, "difficulty": "beginner", "value": "medium"},
        {"name": "PCPP - Certified Professional Python Programmer", "cost": 225, "duration_weeks": 12, "difficulty": "advanced", "value": "high"},
    ],
    "java": [
        {"name": "Oracle Certified Associate Java Programmer", "cost": 245, "duration_weeks": 8, "difficulty": "intermediate", "value": "high"},
        {"name": "Oracle Certified Professional Java Programmer", "cost": 245, "duration_weeks": 12, "difficulty": "advanced", "value": "high"},
    ],
    "security": [
        {"name": "CompTIA Security+", "cost": 380, "duration_weeks": 8, "difficulty": "intermediate", "value": "high"},
        {"name": "CEH - Certified Ethical Hacker", "cost": 1200, "duration_weeks": 12, "difficulty": "advanced", "value": "high"},
        {"name": "CISSP - Certified Information Systems Security Professional", "cost": 749, "duration_weeks": 16, "difficulty": "advanced", "value": "high"},
    ],
    "cloud": [
        {"name": "Azure Fundamentals", "cost": 165, "duration_weeks": 3, "difficulty": "beginner", "value": "medium"},
        {"name": "Azure Administrator Associate", "cost": 165, "duration_weeks": 6, "difficulty": "intermediate", "value": "high"},
        {"name": "GCP Associate Cloud Engineer", "cost": 200, "duration_weeks": 8, "difficulty": "intermediate", "value": "high"},
    ],
    "data_science": [
        {"name": "Google Data Analytics Certificate", "cost": 39, "duration_weeks": 6, "difficulty": "beginner", "value": "high"},
        {"name": "IBM Data Science Professional Certificate", "cost": 39, "duration_weeks": 12, "difficulty": "intermediate", "value": "high"},
    ],
    "devops": [
        {"name": "Certified Kubernetes Administrator", "cost": 395, "duration_weeks": 8, "difficulty": "advanced", "value": "high"},
        {"name": "HashiCorp Certified Terraform Associate", "cost": 70, "duration_weeks": 4, "difficulty": "intermediate", "value": "medium"},
    ],
}

def get_recommended_certifications(missing_skills: List[str]) -> Dict[str, Any]:
    """
    Get recommended certifications for missing skills
    
    Args:
        missing_skills: Skills to learn
        
    Returns:
        dict: Recommended certifications
    """
    try:
        recommendations = []
        
        for skill in missing_skills[:10]:  # Top 10 missing skills
            skill_lower = skill.lower()
            
            # Check if we have certifications for this skill
            for cert_category, certs in CERTIFICATIONS.items():
                if cert_category in skill_lower or skill_lower in cert_category:
                    for cert in certs:
                        recommendations.append({
                            "skill": skill.title(),
                            "certification": cert["name"],
                            "category": cert_category,
                            "cost": cert["cost"],
                            "duration_weeks": cert["duration_weeks"],
                            "difficulty": cert["difficulty"],
                            "value": cert["value"],
                            "roi_months": _calculate_roi(cert["cost"], cert["duration_weeks"]),
                        })
        
        # Sort by ROI (best value)
        recommendations.sort(key=lambda x: x["roi_months"])
        
        result = {
            "recommendations": recommendations[:15],  # Top 15
            "total_cost": sum(r["cost"] for r in recommendations[:5]),
            "total_duration_weeks": sum(r["duration_weeks"] for r in recommendations[:5]),
            "high_value_certs": [r for r in recommendations if r["value"] == "high"],
            "affordable_certs": [r for r in recommendations if r["cost"] < 200],
        }
        
        logger.info(f"Found {len(recommendations)} certification recommendations")
        return result
        
    except Exception as e:
        logger.error(f"Error getting certifications: {str(e)}")
        return {
            "recommendations": [],
            "total_cost": 0,
            "total_duration_weeks": 0,
            "high_value_certs": [],
            "affordable_certs": [],
        }


def _calculate_roi(cost: float, duration_weeks: float) -> float:
    """Calculate ROI in months (cost per month of learning)"""
    if duration_weeks == 0:
        return 0
    months = duration_weeks / 4
    return round(cost / months if months > 0 else 0, 2)


def get_certification_details(cert_name: str) -> Dict[str, Any]:
    """Get detailed info about a specific certification"""
    for certs in CERTIFICATIONS.values():
        for cert in certs:
            if cert["name"].lower() == cert_name.lower():
                return cert
    return {}


def get_certifications_by_budget(budget: float) -> List[Dict[str, Any]]:
    """Get certifications within a specific budget"""
    all_certs = []
    for certs in CERTIFICATIONS.values():
        all_certs.extend(certs)
    
    affordable = [c for c in all_certs if c["cost"] <= budget]
    return sorted(affordable, key=lambda x: x["value"], reverse=True)


def get_certification_value(cert_name: str) -> str:
    """Get the market value of a certification"""
    cert = get_certification_details(cert_name)
    return cert.get("value", "unknown")
