"""
Cover letter generator module - Auto-generate tailored cover letters
"""
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

COVER_LETTER_TEMPLATES = {
    "formal": {
        "opening": "I am writing to express my strong interest in the {job_title} position at {company}. With my {experience_level} experience in {key_skills} and proven track record of {achievement}, I am confident I would be a valuable addition to your team.",
        "body": "In my current role, I have successfully {accomplishment}. My expertise in {technical_skills} positions me well to contribute to {company}'s {company_goal}. I am particularly drawn to this opportunity because {motivation}.",
        "closing": "I would welcome the opportunity to discuss how my skills and experience align with your needs. Thank you for considering my application.",
    },
    "technical": {
        "opening": "I am excited to apply for the {job_title} role at {company}. As a {experience_level} {specialty}, I bring hands-on expertise with {key_skills} and a proven ability to {core_competency}.",
        "body": "Throughout my career, I've focused on building scalable solutions using {technical_skills}. At {current_company}, I {specific_achievement}. I am passionate about {technical_passion} and believe my background makes me an excellent fit for {company}'s technical needs.",
        "closing": "I am enthusiastic about the possibility of contributing to {company} and would love to discuss how I can add value to your team.",
    },
    "creative": {
        "opening": "I'm thrilled to submit my application for the {job_title} position at {company}. Your company's commitment to {company_values} resonates deeply with me, and I'm confident my {key_skills} skills can make a meaningful impact.",
        "body": "Throughout my career, I've been driven by a passion for {passion}. By combining my expertise in {technical_skills} with my commitment to {soft_skills}, I've achieved {achievement}. I'm particularly excited about {opportunity} at {company}.",
        "closing": "I'd love to explore how I can contribute to {company}'s success. Looking forward to connecting!",
    },
}

def generate_cover_letter(job_title: str, company: str, your_name: str, 
                         matched_skills: list, key_achievement: str,
                         experience_level: str = "mid-level", 
                         style: str = "formal") -> Dict[str, Any]:
    """
    Generate a tailored cover letter
    
    Args:
        job_title: Target job title
        company: Company name
        your_name: Your name
        matched_skills: Skills you have that match the job
        key_achievement: Your proudest achievement/accomplishment
        experience_level: Your experience level
        style: Cover letter style (formal/technical/creative)
        
    Returns:
        dict: Generated cover letter and variants
    """
    try:
        template = COVER_LETTER_TEMPLATES.get(style, COVER_LETTER_TEMPLATES["formal"])
        
        # Prepare variables for template
        skills_str = ", ".join(matched_skills[:5])
        
        variables = {
            "job_title": job_title,
            "company": company,
            "your_name": your_name,
            "experience_level": experience_level,
            "key_skills": skills_str,
            "achievement": key_achievement,
            "technical_skills": skills_str,
            "current_company": "[Your Current/Recent Company]",
            "specific_achievement": key_achievement,
            "company_goal": "[Company Goal/Mission]",
            "motivation": "[Your motivation for joining]",
            "specialty": job_title.split()[0] if job_title else "developer",
            "core_competency": key_achievement,
            "technical_passion": "building scalable solutions" if "backend" in job_title.lower() else "creating intuitive interfaces" if "frontend" in job_title.lower() else "solving complex problems",
            "company_values": "[Company Values]",
            "passion": "technology and innovation",
            "soft_skills": "collaboration and communication",
            "opportunity": "this role",
        }
        
        # Generate cover letter sections
        opening = template["opening"].format(**variables)
        body = template["body"].format(**variables)
        closing = template["closing"].format(**variables)
        
        full_letter = f"{opening}\n\n{body}\n\n{closing}"
        
        result = {
            "full_letter": full_letter,
            "opening": opening,
            "body": body,
            "closing": closing,
            "style": style,
            "personalization_tips": _get_personalization_tips(job_title, company),
            "editing_notes": _get_editing_notes(matched_skills),
        }
        
        logger.info(f"Generated cover letter for {job_title} at {company}")
        return result
        
    except Exception as e:
        logger.error(f"Error generating cover letter: {str(e)}")
        return {
            "full_letter": "",
            "opening": "",
            "body": "",
            "closing": "",
            "style": style,
            "personalization_tips": [],
            "editing_notes": [],
        }


def _get_personalization_tips(job_title: str, company: str) -> list:
    """Get personalization tips for cover letter"""
    tips = [
        f"❗ Replace '[Company Goal/Mission]' with actual info about {company}",
        "❗ Research 2-3 specific projects or initiatives at the company",
        "❗ Personalize the 'motivation for joining' section",
        f"❗ Mention specific technologies from the {job_title} job posting",
        "❗ Keep to one page (3-4 paragraphs)",
    ]
    return tips


def _get_editing_notes(matched_skills: list) -> list:
    """Get editing recommendations"""
    notes = []
    if len(matched_skills) > 0:
        notes.append(f"✅ Great match! You have {len(matched_skills)} required skills")
    notes.append("📝 Use active voice and specific examples")
    notes.append("📝 Show enthusiasm without being over the top")
    notes.append("📝 Proofread carefully - no typos!")
    return notes
