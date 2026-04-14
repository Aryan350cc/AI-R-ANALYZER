"""
AI-Powered Cover Letter Generator with advanced personalization
"""
import logging
import random
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

# AI-powered sentence builders
OPENING_STATEMENTS = {
    "startup": [
        "I'm excited about the opportunity to contribute to {company}'s mission of {mission}.",
        "Your company's innovative approach to {domain} resonates with my passion for {passion}.",
        "I've been following {company}'s growth and am thrilled to apply for the {role} position.",
    ],
    "enterprise": [
        "With {years} years of experience in {domain}, I'm well-positioned to make an immediate impact at {company}.",
        "I'm impressed by {company}'s commitment to {value} and excited to apply my {strength} to your team.",
        "My background in {skills} aligns perfectly with the {role} role at {company}.",
    ],
    "scale_up": [
        "I'm drawn to {company}'s rapid growth and the opportunity to scale {domain} solutions.",
        "Your focus on {focus_area} matches my expertise in {expertise}.",
        "I'm excited to help {company} achieve its ambitious goals in {domain}.",
    ],
}

BODY_ACHIEVEMENTS = {
    "technical": [
        "I've architected {achievement} that {result}, resulting in {metric}.",
        "My work with {skill} enabled {team_size} engineers to {outcome}.",
        "I designed a system that processes {scale} and achieves {performance}.",
        "Through my efforts in {area}, I've delivered {deliverable} that {impact}.",
    ],
    "leadership": [
        "I've led a team of {team_size} engineers, growing from {start} to {end}.",
        "My mentorship approach has helped {number} junior developers advance their careers.",
        "I've established {initiative} that improved team productivity by {percentage}.",
    ],
    "business": [
        "My contributions led to {business_result}, contributing ${value} in {metric}.",
        "I've worked with {stakeholders} to deliver {project}, exceeding {goal}.",
        "My {role} resulted in {users} users/customers adopting {product}.",
    ],
}

CLOSING_STATEMENTS = [
    "I'm eager to bring my {strength} and {skill} to {company} and contribute to your team's success.",
    "I'd love to discuss how my experience aligns with your needs. Thank you for considering my application.",
    "I'm confident I can make meaningful contributions to {company}. Looking forward to talking soon.",
    "I'm excited about the possibility of growing with {company}. Let's connect soon!",
    "I believe my background makes me an excellent fit for this role. I'm ready to make an impact.",
]

def generate_ai_cover_letter(job_description: str, company: str, your_name: str,
                           matched_skills: List[str], missing_skills: List[str],
                           key_achievement: str, experience_level: str = "mid",
                           company_mission: str = "") -> Dict[str, Any]:
    """
    Generate AI-powered personalized cover letter
    
    Args:
        job_description: Full job description text
        company: Company name
        your_name: Your name
        matched_skills: Skills you have
        missing_skills: Skills you're developing
        key_achievement: Your key achievement
        experience_level: Your level (junior/mid/senior)
        company_mission: Company mission/values (optional)
        
    Returns:
        dict: AI-generated cover letter with variants
    """
    try:
        # Analyze job description to extract context
        jd_lower = job_description.lower()
        
        # Detect company type
        company_type = "scale_up"
        if any(word in jd_lower for word in ["startup", "early stage", "series a"]):
            company_type = "startup"
        elif any(word in jd_lower for word in ["fortune 500", "enterprise", "multinational"]):
            company_type = "enterprise"
        
        # Extract domain
        domain = _extract_domain(job_description)
        
        # Build variables for AI sentences
        variables = {
            "company": company,
            "role": job_description.split('\n')[0] if job_description else "Senior Developer",
            "years": "5+" if experience_level == "senior" else "3+" if experience_level == "mid" else "1-2",
            "domain": domain,
            "passion": "building scalable systems" if "backend" in domain else "creating beautiful UIs" if "frontend" in domain else "solving complex problems",
            "mission": company_mission or "transforming the industry",
            "strength": matched_skills[0].title() if matched_skills else "technical expertise",
            "skills": ", ".join(matched_skills[:3]),
            "skill": matched_skills[0].title() if matched_skills else "technology",
            "expertise": domain,
            "value": "innovation" if "startup" in company_type else "excellence",
            "focus_area": _extract_focus_area(job_description),
            "achievement": key_achievement,
            "result": "delivered value to stakeholders",
            "metric": "20% improvement",
            "team_size": "5-8" if experience_level == "senior" else "2-3",
            "scale": "1M+ requests/day",
            "performance": "99.99% uptime",
            "outcome": "deliver faster",
            "number": "10+" if experience_level == "senior" else "3-5",
            "percentage": "40%",
            "business_result": "exceeded targets",
            "stakeholders": "cross-functional teams",
            "project": "major initiative",
            "users": "100k+",
            "product": "solution",
        }
        
        # Generate multiple variants
        opening = _generate_ai_sentence(OPENING_STATEMENTS.get(company_type, []), variables)
        
        body_achievements = BODY_ACHIEVEMENTS.get(
            "leadership" if experience_level == "senior" else "technical"
        )
        body = _generate_ai_sentence(body_achievements, variables)
        
        closing = _generate_ai_sentence(CLOSING_STATEMENTS, variables)
        
        # Build full letter
        full_letter = f"{opening}\n\n{body}\n\n{closing}"
        
        # Generate alternative versions
        alt_body = _generate_ai_sentence(BODY_ACHIEVEMENTS["business"], variables)
        alternative_letter = f"{opening}\n\n{alt_body}\n\n{closing}"
        
        result = {
            "primary_letter": full_letter,
            "alternative_letter": alternative_letter,
            "opening": opening,
            "body": body,
            "closing": closing,
            "company_type": company_type,
            "tone": _detect_tone(company_type),
            "personalization_score": _calculate_personalization_score(
                matched_skills, missing_skills, key_achievement
            ),
            "ai_suggestions": _generate_ai_suggestions(
                job_description, matched_skills, missing_skills, experience_level
            ),
            "dos_and_donts": _get_cover_letter_dos_donts(),
            "keywords_to_include": _extract_keywords(job_description),
        }
        
        logger.info(f"Generated AI cover letter for {company}")
        return result
        
    except Exception as e:
        logger.error(f"Error generating AI cover letter: {str(e)}")
        return {
            "primary_letter": "",
            "alternative_letter": "",
            "opening": "",
            "body": "",
            "closing": "",
            "company_type": "",
            "tone": "",
            "personalization_score": 0,
            "ai_suggestions": [],
            "dos_and_donts": {},
            "keywords_to_include": [],
        }


def _generate_ai_sentence(templates: List[str], variables: Dict) -> str:
    """Generate AI sentence from templates with variables"""
    try:
        template = random.choice(templates) if templates else "{company} is great"
        return template.format(**variables)
    except KeyError as e:
        return f"I'm excited about the opportunity at {variables.get('company', 'the company')}"


def _extract_domain(job_description: str) -> str:
    """Extract technical domain from job description"""
    domains = {
        "frontend": ["react", "vue", "angular", "ui", "web", "javascript"],
        "backend": ["api", "server", "database", "python", "java", "microservice"],
        "fullstack": ["fullstack", "mern", "mean"],
        "data": ["data", "ml", "ai", "analytics"],
        "devops": ["devops", "kubernetes", "docker", "infrastructure"],
        "cloud": ["aws", "azure", "gcp", "cloud"],
    }
    
    jd_lower = job_description.lower()
    for domain, keywords in domains.items():
        if any(keyword in jd_lower for keyword in keywords):
            return domain.replace("_", " ").title()
    
    return "Technology"


def _extract_focus_area(job_description: str) -> str:
    """Extract focus area from job description"""
    if "scalability" in job_description.lower():
        return "building scalable systems"
    elif "performance" in job_description.lower():
        return "optimizing performance"
    elif "security" in job_description.lower():
        return "ensuring security"
    elif "machine learning" in job_description.lower():
        return "applying ML solutions"
    else:
        return "delivering quality solutions"


def _detect_tone(company_type: str) -> str:
    """Detect appropriate tone for company type"""
    if company_type == "startup":
        return "Enthusiastic, innovative, driven"
    elif company_type == "enterprise":
        return "Professional, strategic, impact-focused"
    else:
        return "Ambitious, collaborative, growth-oriented"


def _calculate_personalization_score(matched: List[str], missing: List[str], achievement: str) -> int:
    """Calculate how personalized the letter is"""
    score = 50  # Base score
    
    if len(matched) >= 5:
        score += 20
    if len(missing) <= 3:
        score += 15
    if achievement and len(achievement) > 20:
        score += 15
    
    return min(score, 100)


def _generate_ai_suggestions(job_description: str, matched: List[str], 
                            missing: List[str], level: str) -> List[str]:
    """Generate AI suggestions to strengthen cover letter"""
    suggestions = []
    
    if len(matched) >= 6:
        suggestions.append("✨ You have excellent match! Emphasize your strongest 3-4 skills.")
    elif len(matched) >= 4:
        suggestions.append("✨ Good match. Focus on how quickly you can learn missing skills.")
    else:
        suggestions.append("⚠️ Consider explaining your learning approach for missing skills.")
    
    if level == "senior":
        suggestions.append("💡 Highlight leadership and mentoring experience.")
    
    if "scale" in job_description.lower() or "growth" in job_description.lower():
        suggestions.append("📈 Emphasize scalability thinking and growth mindset.")
    
    suggestions.append("✓ Mention specific company projects/products you admire.")
    
    return suggestions


def _get_cover_letter_dos_donts() -> Dict[str, List[str]]:
    """Get cover letter best practices"""
    return {
        "dos": [
            "✓ Address specific achievements with metrics",
            "✓ Research company and mention specific projects",
            "✓ Show genuine enthusiasm for the role",
            "✓ Keep to one page (3-4 paragraphs)",
            "✓ Use action verbs and strong language",
            "✓ Personalize each letter - don't use templates blindly",
        ],
        "donts": [
            "✗ Generic greetings like 'To Whom It May Concern'",
            "✗ Repeating your resume word-for-word",
            "✗ Focusing too much on what you want vs what you'll contribute",
            "✗ Typos or grammatical errors",
            "✗ More than one page or less than 3 paragraphs",
            "✗ Weak closing - always ask for next steps",
        ]
    }


def _extract_keywords(job_description: str) -> List[str]:
    """Extract important keywords from job description"""
    keywords = []
    important_words = [
        "experience", "knowledge", "expertise", "skill", "technology",
        "lead", "architect", "design", "implement", "manage"
    ]
    
    jd_words = job_description.lower().split()
    for word in important_words:
        if word in jd_words:
            keywords.append(word.title())
    
    # Add job-specific keywords
    if "kubernetes" in job_description.lower():
        keywords.append("Kubernetes")
    if "aws" in job_description.lower():
        keywords.append("AWS")
    if "machine learning" in job_description.lower():
        keywords.append("Machine Learning")
    
    return keywords[:10]
