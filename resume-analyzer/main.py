"""
Core pipeline controller for resume analysis
"""
from utils.parser import extract_text
from utils.preprocess import clean_text
from utils.skills import extract_skills, load_skills
from models.similarity import compute_similarity
import os
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def load_skills_list(skills_file=None):
    """Load skills list from file"""
    if skills_file is None:
        skills_file = os.path.join(os.path.dirname(__file__), 'data', 'skills_list.txt')
    return load_skills(skills_file)


def analyze_resume(pdf_file, jd_text, skills_list=None):
    """
    Main analysis function - combines all components in a single pipeline
    
    Args:
        pdf_file: PDF file path or file-like object
        jd_text: Job description text (string)
        skills_list: List of skills to match against (optional)
        
    Returns:
        dict: Analysis results including:
            - score: Similarity percentage (0-100)
            - resume_skills: Skills found in resume
            - missing_skills: Skills in JD but not in resume
            - all_jd_skills: All skills found in job description
            - matched_count: Number of matched skills
            - missing_count: Number of missing skills
    """
    try:
        logger.info("Starting resume analysis...")
        
        # Validate inputs
        if not pdf_file:
            raise ValueError("Resume file is required")
        if not jd_text or not jd_text.strip():
            raise ValueError("Job description text is required")
        
        # Load default skills list if not provided
        if skills_list is None:
            logger.info("Loading default skills list...")
            skills_list = load_skills_list()
        
        logger.info(f"Loaded {len(skills_list)} skills from database")
        
        # Extract text from PDF resume
        logger.info("Extracting text from PDF resume...")
        raw_resume_text = extract_text(pdf_file)
        
        if not raw_resume_text.strip():
            raise ValueError("Could not extract text from PDF. Please ensure the PDF contains readable text.")
        
        logger.info(f"Extracted {len(raw_resume_text)} characters from resume")
        
        # Clean both texts
        logger.info("Preprocessing texts...")
        clean_resume = clean_text(raw_resume_text)
        clean_jd = clean_text(jd_text)
        
        # Extract skills from both
        logger.info("Extracting skills...")
        resume_skills = extract_skills(clean_resume, skills_list)
        jd_skills = extract_skills(clean_jd, skills_list)
        
        logger.info(f"Found {len(resume_skills)} skills in resume, {len(jd_skills)} in job description")
        
        # Calculate similarity score (0-100)
        logger.info("Computing similarity score...")
        similarity_score = compute_similarity(clean_resume, clean_jd)
        
        # Find missing skills
        resume_skills_set = set(resume_skills)
        jd_skills_set = set(jd_skills)
        missing_skills = list(jd_skills_set - resume_skills_set)
        matched_skills = list(resume_skills_set.intersection(jd_skills_set))
        
        logger.info(f"Analysis complete: {len(matched_skills)} matched, {len(missing_skills)} missing")
        
        result = {
            "score": similarity_score,
            "resume_skills": resume_skills,
            "missing_skills": missing_skills,
            "all_jd_skills": jd_skills,
            "matched_skills": matched_skills,
            "matched_count": len(matched_skills),
            "missing_count": len(missing_skills),
            "total_jd_skills": len(jd_skills),
            "resume_text": clean_resume[:1000],  # Include first 1000 chars for debugging
        }
        
        return result
        
    except ValueError as ve:
        logger.error(f"Validation error: {str(ve)}")
        raise
    except Exception as e:
        logger.error(f"Error during resume analysis: {str(e)}", exc_info=True)
        raise
    
    # Calculate similarity score (0-100)
    similarity_score = compute_similarity(clean_resume, clean_jd)
    
    # Find missing skills
    resume_skills_set = set(resume_skills)
    jd_skills_set = set(jd_skills)
    missing_skills = list(jd_skills_set - resume_skills_set)
    matched_skills = list(resume_skills_set.intersection(jd_skills_set))
    
    return {
        "score": similarity_score,
        "resume_skills": resume_skills,
        "missing_skills": missing_skills,
        "all_jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "matched_count": len(matched_skills),
        "missing_count": len(missing_skills),
        "total_jd_skills": len(jd_skills),
        "resume_text": clean_resume[:1000],  # Include first 1000 chars for debugging
    }


# Legacy class interface for backward compatibility
class ResumeAnalyzerPipeline:
    """Main orchestrator for resume analysis"""
    
    def __init__(self):
        self.skills_list = load_skills_list()
    
    def analyze(self, resume_file, jd_input):
        """Analyze resume against job description"""
        # Handle file-like objects
        if isinstance(jd_input, str):
            jd_text = jd_input
        else:
            jd_text = jd_input.read().decode('utf-8')
        
        result = analyze_resume(resume_file, jd_text, self.skills_list)
        
        # Convert to legacy format
        return {
            'similarity_score': result['score'] / 100,  # Convert back to 0-1 scale
            'matched_skills': result['matched_skills'],
            'matched_skills_count': result['matched_count'],
            'missing_skills': result['missing_skills'],
            'missing_skills_count': result['missing_count'],
            'jd_skills': result['all_jd_skills'],
        }


if __name__ == "__main__":
    print("Resume Analyzer Pipeline ready")
