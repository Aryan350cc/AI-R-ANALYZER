"""
LinkedIn optimizer module - LinkedIn profile optimization recommendations
"""
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

# LinkedIn profile optimization guidelines
LINKEDIN_HEADLINE_TEMPLATES = {
    "developer": "{level} {specialty} Developer | {skills} | {goal}",
    "engineer": "{level} {specialty} Engineer | Expert in {skills} | {goal}",
    "architect": "{specialty} Architect | Designing {domain} Solutions | {goal}",
    "lead": "{specialty} Team Lead | {skills} Expert | Mentoring {teamsize} Engineers",
    "manager": "Engineering Manager | Building High-Performance Teams | {domain}",
}

# Summary tips
SUMMARY_TIPS = [
    "Keep it 2-3 sentences max",
    "Lead with your strongest achievement",
    "Include keywords for searchability",
    "Add a call-to-action (e.g., 'Open to opportunities')",
    "Use bullet points for quick scanning",
]

# Profile completeness checklist
PROFILE_COMPLETENESS = {
    "profile_photo": 20,
    "headline": 10,
    "summary": 15,
    "experience": 25,
    "skills": 15,
    "endorsements": 10,
    "recommendations": 5,
}

def optimize_linkedin_profile(job_title: str, skills: List[str], experience_years: int,
                            key_achievement: str) -> Dict[str, Any]:
    """
    Generate LinkedIn profile optimization recommendations
    
    Args:
        job_title: Your target job title
        skills: Your key skills
        experience_years: Years of experience
        key_achievement: Your key achievement
        
    Returns:
        dict: LinkedIn optimization recommendations
    """
    try:
        # Determine level
        if experience_years < 2:
            level = "Junior"
        elif experience_years < 5:
            level = "Mid-level"
        elif experience_years < 10:
            level = "Senior"
        else:
            level = "Principal/Lead"
        
        specialty = job_title.split()[0] if job_title else "Software"
        skills_str = ", ".join(skills[:3])
        
        # Generate headline variants
        headlines = [
            LINKEDIN_HEADLINE_TEMPLATES["developer"].format(
                level=level,
                specialty=specialty,
                skills=skills_str,
                goal="Solving Complex Problems"
            ),
            LINKEDIN_HEADLINE_TEMPLATES["engineer"].format(
                level=level,
                specialty=specialty,
                skills=skills_str,
                goal="Innovation & Excellence"
            ),
            f"{level} {specialty} | {skills_str} | Building Solutions That Matter",
        ]
        
        # Generate summary recommendations
        summary_recommendations = _generate_summary(level, specialty, skills, key_achievement)
        
        # Skills optimization
        skills_optimization = _optimize_skills(skills)
        
        # Profile completeness
        completeness_checklist = _get_completeness_checklist()
        
        result = {
            "headline_suggestions": headlines,
            "summary_recommendations": summary_recommendations,
            "skills_optimization": skills_optimization,
            "profile_completeness": completeness_checklist,
            "endorsement_strategy": _get_endorsement_strategy(skills),
            "recommendations_strategy": _get_recommendations_strategy(),
            "optimization_tips": _get_optimization_tips(level),
            "profile_score": _calculate_profile_score(),
        }
        
        logger.info(f"Generated LinkedIn optimization for {job_title}")
        return result
        
    except Exception as e:
        logger.error(f"Error optimizing LinkedIn: {str(e)}")
        return {
            "headline_suggestions": [],
            "summary_recommendations": [],
            "skills_optimization": {},
            "profile_completeness": {},
            "endorsement_strategy": [],
            "recommendations_strategy": [],
            "optimization_tips": [],
            "profile_score": 0,
        }


def _generate_summary(level: str, specialty: str, skills: List[str], achievement: str) -> Dict[str, Any]:
    """Generate summary recommendations"""
    skills_str = ", ".join(skills[:5])
    
    return {
        "template": f"Passionate {level.lower()} {specialty} with expertise in {skills_str}. "
                   f"{achievement}. "
                   f"Open to opportunities in innovative {specialty.lower()} roles.",
        "tips": SUMMARY_TIPS,
        "key_elements": [
            f"✅ Lead with your seniority: '{level} {specialty}'",
            f"✅ Highlight top skills: {skills_str}",
            f"✅ Include achievement: '{achievement}'",
            "✅ Add CTA: 'Open to opportunities' or 'Let's connect'",
            "✅ Keep it 150-200 words max",
        ]
    }


def _optimize_skills(skills: List[str]) -> Dict[str, Any]:
    """Get skills optimization recommendations"""
    priority_skills = skills[:10]  # Top 10
    
    return {
        "current_skills": priority_skills,
        "reorder_recommendation": "Move your strongest/most relevant skills to the top",
        "add_more": "❗ LinkedIn recommends 15-20 skills",
        "endorsement_strategy": f"Focus on getting endorsements for: {', '.join(priority_skills[:5])}",
        "skills_tips": [
            "✅ Pin your top 3 most relevant skills",
            "✅ Regularly update skills as you learn new ones",
            "✅ Remove obsolete or rarely used skills",
            "✅ Match skills to job descriptions you're interested in",
        ]
    }


def _get_endorsement_strategy(skills: List[str]) -> List[str]:
    """Get strategy for endorsements"""
    return [
        f"🎯 Request endorsements for: {', '.join(skills[:3])}",
        "🤝 Endorse connections' skills to get endorsements in return",
        "📌 Pin your 3 strongest skills for visibility",
        "💼 Ask previous colleagues to endorse you",
        "📊 Regularly update based on recent projects",
    ]


def _get_recommendations_strategy() -> List[str]:
    """Get strategy for getting recommendations"""
    return [
        "⭐ Ask for 2-3 recommendations from recent managers/colleagues",
        "⭐ Offer to write recommendations first",
        "✍️ Suggest specific projects to highlight in recommendations",
        "📝 Keep recommendations visible on your profile",
        "🔄 Refresh every 6-12 months with new recommendations",
    ]


def _get_completeness_checklist() -> Dict[str, dict]:
    """Get profile completeness checklist"""
    return {
        item: {"weight": pct, "status": "⚠️ Incomplete", "tips": _get_item_tips(item)}
        for item, pct in PROFILE_COMPLETENESS.items()
    }


def _get_item_tips(item: str) -> List[str]:
    """Get tips for specific profile items"""
    tips = {
        "profile_photo": [
            "Use a professional headshot",
            "Good lighting, clear face, professional background",
            "Smile naturally - approachable is key",
        ],
        "headline": [
            "Include job title + key skills",
            "Use keywords for searchability",
            "Show your value, not just title",
        ],
        "summary": [
            "Tell your professional story",
            "Include achievements and impact",
            "Add a call-to-action",
        ],
        "experience": [
            "List all relevant roles",
            "Use bullet points for achievements",
            "Quantify results with metrics",
        ],
        "skills": [
            "List 15-20 relevant skills",
            "Put strongest skills first",
            "Regularly update based on roles",
        ],
        "endorsements": [
            "Get peers to endorse your skills",
            "Return endorsements to build reciprocity",
            "Focus on top 10 endorsements",
        ],
        "recommendations": [
            "Request from managers and colleagues",
            "Provide specific projects to highlight",
            "Aim for at least 2-3 recommendations",
        ],
    }
    return tips.get(item, ["No specific tips"])


def _get_optimization_tips(level: str) -> List[str]:
    """Get level-specific optimization tips"""
    tips = [
        "🔍 Use keywords candidates search for in your industry",
        "📱 Optimize for mobile - many recruiters browse on phones",
        "🎯 Update your profile after each major accomplishment",
        "🌐 Include a link to your portfolio or GitHub",
        "📧 Set your 'Open to offers' status to 'Open to opportunities'",
    ]
    
    if level == "Senior":
        tips.extend([
            "👥 Engage with industry content to boost visibility",
            "🏆 Highlight leadership and mentoring experience",
        ])
    
    return tips


def _calculate_profile_score() -> int:
    """Calculate overall profile score"""
    total_weight = sum(PROFILE_COMPLETENESS.values())
    # Assuming 30% completion on average
    return int((30 / 100) * total_weight)
