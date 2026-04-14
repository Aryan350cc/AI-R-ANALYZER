"""
Resume scoring module - Score resume quality and ATS compatibility
"""
import logging
import re
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

# ATS keywords and patterns
ATS_KEYWORDS = {
    "technical_skills": ["python", "java", "javascript", "sql", "aws", "docker", "git"],
    "experience_words": ["developed", "designed", "implemented", "led", "managed", "created"],
    "achievement_words": ["increased", "improved", "reduced", "optimized", "accelerated", "achieved"],
    "metrics": r"\d+%|\$\d+|x\d+",  # Percentages, money amounts, multipliers
}

# ATS red flags
ATS_RED_FLAGS = [
    "watermark",
    "image-based resume",
    "special fonts",
    "tables",
    "graphics only",
    "no keywords",
]

def score_resume_format(resume_text: str) -> Dict[str, Any]:
    """
    Score resume formatting and ATS compatibility
    
    Args:
        resume_text: Extracted resume text
        
    Returns:
        dict: Formatting score and recommendations
    """
    try:
        score = 0
        max_score = 100
        details = []
        
        # Check formatting
        lines = resume_text.split('\n')
        
        # Length check (1-2 pages is ideal)
        if len(lines) < 20:
            score -= 10
            details.append("❌ Resume too short (should be at least 1 page)")
        elif len(lines) > 80:
            score -= 5
            details.append("⚠️ Resume might be too long (consider 1-2 pages)")
        else:
            score += 10
            details.append("✅ Resume length is good (1-2 pages)")
        
        # Check for contact info
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        phone_pattern = r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}'
        linkedin_pattern = r'linkedin\.com/in/'
        
        if re.search(email_pattern, resume_text):
            score += 5
            details.append("✅ Email address found")
        if re.search(phone_pattern, resume_text):
            score += 5
            details.append("✅ Phone number found")
        if re.search(linkedin_pattern, resume_text):
            score += 5
            details.append("✅ LinkedIn profile found")
        
        # Check for technical skills
        technical_count = sum(1 for keyword in ATS_KEYWORDS["technical_skills"] 
                            if keyword.lower() in resume_text.lower())
        if technical_count > 5:
            score += 15
            details.append(f"✅ Good number of technical skills ({technical_count})")
        elif technical_count > 0:
            score += 5
            details.append(f"⚠️ Limited technical skills ({technical_count})")
        else:
            score -= 15
            details.append("❌ No technical skills mentioned")
        
        # Check for achievement metrics
        metrics_count = len(re.findall(ATS_KEYWORDS["metrics"], resume_text))
        if metrics_count >= 5:
            score += 20
            details.append(f"✅ Great: Includes {metrics_count} metrics/numbers")
        elif metrics_count >= 2:
            score += 10
            details.append(f"⚠️ Include more metrics (found {metrics_count})")
        else:
            score -= 10
            details.append("❌ Missing quantifiable metrics")
        
        # Check for action verbs
        action_verbs = sum(1 for verb in ATS_KEYWORDS["experience_words"] 
                          if verb.lower() in resume_text.lower())
        if action_verbs >= 8:
            score += 15
            details.append(f"✅ Strong action verbs ({action_verbs} found)")
        elif action_verbs >= 4:
            score += 5
            details.append(f"⚠️ More action verbs needed ({action_verbs} found)")
        else:
            score -= 10
            details.append("❌ Weak action verbs")
        
        # Check for sections
        sections = ["education", "experience", "skills", "project"]
        sections_found = sum(1 for section in sections if section.lower() in resume_text.lower())
        if sections_found >= 3:
            score += 10
            details.append(f"✅ Good structure ({sections_found} sections)")
        else:
            score -= 5
            details.append(f"⚠️ Missing sections ({sections_found}/4)")
        
        # Ensure score doesn't exceed 100
        score = min(score, 100)
        score = max(score, 0)
        
        return {
            "score": score,
            "details": details,
            "recommendations": _generate_resume_recommendations(score),
            "ats_compatibility": "Good" if score >= 70 else "Fair" if score >= 50 else "Poor"
        }
        
    except Exception as e:
        logger.error(f"Error scoring resume: {str(e)}")
        return {
            "score": 0,
            "details": ["Error during scoring"],
            "recommendations": [],
            "ats_compatibility": "Unknown"
        }


def _generate_resume_recommendations(score: int) -> List[str]:
    """Generate recommendations based on score"""
    recommendations = []
    
    if score >= 80:
        recommendations.append("🌟 Excellent resume! Ready to apply.")
    elif score >= 60:
        recommendations.append("📝 Good resume. Consider the suggestions below.")
    else:
        recommendations.append("⚠️ Needs improvement. Follow recommendations below.")
    
    if score < 90:
        recommendations.append("• Add more quantifiable achievements (percentages, numbers, money)")
        recommendations.append("• Include relevant technical skills for the role")
        recommendations.append("• Use strong action verbs (developed, designed, led)")
    
    if score < 80:
        recommendations.append("• Ensure all contact information is present")
        recommendations.append("• Organize with clear sections (Experience, Skills, Education)")
        recommendations.append("• Use consistent formatting")
    
    if score < 60:
        recommendations.append("• Rewrite main sections with metrics and achievements")
        recommendations.append("• Add compelling job descriptions")
        recommendations.append("• Ensure readability (clear fonts, proper spacing)")
    
    return recommendations


def check_ats_compatibility(resume_text: str) -> Dict[str, Any]:
    """
    Check ATS (Applicant Tracking System) compatibility
    
    Args:
        resume_text: Extracted resume text
        
    Returns:
        dict: ATS compatibility details
    """
    try:
        issues = []
        passed_checks = []
        
        # Check for common ATS issues
        if len(resume_text) < 100:
            issues.append("Resume text is too short")
        else:
            passed_checks.append("Sufficient text content")
        
        # Check for special characters that ATS might hate
        special_chars = re.findall(r'[^a-zA-Z0-9\s\n\-().,/]', resume_text)
        if len(special_chars) > 20:
            issues.append(f"Too many special characters ({len(special_chars)})")
        else:
            passed_checks.append("Minimal special characters")
        
        # Check for keywords
        keyword_count = sum(1 for keyword in ATS_KEYWORDS["technical_skills"] 
                           if keyword.lower() in resume_text.lower())
        if keyword_count > 0:
            passed_checks.append(f"Contains relevant keywords ({keyword_count})")
        else:
            issues.append("Missing technical keywords")
        
        compatibility_score = max(0, 100 - (len(issues) * 20) + (len(passed_checks) * 15))
        
        return {
            "score": min(compatibility_score, 100),
            "passed": passed_checks,
            "issues": issues,
            "status": "Compatible ✅" if compatibility_score >= 70 else "Needs Work ⚠️" if compatibility_score >= 50 else "Poor ❌"
        }
        
    except Exception as e:
        logger.error(f"Error checking ATS compatibility: {str(e)}")
        return {
            "score": 0,
            "passed": [],
            "issues": ["Error during check"],
            "status": "Unknown"
        }
