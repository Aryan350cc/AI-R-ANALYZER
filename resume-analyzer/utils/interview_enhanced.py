"""
Enhanced Interview Preparation with AI-powered diverse questions
"""
import logging
import random
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Extensive diverse question templates by skill
TECHNICAL_QUESTIONS_TEMPLATES = [
    "Explain how you would design a scalable solution using {skill}. What are the key considerations?",
    "Describe a complex problem you solved with {skill}. Walk through your approach.",
    "How do you optimize performance in {skill} applications? Share specific techniques.",
    "What are the pitfalls of {skill} and how do you avoid them in production?",
    "Compare {skill} with alternatives. When would you choose each?",
    "Design a system that handles 1 million users using {skill}. What's your architecture?",
    "Debug a production issue related to {skill}. How would you approach it?",
    "Explain the best practices for {skill} in 2026. What's changed recently?",
    "How would you mentor someone new to {skill}? What are the key concepts?",
    "Describe your most complex {skill} project and the lessons learned.",
    "How do you test {skill} code effectively? What tools and strategies?",
    "Explain the trade-offs between different {skill} approaches you've used.",
    "How do you monitor and troubleshoot {skill} in production?",
    "What security considerations are important for {skill}?",
    "How do you handle versioning and backward compatibility in {skill}?",
]

BEHAVIORAL_QUESTIONS_TEMPLATES = [
    "Tell me about a time you had to learn a new technology under time pressure.",
    "Describe a conflict with a team member. How did you resolve it?",
    "Share an example of taking initiative beyond your job description.",
    "Tell me about a project where you failed. What did you learn?",
    "How do you handle feedback and criticism from colleagues?",
    "Describe a time you had to deliver with incomplete information.",
    "Tell me about your greatest technical achievement.",
    "How do you stay updated with rapidly changing technology?",
    "Describe a time you improved a process or system.",
    "Tell me about working with a difficult stakeholder or client.",
    "How do you approach learning new skills?",
    "Describe a time you had to meet a tight deadline.",
    "Tell me about a time you helped a colleague succeed.",
    "How do you balance code quality with delivery speed?",
    "Describe a time you had to make a technical trade-off decision.",
    "Tell me about working in a fast-paced environment.",
    "How do you handle ambiguous requirements?",
    "Describe a time you mentored someone junior.",
]

SITUATIONAL_QUESTIONS_TEMPLATES = [
    "If a critical production issue arose requiring a trade-off between losing data or downtime, what would you do?",
    "You discover your team's approach conflicts with company standards. How do you handle it?",
    "If you had to choose between meeting a deadline and quality, what's your approach?",
    "A colleague makes a significant mistake affecting the product. How do you respond?",
    "You're asked to work on a project using unfamiliar technology. What do you do?",
    "Your manager asks you to skip code reviews due to timeline pressure. What do you say?",
    "You realize your current solution won't scale. How do you approach a redesign?",
    "A stakeholder pushes back on your tech recommendations. How do you handle it?",
    "You disagree with the project architecture. When and how do you voice concerns?",
    "Your team is overwhelmed and falling behind. What do you propose?",
]

SYSTEM_DESIGN_QUESTIONS = [
    "Design a real-time notification system for {company}.",
    "How would you architect a global CDN like Cloudflare?",
    "Design an autocomplete system handling billions of searches.",
    "How would you build a system like Netflix that streams to millions?",
    "Design a real-time collaboration tool like Google Docs.",
    "How would you architect a ride-sharing app?",
    "Design a URL shortening service (like bit.ly).",
    "How would you build a feed system for a social network?",
    "Design a hotel booking system handling peak load.",
    "How would you architect a distributed cache system?",
]

ADVANCED_TIPS = {
    "preparation": [
        "Research the company's recent projects, tech stack, and company culture",
        "Prepare STAR method stories (Situation, Task, Action, Result)",
        "Practice whiteboarding problems without your IDE",
        "Mock interview yourself 2-3 times before the real one",
        "Research the interviewers on LinkedIn if possible",
        "Prepare 3-5 thoughtful questions to ask them",
    ],
    "technical_interview": [
        "Clarify requirements before coding - ask about edge cases",
        "Explain your approach and reasoning, don't just code",
        "Write pseudocode first, then implement",
        "Test with examples and edge cases as you go",
        "Discuss time/space complexity explicitly",
        "If stuck, ask for hints - interviewers appreciate the thought process",
    ],
    "system_design": [
        "Draw the architecture on whiteboard/paper clearly",
        "Start with high-level design, then drill down on details",
        "Discuss trade-offs: consistency vs availability, latency vs storage",
        "Consider scalability, reliability, monitoring from the start",
        "Ask clarifying questions about requirements and constraints",
        "Suggest improvements and discuss why you made each choice",
    ],
    "behavioral": [
        "Use specific metrics and outcomes when possible",
        "Show growth mindset and ability to learn from mistakes",
        "Highlight collaboration and communication",
        "Connect your experience to the company's needs",
        "Be authentic - don't try to be someone you're not",
        "Show enthusiasm for the role and company",
    ],
}

def generate_diverse_interview_prep(job_description: str, skills: List[str], 
                                  num_questions: int = 7) -> Dict[str, Any]:
    """
    Generate diverse, non-repetitive interview questions based on job description
    
    Args:
        job_description: Job description text
        skills: Top skills from job description
        num_questions: Number of questions to generate per category
        
    Returns:
        dict: Diverse interview preparation materials
    """
    try:
        # Shuffle all templates for variety
        random.seed(hash(job_description) % 2**32)  # Consistent but varied results
        
        # Generate technical questions - one per skill
        technical_qs = []
        for skill in skills[:min(num_questions, len(skills))]:
            template = random.choice(TECHNICAL_QUESTIONS_TEMPLATES)
            question = template.format(skill=skill.title())
            technical_qs.append(question)
        
        # Ensure diversity - pick different templates
        remaining_technical = num_questions - len(technical_qs)
        used_templates = set([q for q in technical_qs])
        for _ in range(remaining_technical):
            available = [t for t in TECHNICAL_QUESTIONS_TEMPLATES if t not in used_templates]
            if available:
                template = random.choice(available)
                question = template.format(skill=random.choice(skills).title() if skills else "technology")
                technical_qs.append(question)
                used_templates.add(template)
        
        # Behavioral questions - completely different
        behavioral_qs = random.sample(BEHAVIORAL_QUESTIONS_TEMPLATES, 
                                     min(num_questions, len(BEHAVIORAL_QUESTIONS_TEMPLATES)))
        
        # Situational questions - completely different
        situational_qs = random.sample(SITUATIONAL_QUESTIONS_TEMPLATES, 
                                      min(num_questions // 2, len(SITUATIONAL_QUESTIONS_TEMPLATES)))
        
        # System design questions for senior roles
        system_design_qs = []
        if any(level in job_description.lower() for level in ['senior', 'lead', 'architect', 'principal']):
            system_design_qs = [q.format(company="the company") for q in random.sample(SYSTEM_DESIGN_QUESTIONS, 2)]
        
        result = {
            "technical_questions": technical_qs[:num_questions],
            "behavioral_questions": behavioral_qs[:num_questions],
            "situational_questions": situational_qs[:num_questions//2],
            "system_design_questions": system_design_qs,
            "total_questions": len(technical_qs) + len(behavioral_qs) + len(situational_qs) + len(system_design_qs),
            "preparation_tips": ADVANCED_TIPS,
            "interview_checklist": _generate_interview_checklist(job_description),
            "questions_by_type": {
                "technical": len(technical_qs),
                "behavioral": len(behavioral_qs),
                "situational": len(situational_qs),
                "system_design": len(system_design_qs),
            }
        }
        
        logger.info(f"Generated {result['total_questions']} diverse interview questions")
        return result
        
    except Exception as e:
        logger.error(f"Error generating interview prep: {str(e)}")
        return {
            "technical_questions": [],
            "behavioral_questions": [],
            "situational_questions": [],
            "system_design_questions": [],
            "total_questions": 0,
            "preparation_tips": ADVANCED_TIPS,
            "interview_checklist": [],
            "questions_by_type": {}
        }


def _generate_interview_checklist(job_description: str) -> List[str]:
    """Generate a personalized pre-interview checklist"""
    checklist = [
        "✓ Research the company: mission, values, recent news",
        "✓ Understand the role requirements thoroughly",
        "✓ Prepare 3-5 specific examples using STAR method",
        "✓ Have questions ready about the role, team, and company",
        "✓ Test your internet connection and camera/microphone",
        "✓ Choose a quiet, professional location for the interview",
        "✓ Dress professionally (dress code if remote is business casual minimum)",
        "✓ Have a copy of your resume and the job description available",
        "✓ Review common algorithms and data structures (if technical role)",
        "✓ Practice talking through your solutions out loud",
        "✓ Get a good night's sleep before the interview",
        "✓ Arrive 5-10 minutes early",
    ]
    
    # Add role-specific items
    if any(word in job_description.lower() for word in ['senior', 'lead', 'architect', 'manager']):
        checklist.insert(6, "✓ Prepare to discuss leadership approach and mentoring")
        
    if any(word in job_description.lower() for word in ['startup', 'scale', 'growth']):
        checklist.insert(7, "✓ Think about scaling challenges and startup mindset")
    
    return checklist


def get_interview_tips_by_role(role_level: str) -> Dict[str, List[str]]:
    """Get interview tips specific to role level"""
    tips = ADVANCED_TIPS.copy()
    
    if role_level == "senior":
        tips["architecture_thinking"] = [
            "Think about the whole system picture, not just details",
            "Discuss trade-offs and why you made certain decisions",
            "Show how you'd mentor and guide the team",
            "Think about scalability and future growth",
        ]
    
    return tips
