"""
Interview preparation module - Generate mock interview questions and tips
"""
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Interview question templates by category
INTERVIEW_QUESTIONS = {
    "technical": [
        "Describe a complex {skill} project you built. What challenges did you face?",
        "How do you optimize {skill} applications for performance?",
        "Explain how you would debug a {skill} related issue in production.",
        "Walk me through your experience with {skill} frameworks.",
        "What are the best practices for {skill} development?",
        "How do you test {skill} code? What tools do you use?",
    ],
    "behavioral": [
        "Tell me about a time you had to learn a new technology quickly.",
        "Describe a conflict with a teammate and how you resolved it.",
        "Tell me about your greatest achievement in your previous role.",
        "How do you handle tight deadlines and high pressure?",
        "Describe a time you failed. What did you learn?",
        "How do you stay updated with technology trends?",
        "Tell me about a time you improved a process or system.",
        "How do you approach problem-solving?",
    ],
    "situational": [
        "If you had to choose between quality and speed, what would you prioritize?",
        "How would you approach a project with unclear requirements?",
        "What would you do if you realized you made a mistake in production?",
        "How do you handle working with difficult team members?",
        "Describe how you would mentor a junior developer.",
    ],
}

# Sample answers by skill level
SAMPLE_ANSWERS = {
    "junior": "I have foundational knowledge and have worked on small to medium projects. I'm eager to learn and grow in this area.",
    "mid": "I have 3-5 years of experience and have led features/projects. I'm comfortable with complex implementations and mentoring.",
    "senior": "I have 7+ years of experience, leading architecture decisions. I can mentor teams and drive technical excellence.",
}

# Interview tips by common scenarios
INTERVIEW_TIPS = {
    "whiteboard_coding": [
        "Talk through your approach before coding",
        "Ask clarifying questions about requirements",
        "Start with a simple solution, then optimize",
        "Mention time and space complexity",
        "Test your code with examples",
    ],
    "system_design": [
        "Ask about requirements and scale upfront",
        "Draw diagrams of your architecture",
        "Discuss trade-offs between options",
        "Mention database choices and why",
        "Talk about caching, CDN, and load balancing",
    ],
    "behavioral": [
        "Use the STAR method (Situation, Task, Action, Result)",
        "Provide specific metrics and outcomes",
        "Show problem-solving and teamwork",
        "Discuss what you learned",
        "Be honest about challenges",
    ],
    "technical": [
        "Explain your reasoning clearly",
        "Discuss trade-offs of different approaches",
        "Mention best practices and tools",
        "Provide real-world examples",
        "Ask follow-up questions to clarify",
    ],
}

def generate_interview_questions(job_description: str, skills: List[str], num_questions: int = 5) -> Dict[str, Any]:
    """
    Generate mock interview questions based on job description
    
    Args:
        job_description: Job description text
        skills: Skills from job description
        num_questions: Number of questions to generate
        
    Returns:
        dict: Interview questions organized by type
    """
    try:
        jd_lower = job_description.lower()
        
        # Generate technical questions based on skills
        technical_qs = []
        for skill in skills[:5]:  # Top 5 skills
            for q in INTERVIEW_QUESTIONS["technical"][:3]:
                technical_qs.append(q.format(skill=skill.title()))
        
        # Behavioral questions
        behavioral_qs = INTERVIEW_QUESTIONS["behavioral"][:num_questions]
        
        # Situational questions
        situational_qs = INTERVIEW_QUESTIONS["situational"][:num_questions]
        
        result = {
            "technical_questions": technical_qs[:num_questions],
            "behavioral_questions": behavioral_qs,
            "situational_questions": situational_qs,
            "total_questions": len(technical_qs[:num_questions]) + len(behavioral_qs) + len(situational_qs),
            "interview_tips": {
                "whiteboard": INTERVIEW_TIPS["whiteboard_coding"],
                "system_design": INTERVIEW_TIPS["system_design"],
                "behavioral": INTERVIEW_TIPS["behavioral"],
                "technical": INTERVIEW_TIPS["technical"],
            }
        }
        
        logger.info(f"Generated {result['total_questions']} interview questions")
        return result
        
    except Exception as e:
        logger.error(f"Error generating interview questions: {str(e)}")
        return {
            "technical_questions": [],
            "behavioral_questions": [],
            "situational_questions": [],
            "total_questions": 0,
            "interview_tips": {}
        }


def get_interview_tips_by_type(interview_type: str) -> List[str]:
    """Get interview tips for a specific type"""
    return INTERVIEW_TIPS.get(interview_type, [])


def get_sample_answer(seniority: str) -> str:
    """Get sample answer based on seniority level"""
    return SAMPLE_ANSWERS.get(seniority, SAMPLE_ANSWERS["mid"])
