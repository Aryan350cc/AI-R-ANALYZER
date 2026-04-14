import streamlit as st
from main import analyze_resume
from utils.ai_suggestions import get_ai_suggestions, get_category_recommendations
from utils.skills import load_skills, save_custom_skill
from utils.interview_enhanced import generate_diverse_interview_prep, get_interview_tips_by_role
from utils.learning_enhanced import generate_advanced_learning_roadmap
from utils.resume_score import score_resume_format, check_ats_compatibility
from utils.salary_predictor import predict_salary, compare_roles
from utils.certifications import get_recommended_certifications
from utils.portfolio_projects import get_portfolio_suggestions
from utils.cover_letter_ai import generate_ai_cover_letter
from utils.market_insights import get_market_insights
from utils.linkedin_optimizer import optimize_linkedin_profile
import json
import pandas as pd
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

st.set_page_config(page_title="Resume Analyzer - AI Powered", layout="wide", initial_sidebar_state="expanded")

# Extraordinary Modern CSS with Gradients & Animations
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding-top: 0;
    }
    
    [data-testid="stHeader"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Modern Hero Section */
    .hero-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
        animation: fadeInDown 0.6s ease-out;
    }
    
    /* Modern Title */
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        margin: 0;
        background: linear-gradient(135deg, #ffffff 0%, #e0e0ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        font-weight: 300;
        margin-top: 0.5rem;
        opacity: 0.95;
        letter-spacing: 0.5px;
    }
    
    /* Premium Metric Cards */
    .metric-card-premium {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9ff 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid rgba(102, 126, 234, 0.1);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.1);
        transition: all 0.3s ease;
    }
    
    .metric-card-premium:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.2);
    }
    
    /* Gradient text */
    .gradient-text {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Modern Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3) !important;
    }
    
    /* Modern Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(135deg, #f0f2f6 0%, #e8ebf5 100%);
        border-radius: 10px !important;
        border: none !important;
        padding: 0.75rem 1.5rem !important;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
    }
    
    /* Modern Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f5f7fa 0%, #e8ebf5 100%);
    }
    
    /* Skill Pills */
    .skill-pill {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        margin: 0.3rem;
        font-size: 0.9rem;
        font-weight: 600;
    }
    
    .skill-pill-missing {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .content-section {
        animation: slideInUp 0.6s ease-out;
    }
    
    /* Progress Bar Styling */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, #667eea 0%, transparent 50%, #667eea 100%);
        margin: 2rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Hero Section with Outstanding Design
st.markdown("""
<div class="hero-container">
    <h1 class="hero-title">✨ AI Resume Analyzer</h1>
    <p class="hero-subtitle">🚀 Unlock Your Career Potential | Match Your Skills | Land Your Dream Job</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state for real-time analysis
if 'last_analysis' not in st.session_state:
    st.session_state.last_analysis = None
if 'resume_file' not in st.session_state:
    st.session_state.resume_file = None

# Modern Sidebar with Enhanced Design
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                   -webkit-background-clip: text;
                   -webkit-text-fill-color: transparent;
                   background-clip: text;">
            ⚙️ Smart Setup
        </h2>
        <p style="color: #666; font-size: 0.9rem; margin-top: -1rem;">Upload & Configure Your Profile</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Resume upload with styling
    st.markdown("### 📄 Step 1: Your Resume")
    resume_file = st.file_uploader("Upload Resume (PDF)", type="pdf", key="resume", 
                                    help="📁 Select your PDF resume file")
    
    if resume_file:
        st.success(f"✅ Resume uploaded: {resume_file.name}")
    
    # Job Description input
    st.markdown("### 💼 Step 2: Job Description")
    jd_input_type = st.radio("Choose input method:", ["Paste Text", "Upload File"], 
                             help="🎯 Select how you want to provide the job description")
    
    jd_text = None
    if jd_input_type == "Upload File":
        jd_file = st.file_uploader("Upload Job Description (TXT)", type="txt", key="jd_file")
        if jd_file:
            jd_text = jd_file.read().decode('utf-8')
            st.success(f"✅ File loaded: {jd_file.name}")
    else:
        jd_text = st.text_area(
            "Paste job description, requirements, or skills:",
            height=200,
            placeholder="💬 Paste the complete job description here...",
            key="jd_textarea"
        )
    
    # Quick info section
    st.markdown("---")
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
                padding: 1rem;
                border-radius: 10px;
                border-left: 4px solid #667eea;">
        <p style="font-size: 0.85rem; margin: 0;">
            <strong>💡 Pro Tip:</strong> Upload a detailed job description for better skill matching and AI insights.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Main analysis - Real-time as you type
if resume_file and jd_text:
    try:
        logger.info("Starting analysis...")
        # Perform analysis
        result = analyze_resume(resume_file, jd_text)
        st.session_state.last_analysis = result
        logger.info("Analysis completed successfully")
        
        # Modern Results Dashboard Header
        st.markdown("""
        <div class="hero-container" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem;">
            <h2 style="color: white; margin: 0; font-size: 2rem;">📊 Your Analysis Results</h2>
            <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">Comprehensive skill matching & career insights</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Metrics row - Stunning Dashboard
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            match_score = result['score']
            if match_score >= 80:
                icon = "🟢"
            elif match_score >= 60:
                icon = "🟡"
            else:
                icon = "🔴"
            st.markdown(f"""
            <div class="metric-card-premium">
                <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">{icon} Match Score</h3>
                <h1 style="margin: 0; font-size: 2.5rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       background-clip: text;">{result['score']:.1f}%</h1>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.85rem; color: #999;">Overall Match</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card-premium">
                <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">✅ Matched Skills</h3>
                <h1 style="margin: 0; font-size: 2.5rem; color: #10b981;">{result['matched_count']}</h1>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.85rem; color: #999;">What you have</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card-premium">
                <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">❌ Missing Skills</h3>
                <h1 style="margin: 0; font-size: 2.5rem; color: #f59e0b;">{result['missing_count']}</h1>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.85rem; color: #999;">To develop</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card-premium">
                <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">📋 Total Required</h3>
                <h1 style="margin: 0; font-size: 2.5rem; color: #667eea;">{result['total_jd_skills']}</h1>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.85rem; color: #999;">Job skills</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Quick Action Buttons
        st.markdown("<div class='content-section'>", unsafe_allow_html=True)
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if st.button("📥 Export Results", use_container_width=True):
                st.session_state.export_modal = True
        
        with col2:
            if st.button("💡 AI Suggestions", use_container_width=True):
                st.session_state.show_suggestions = True
        
        with col3:
            if st.button("📊 Detailed View", use_container_width=True):
                st.session_state.show_detailed = True
        
        with col4:
            if st.button("📥 Download Report", use_container_width=True):
                st.session_state.download_report = True
        
        st.markdown("</div>", unsafe_allow_html=True)
        # Export Results Section
        if 'export_modal' in st.session_state and st.session_state.export_modal:
            st.markdown("---")
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">📥 Export Your Results</h3>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("📄 Download as JSON", use_container_width=True):
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    json_data = json.dumps(result, indent=2)
                    st.download_button(
                        label="⬇️ Get JSON File",
                        data=json_data,
                        file_name=f"resume_analysis_{timestamp}.json",
                        mime="application/json",
                        use_container_width=True
                    )
            
            with col2:
                if st.button("📊 Download as CSV", use_container_width=True):
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    csv_data = "Metric,Value\n"
                    csv_data += f"Match Score,{result['score']:.1f}%\n"
                    csv_data += f"Matched Skills,{result['matched_count']}\n"
                    csv_data += f"Missing Skills,{result['missing_count']}\n"
                    for skill in sorted(result['matched_skills']):
                        csv_data += f"Matched,{skill}\n"
                    for skill in sorted(result['missing_skills']):
                        csv_data += f"Missing,{skill}\n"
                    st.download_button(
                        label="⬇️ Get CSV File",
                        data=csv_data,
                        file_name=f"resume_analysis_{timestamp}.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
            
            with col3:
                if st.button("📝 Download as PDF", use_container_width=True):
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    txt_data = f"RESUME ANALYSIS REPORT\n"
                    txt_data += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                    txt_data += f"Match Score: {result['score']:.1f}%\n"
                    txt_data += f"Matched Skills: {result['matched_count']}\n"
                    txt_data += f"Missing Skills: {result['missing_count']}\n\n"
                    txt_data += f"MATCHED SKILLS:\n"
                    for skill in sorted(result['matched_skills']):
                        txt_data += f"  ✓ {skill}\n"
                    txt_data += f"\nMISSING SKILLS:\n"
                    for skill in sorted(result['missing_skills']):
                        txt_data += f"  ✗ {skill}\n"
                    st.download_button(
                        label="⬇️ Get PDF Report",
                        data=txt_data,
                        file_name=f"resume_analysis_{timestamp}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
        
        st.markdown("---")
        
        # AI SUGGESTIONS & REAL-TIME EDITING SECTION
        with st.expander("🤖 AI Suggestions & Real-Time Editing", expanded=True):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown("""
                <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                          -webkit-background-clip: text;
                          -webkit-text-fill-color: transparent;
                          background-clip: text;">💡 AI-Powered Skill Suggestions</h3>
                """, unsafe_allow_html=True)
                
                # Get all available skills
                all_skills = load_skills()
                
                # Get AI suggestions
                ai_suggestions = get_ai_suggestions(jd_text, result.get('resume_skills', []), all_skills)
                
                if ai_suggestions and ai_suggestions.get('suggestion_count', 0) > 0:
                    st.success(f"🎯 Found {ai_suggestions.get('suggestion_count', 0)} recommended skills to consider!")
                    
                    # Show categories detected
                    if ai_suggestions.get('categories_detected'):
                        st.write("**📚 Job Categories Detected:**")
                        categories = ", ".join([c.replace("_", " ").title() for c in ai_suggestions.get('categories_detected', [])])
                        st.markdown(f"""
                        <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
                                    padding: 0.8rem;
                                    border-radius: 10px;
                                    border-left: 4px solid #667eea;">
                            {categories}
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Show top suggestions
                    if ai_suggestions.get('all_suggestions'):
                        st.write("**🌟 Top Suggested Skills to Learn:**")
                        
                        # Create columns for suggestions
                        cols = st.columns(4)
                        for idx, skill in enumerate(ai_suggestions.get('all_suggestions', [])[:12]):
                            with cols[idx % 4]:
                                if st.button(f"➕ {skill.upper()}", key=f"add_skill_{skill.replace(' ', '_')}", use_container_width=True):
                                    st.session_state.skills_to_add = st.session_state.get('skills_to_add', []) + [skill]
                                    st.success(f"✅ Added '{skill}' to custom skills!")
                        
                        # Show category breakdown
                        st.divider()
                        st.write("**📂 Skills by Category:**")
                        category_recs = get_category_recommendations(jd_text)
                        for rec in category_recs[:5]:
                            skills_str = ", ".join(rec.get('skills', []))
                            st.markdown(f"""
                            <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
                                        padding: 1rem;
                                        border-radius: 10px;
                                        margin: 0.5rem 0;
                                        border-left: 4px solid #667eea;">
                                <strong>{rec.get('category', 'Unknown')}</strong> ({rec.get('matches', 0)} matches)
                                <br/>
                                {skills_str}
                            </div>
                            """, unsafe_allow_html=True)
                else:
                    st.info("✨ Great! No additional skill suggestions at this time.")
            
            with col2:
                st.markdown("""
                <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                          -webkit-background-clip: text;
                          -webkit-text-fill-color: transparent;
                          background-clip: text;">➕ Custom Skills</h3>
                """, unsafe_allow_html=True)
                custom_skill = st.text_input(
                    "Add custom skill:",
                    placeholder="e.g., Figma, Blockchain",
                    key="custom_skill_input"
                )
                
                if st.button("🚀 Add to Analysis", use_container_width=True):
                    if custom_skill and custom_skill.strip():
                        try:
                            result['all_jd_skills'].append(custom_skill.lower())
                            st.success(f"✅ Added '{custom_skill}'!")
                            logger.info(f"Custom skill added: {custom_skill}")
                        except Exception as e:
                            st.error(f"Error: {str(e)}")
                    else:
                        st.warning("Please enter a skill")
                
                # Show recently added skills
                if 'skills_to_add' in st.session_state and st.session_state.skills_to_add:
                    st.write("**📍 Session Skills:**")
                    skills_list = list(st.session_state.skills_to_add)
                    for skill in skills_list:
                        col_skill, col_remove = st.columns([3, 1])
                        with col_skill:
                            st.write(f"✓ {skill}")
                        with col_remove:
                            if st.button("✕", key=f"remove_{skill.replace(' ', '_')}"):
                                if skill in st.session_state.get('skills_to_add', []):
                                    st.session_state.skills_to_add.remove(skill)
        
        st.markdown("---")
        
        # Main Results with Tabs - Modern Design
        st.markdown("""
        <h2 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                  -webkit-background-clip: text;
                  -webkit-text-fill-color: transparent;
                  background-clip: text; margin-bottom: 1.5rem;">🎯 In-Depth Analysis</h2>
        """, unsafe_allow_html=True)
        
        tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11, tab12, tab13, tab14, tab15 = st.tabs([
            "✅ Matched Skills", 
            "❌ Missing Skills", 
            "🎯 Recommendations", 
            "📋 Full Data", 
            "🤖 AI Insights", 
            "📊 Resume Score",
            "💼 Interview Prep",
            "🎓 Learning Roadmap",
            "💰 Salary Insights",
            "🏆 Certifications",
            "💡 Portfolio Projects",
            "📝 Cover Letter",
            "📈 Market Insights",
            "🔗 LinkedIn Optimizer",
            "🔧 Debug"
        ])
        
        # Tab 1: Matched Skills
        with tab1:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">Skills You Already Have</h3>
            """, unsafe_allow_html=True)
            
            if result['matched_skills']:
                # Create beautiful skill pills
                cols = st.columns(4)
                for idx, skill in enumerate(sorted(result['matched_skills'])):
                    with cols[idx % 4]:
                        st.markdown(f"""
                        <div style="background: linear-gradient(135deg, #10b98115 0%, #10b98125 100%);
                                    padding: 1rem;
                                    border-radius: 10px;
                                    border-left: 4px solid #10b981;
                                    text-align: center;
                                    margin: 0.5rem 0;">
                            <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">✅</div>
                            <strong>{skill.upper()}</strong>
                        </div>
                        """, unsafe_allow_html=True)
            else:
                st.info("No matching skills found in your resume")
        
        # Tab 2: Missing Skills
        with tab2:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">Skills You Should Develop</h3>
            """, unsafe_allow_html=True)
            
            if result['missing_skills']:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.info("📌 **Important Skills** - High priority for this role")
                
                with col2:
                    st.warning("⏳ **Timeline** - Focus on these first")
                
                # Separate by priority
                split_idx = max(1, len(result['missing_skills']) // 2)
                high_priority = result['missing_skills'][:split_idx]
                medium_priority = result['missing_skills'][split_idx:]
                
                st.markdown("<br>**🔴 High Priority Skills:**", unsafe_allow_html=True)
                cols = st.columns(4)
                for idx, skill in enumerate(sorted(high_priority)):
                    with cols[idx % 4]:
                        st.markdown(f"""
                        <div style="background: linear-gradient(135deg, #f5576c15 0%, #f5576c25 100%);
                                    padding: 1rem;
                                    border-radius: 10px;
                                    border-left: 4px solid #f5576c;
                                    text-align: center;
                                    margin: 0.5rem 0;">
                            <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">⚠️</div>
                            <strong>{skill.upper()}</strong>
                        </div>
                        """, unsafe_allow_html=True)
                
                if medium_priority:
                    st.markdown("<br>**🟡 Medium Priority Skills:**", unsafe_allow_html=True)
                    cols = st.columns(4)
                    for idx, skill in enumerate(sorted(medium_priority)):
                        with cols[idx % 4]:
                            st.markdown(f"""
                            <div style="background: linear-gradient(135deg, #f59e0b15 0%, #f59e0b25 100%);
                                        padding: 1rem;
                                        border-radius: 10px;
                                        border-left: 4px solid #f59e0b;
                                        text-align: center;
                                        margin: 0.5rem 0;">
                                <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">ℹ️</div>
                                <strong>{skill.upper()}</strong>
                            </div>
                            """, unsafe_allow_html=True)
            else:
                st.success("🎉 Incredible! You have all the required skills!", icon="✅")
        
        # Tab 3: Recommendations
        with tab3:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">Smart Career Recommendations</h3>
            """, unsafe_allow_html=True)
            
            # Calculate priority recommendation
            match_percentage = (result['matched_count'] / result['total_jd_skills'] * 100) if result['total_jd_skills'] > 0 else 0
            
            if match_percentage >= 80:
                st.markdown("""
                <div style="background: linear-gradient(135deg, #10b98115 0%, #10b98125 100%);
                            padding: 1.5rem;
                            border-radius: 10px;
                            border-left: 4px solid #10b981;">
                    <h3 style="color: #10b981; margin: 0;">🌟 Excellent Match (""" + f"{match_percentage:.0f}%" + """)</h3>
                    <p style="margin: 0.5rem 0 0 0;">You're well-prepared for this role! Focus on mastering your existing skills and staying updated with industry trends.</p>
                </div>
                """, unsafe_allow_html=True)
            elif match_percentage >= 60:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #3b82f615 0%, #3b82f625 100%);
                            padding: 1.5rem;
                            border-radius: 10px;
                            border-left: 4px solid #3b82f6;">
                    <h3 style="color: #3b82f6; margin: 0;">📈 Good Match ({match_percentage:.0f}%)</h3>
                    <p style="margin: 0.5rem 0 0 0;">You have a solid foundation. Focus on learning 3-5 missing skills to strengthen your candidacy.</p>
                </div>
                """, unsafe_allow_html=True)
            elif match_percentage >= 40:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #f59e0b15 0%, #f59e0b25 100%);
                            padding: 1.5rem;
                            border-radius: 10px;
                            border-left: 4px solid #f59e0b;">
                    <h3 style="color: #f59e0b; margin: 0;">⚡ Moderate Match ({match_percentage:.0f}%)</h3>
                    <p style="margin: 0.5rem 0 0 0;">You need more development. Focus on learning the missing skills listed in the analysis.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #f5576c15 0%, #f5576c25 100%);
                            padding: 1.5rem;
                            border-radius: 10px;
                            border-left: 4px solid #f5576c;">
                    <h3 style="color: #f5576c; margin: 0;">🎓 Building Match ({match_percentage:.0f}%)</h3>
                    <p style="margin: 0.5rem 0 0 0;">This is a career pivot. Consider taking courses in the major skill gaps before applying.</p>
                </div>
                """, unsafe_allow_html=True)
            
            st.divider()
            
            # Prioritized skill recommendations
            if result['missing_skills']:
                st.markdown("### **🎯 Top Skills to Learn (Priority Order):**")
                for i, skill in enumerate(sorted(result['missing_skills'])[:5], 1):
                    progress = (i / 5)
                    st.markdown(f"""
                    <div style="background: linear-gradient(90deg, #667eea{hex(int(255*(1-progress)))}, transparent);
                                padding: 0.8rem;
                                border-radius: 8px;
                                margin: 0.5rem 0;
                                border-left: 4px solid #667eea;">
                        <strong>{i}. {skill.upper()}</strong>
                    </div>
                    """, unsafe_allow_html=True)
                
                if len(result['missing_skills']) > 5:
                    st.write(f"*...and {len(result['missing_skills']) - 5} more skills*")
            
            st.divider()
            
            # Actionable suggestions
            st.markdown("### **📌 Your Action Plan:**")
            suggestions = [
                "1️⃣ Take online courses in top missing skills (Udemy, Coursera, LinkedIn Learning)",
                "2️⃣ Build real projects using these technologies",
                "3️⃣ Update your resume to highlight relevant experience",
                "4️⃣ Practice interview questions about these skills",
                "5️⃣ Get certifications in high-demand areas"
            ]
            for suggestion in suggestions:
                st.write(suggestion)
        
        # Tab 4: Full Data
        with tab4:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">Complete Analysis Data</h3>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Your Skills (Resume):**")
                st.json(sorted(result['resume_skills']))
            
            with col2:
                st.write("**Required Skills (Job Description):**")
                st.json(sorted(result['all_jd_skills']))
            
            st.divider()
            st.write("**Full JSON Output:**")
            st.json(result)
        
        # Tab 5: AI Insights
        with tab5:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">🤖 Advanced AI Analytics</h3>
            """, unsafe_allow_html=True)
            st.write("**Advanced insights powered by AI analysis**")
            
            st.divider()
            
            # Analyze job description
            st.markdown("""
            <h4 style="color: #667eea;">📊 Job Description Analysis</h4>
            """, unsafe_allow_html=True)
            category_recs = get_category_recommendations(jd_text)
            
            if category_recs:
                # Create a visual breakdown
                for idx, rec in enumerate(category_recs[:5]):
                    skills_in_category = len(rec.get('skills', []))
                    progress = (rec.get('matches', 0) / skills_in_category) if skills_in_category > 0 else 0
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.write(f"**{rec.get('category', 'Unknown')}**")
                        st.progress(min(progress, 1.0))
                    with col2:
                        st.metric(f"{rec.get('category', 'Unknown')}", f"{rec.get('matches', 0)}")
            
            st.divider()
            
            # Skill gap analysis
            st.markdown("""
            <h4 style="color: #667eea;">🎯 Skill Gap Analysis</h4>
            """, unsafe_allow_html=True)
            total_jd_skills = result['total_jd_skills']
            matched = result['matched_count']
            gap_percentage = (result['missing_count'] / total_jd_skills * 100) if total_jd_skills > 0 else 0
            match_percentage = (matched / total_jd_skills * 100) if total_jd_skills > 0 else 0
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"""
                <div class="metric-card-premium">
                    <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">Total Skills</h3>
                    <h1 style="margin: 0; font-size: 2rem; color: #667eea;">{total_jd_skills}</h1>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                <div class="metric-card-premium">
                    <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">Coverage</h3>
                    <h1 style="margin: 0; font-size: 2rem; color: #10b981;">{match_percentage:.1f}%</h1>
                </div>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                <div class="metric-card-premium">
                    <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">Gap</h3>
                    <h1 style="margin: 0; font-size: 2rem; color: #f59e0b;">{gap_percentage:.1f}%</h1>
                </div>
                """, unsafe_allow_html=True)
            
            # Skills distribution
            st.divider()
            st.markdown("""
            <h4 style="color: #667eea;">📈 Skills Distribution</h4>
            """, unsafe_allow_html=True)
            chart_data = {
                "Skills": ["Matched", "Missing"],
                "Count": [result.get('matched_count', 0), result.get('missing_count', 0)]
            }
            df = pd.DataFrame(chart_data)
            st.bar_chart(df.set_index('Skills'))
            
            st.divider()
            
            # AI Recommendations
            all_skills = load_skills()
            ai_suggestions = get_ai_suggestions(jd_text, result.get('resume_skills', []), all_skills)
            
            st.markdown("""
            <h4 style="color: #667eea;">💡 Smart Recommendations</h4>
            """, unsafe_allow_html=True)
            if ai_suggestions and ai_suggestions.get('suggestion_count', 0) > 0:
                recommendations = [
                    f"🎓 You've mastered **{result.get('matched_count', 0)}** of the required skills ({match_percentage:.0f}% match rate)",
                    f"📚 Focus on **{ai_suggestions.get('suggestion_count', 0)}** suggested skills to strengthen your profile",
                    f"🏆 If you learn **{min(5, result.get('missing_count', 0))}** top missing skills, you'll reach **{min(100, match_percentage + 20):.0f}%** match rate",
                ]
                
                for rec in recommendations:
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #667eea10 0%, #764ba210 100%);
                                padding: 0.8rem;
                                border-radius: 8px;
                                margin: 0.5rem 0;
                                border-left: 3px solid #667eea;">
                        {rec}
                    </div>
                    """, unsafe_allow_html=True)
            
            st.info("💼 **Pro Tip:** Prioritize skills appearing in multiple job categories for maximum impact!")
        
        # Tab 6: Resume Score
        with tab6:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">📊 Resume Quality Analysis</h3>
            """, unsafe_allow_html=True)
            st.write("**Your resume format and ATS compatibility**")
            
            resume_text = result.get('resume_text', '')
            if resume_text:
                score_result = score_resume_format(resume_text)
                
                col1, col2 = st.columns([1, 1])
                with col1:
                    st.markdown(f"""
                    <div class="metric-card-premium">
                        <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">Resume Score</h3>
                        <h1 style="margin: 0; font-size: 2.5rem; color: #10b981;">{score_result['score']}/100</h1>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    st.markdown(f"""
                    <div class="metric-card-premium">
                        <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">ATS Compatibility</h3>
                        <h1 style="margin: 0; font-size: 1.5rem; color: #3b82f6;">{score_result['ats_compatibility']}</h1>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">📋 Format Analysis</h4>
                """, unsafe_allow_html=True)
                for detail in score_result['details']:
                    st.markdown(f"• {detail}")
                
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">💡 Recommendations</h4>
                """, unsafe_allow_html=True)
                for rec in score_result['recommendations']:
                    st.markdown(f"✓ {rec}")
                
                # ATS Check
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">🤖 ATS Compatibility Check</h4>
                """, unsafe_allow_html=True)
                ats_check = check_ats_compatibility(resume_text)
                col1, col2 = st.columns([1, 2])
                with col1:
                    st.markdown(f"""
                    <div class="metric-card-premium">
                        <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">ATS Score</h3>
                        <h1 style="margin: 0; font-size: 2rem; color: #667eea;">{ats_check['score']}/100</h1>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    st.markdown(f"**Status:** {ats_check['status']}")
                
                if ats_check['passed']:
                    st.success("**✅ Passed Checks:**")
                    for item in ats_check['passed']:
                        st.write(f"• {item}")
                
                if ats_check['issues']:
                    st.warning("**⚠️ Issues Found:**")
                    for issue in ats_check['issues']:
                        st.write(f"• {issue}")
            else:
                st.info("Resume text not available for scoring")
        
        # Tab 7: Interview Prep
        with tab7:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">💼 Interview Preparation</h3>
            """, unsafe_allow_html=True)
            st.write("**AI-generated mock interview questions**")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                num_questions = st.slider("Questions per type:", 3, 10, 5)
            with col2:
                exp_level = st.selectbox("Your level:", ["junior", "mid", "senior"], key="int_level")
            with col3:
                interview_focus = st.selectbox("Focus:", ["all", "technical", "behavioral"], key="int_focus")
            
            interview_data = generate_diverse_interview_prep(jd_text, result.get('all_jd_skills', []), num_questions)
            
            st.divider()
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Technical", interview_data['questions_by_type'].get('technical', 0))
            with col2:
                st.metric("Behavioral", interview_data['questions_by_type'].get('behavioral', 0))
            with col3:
                st.metric("Situational", interview_data['questions_by_type'].get('situational', 0))
            with col4:
                st.metric("System Design", interview_data['questions_by_type'].get('system_design', 0))
            
            # Filter questions based on focus
            if interview_focus in ["all", "technical"]:
                st.markdown("""
                <h4 style="color: #667eea;">🔧 Technical Questions</h4>
                """, unsafe_allow_html=True)
                for idx, q in enumerate(interview_data['technical_questions'], 1):
                    with st.expander(f"📌 Question {idx}"):
                        st.write(q)
                        st.caption("💡 Tip: Discuss your approach step-by-step")
            
            if interview_focus in ["all", "behavioral"]:
                st.markdown("""
                <h4 style="color: #667eea;">💬 Behavioral Questions</h4>
                """, unsafe_allow_html=True)
                for idx, q in enumerate(interview_data['behavioral_questions'], 1):
                    with st.expander(f"📌 Question {idx}"):
                        st.write(q)
                        st.caption("💡 Tip: Use STAR method - Situation, Task, Action, Result")
            
            if interview_data.get('situational_questions'):
                st.markdown("""
                <h4 style="color: #667eea;">⚡ Situational Questions</h4>
                """, unsafe_allow_html=True)
                for idx, q in enumerate(interview_data['situational_questions'], 1):
                    with st.expander(f"📌 Question {idx}"):
                        st.write(q)
                        st.caption("💡 Tip: Show problem-solving & teamwork")
            
            if interview_data.get('system_design_questions'):
                st.markdown("""
                <h4 style="color: #667eea;">🏗️ System Design Questions</h4>
                """, unsafe_allow_html=True)
                for idx, q in enumerate(interview_data['system_design_questions'], 1):
                    with st.expander(f"📌 Question {idx}"):
                        st.write(q)
                        st.caption("💡 Tip: Draw architecture, discuss tradeoffs")
        
        # Tab 8: Learning Roadmap
        with tab9:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">🎓 Learning Roadmap</h3>
            """, unsafe_allow_html=True)
            st.write("**Personalized learning path for your career**")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                weeks_available = st.slider("Weeks available:", 4, 52, 12)
            with col2:
                learning_style = st.selectbox("Learning style:", ["project_based", "course_based", "hybrid"], key="learn_style")
            with col3:
                st.caption("📌 Customize your learning approach")
            
            roadmap = generate_advanced_learning_roadmap(result.get('missing_skills', []), weeks_available, learning_style)
            
            st.divider()
            st.write("### **Your Personalized Learning Plan:**")
            st.success(roadmap.get('recommendation', 'Start learning today!'))
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Duration", f"{roadmap['total_duration_weeks']} weeks")
            with col2:
                st.metric("Weekly Commitment", f"{roadmap['weekly_commitment']} hours")
            with col3:
                st.metric("Skills to Master", len(roadmap['skills']))
            
            st.divider()
            st.write("### **📚 Learning Strategy:**")
            strategy = roadmap.get('strategies', {})
            if strategy:
                st.write(f"**{learning_style.replace('_', ' ').title()}:** {strategy.get('description', '')}")
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Pros:**")
                    for pro in strategy.get('pros', []):
                        st.write(f"✓ {pro}")
                with col2:
                    st.write("**Cons:**")
                    for con in strategy.get('cons', []):
                        st.write(f"⚠️ {con}")
            
            st.divider()
            st.write("### **🎯 Skill Mastery Path:**")
            if roadmap['skills']:
                tabs_skills = st.tabs([skill['skill'][:15] for skill in roadmap['skills'][:6]])
                
                for tab_idx, tab in enumerate(tabs_skills):
                    if tab_idx < len(roadmap['skills']):
                        skill_path = roadmap['skills'][tab_idx]
                        with tab:
                            col1, col2 = st.columns(2)
                            with col1:
                                st.write(f"**Difficulty:** {skill_path['difficulty']}")
                                st.write(f"**Priority:** {skill_path['priority']}")
                            with col2:
                                st.write(f"**Duration:** {skill_path['duration_weeks']} weeks")
                                progress = (skill_path['start_week'] / weeks_available)
                                st.progress(progress)
                            
                            st.write("**📋 Milestones:**")
                            for milestone in skill_path['milestones']:
                                st.write(f"• {milestone}")
                            
                            st.write("**📚 Resources:**")
                            resources = skill_path.get('resources', {})
                            for resource_type, items in resources.items():
                                if items:
                                    st.write(f"*{resource_type.replace('_', ' ').title()}:*")
                                    for item in items[:3]:
                                        if isinstance(item, dict):
                                            st.write(f"  • {item.get('name', item)}")
                                        else:
                                            st.write(f"  • {item}")
                            
                            st.write("**✅ Success Metrics:**")
                            for metric in skill_path['success_metrics']:
                                st.write(metric)
            
            if roadmap['monthly_milestones']:
                st.divider()
                st.write("### **📊 Monthly Milestones:**")
                for milestone in roadmap['monthly_milestones']:
                    st.write(f"**Month {milestone['month']}:** {milestone['target']}")
                    st.caption(f"Deliverable: {milestone['deliverable']}")
        
        # Tab 10: Salary Insights
        with tab10:
            st.subheader("💰 Salary Prediction & Market Analysis")
            
            col1, col2 = st.columns(2)
            with col1:
                exp_level = st.selectbox("Your experience level:", ["junior", "mid", "senior"], key="salary_exp")
            with col2:
                location = st.text_input("Job location:", "remote", key="salary_loc")
            
            salary_data = predict_salary(result.get('matched_skills', []), result.get('missing_skills', []), exp_level, location)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Est. Salary", f"${salary_data['estimated_salary']:,.0f}")
            with col2:
                st.metric("Salary Range", f"${salary_data['salary_range'][0]:,.0f} - ${salary_data['salary_range'][1]:,.0f}")
            with col3:
                st.metric("Location Multiplier", f"{salary_data['location_multiplier']:.2f}x")
            
            st.divider()
            st.write("### **Salary Insights:**")
            for insight in salary_data['insights']:
                st.write(f"• {insight}")
            
            st.divider()
            st.write("### **Salary Breakdown:**")
            breakdown_df = pd.DataFrame({
                "Stage": ["Base", "After Skills", "After Location"],
                "Salary": [
                    salary_data['breakdown']['base'],
                    salary_data['breakdown']['after_skills'],
                    salary_data['breakdown']['after_location']
                ]
            })
            st.bar_chart(breakdown_df.set_index('Stage'))
        
        # Tab 11: Certifications
        with tab11:
            st.subheader("🏆 Recommended Certifications")
            st.write("**Certifications to boost your career**")
            
            certs_data = get_recommended_certifications(result.get('missing_skills', []))
            
            if certs_data['recommendations']:
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Top Recommendations", len(certs_data['recommendations']))
                with col2:
                    st.metric("Total Cost (Top 5)", f"${certs_data['total_cost']:,}")
                with col3:
                    st.metric("Time Investment", f"{certs_data['total_duration_weeks']} weeks")
                
                st.divider()
                st.write("### **High-Value Certifications:**")
                for cert in certs_data['high_value_certs'][:5]:
                    with st.expander(f"🎓 {cert['certification']} - ${cert['cost']} ({cert['duration_weeks']}w)"):
                        st.write(f"**Skill:** {cert['skill']}")
                        st.write(f"**Difficulty:** {cert['difficulty']}")
                        st.write(f"**Value:** {cert['value']}")
                        st.write(f"**ROI:** ${cert['roi_months']:.0f} per month of study")
                
                st.divider()
                st.write("### **Affordable Certifications:**")
                for cert in certs_data['affordable_certs'][:5]:
                    st.write(f"• **{cert['certification']}** - ${cert['cost']} ({cert['difficulty']})")
            else:
                st.info("No specific certifications found for your missing skills")
        
        # Tab 12: Portfolio Projects
        with tab12:
            st.subheader("💡 Portfolio Project Ideas")
            st.write("**Build projects to strengthen your skills**")
            
            project_level = st.selectbox("Your current level:", ["beginner", "intermediate", "advanced"], key="proj_level")
            projects_data = get_portfolio_suggestions(result.get('missing_skills', []), project_level)
            
            if projects_data['suggestions']:
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Project Ideas", projects_data['total_suggestions'])
                with col2:
                    st.metric("Est. Time", f"{projects_data['estimated_total_weeks']} weeks")
                
                st.divider()
                st.write("### **Suggested Projects:**")
                for proj in projects_data['suggestions'][:8]:
                    with st.expander(f"🚀 {proj['project']} ({proj['difficulty']}) - {proj['duration_weeks']}w"):
                        st.write(f"**Skill:** {proj['skill']}")
                        st.write(f"**Category:** {proj['category']}")
                        st.write(f"**Required Skills:** {', '.join(proj['required_skills'])}")
                        st.write(f"**Portfolio Value:** {proj['portfolio_value']}")
            else:
                st.info("No project suggestions available")
        
        # Tab 13: Cover Letter Generator
        with tab13:
            st.subheader("📝 AI-Powered Cover Letter Generator")
            st.write("**AI-personalized cover letter tailored to company & role**")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                your_name = st.text_input("Your full name:", key="cl_name")
            with col2:
                company_name = st.text_input("Company name:", key="cl_company")
            with col3:
                company_mission = st.text_input("Company mission (optional):", key="cl_mission", placeholder="e.g., 'innovate in AI'")
            
            col1, col2 = st.columns(2)
            with col1:
                key_achievement = st.text_input("Your key achievement:", key="cl_achievement", placeholder="e.g., 'Led team of 10 engineers'")
            with col2:
                exp_level = st.selectbox("Your level:", ["junior", "mid", "senior"], key="cl_level")
            
            if your_name and company_name and key_achievement:
                if st.button("✨Generate AI Cover Letter", use_container_width=True):
                    jd_title = jd_text.split('\n')[0] if jd_text else "Senior Developer"
                    cl_data = generate_ai_cover_letter(
                        jd_text, company_name, your_name,
                        result.get('matched_skills', []),
                        result.get('missing_skills', []),
                        key_achievement,
                        exp_level,
                        company_mission
                    )
                    
                    st.divider()
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Company Type", cl_data.get('company_type', 'N/A').title())
                    with col2:
                        st.metric("Personalization", f"{cl_data.get('personalization_score', 0)}%")
                    with col3:
                        st.metric("Tone", cl_data.get('tone', 'Professional').split(',')[0])
                    
                    st.divider()
                    st.write("### **📄 Primary Letter (Recommended):**")
                    st.text_area("", value=cl_data['primary_letter'], height=280, disabled=True, key="cl_primary")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.download_button(
                            label="⬇️ Download Primary Letter",
                            data=cl_data['primary_letter'],
                            file_name=f"Cover_Letter_{company_name}_{datetime.now().strftime('%Y%m%d')}.txt",
                            mime="text/plain"
                        )
                    with col2:
                        st.write("")
                    
                    st.divider()
                    st.write("### **🔄 Alternative Version:**")
                    st.text_area("Alternative approach:", value=cl_data['alternative_letter'], height=200, disabled=True, key="cl_alt")
                    
                    st.divider()
                    st.write("### **💡 AI Suggestions to Strengthen Letter:**")
                    for suggestion in cl_data.get('ai_suggestions', []):
                        st.write(f"• {suggestion}")
                    
                    st.divider()
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write("### **✅ Do's:**")
                        for do in cl_data.get('dos_and_donts', {}).get('dos', []):
                            st.write(do)
                    with col2:
                        st.write("### **❌ Don'ts:**")
                        for dont in cl_data.get('dos_and_donts', {}).get('donts', []):
                            st.write(dont)
                    
                    st.divider()
                    st.write("### **🎯 Keywords to Include (From JD):**")
                    keywords_text = ", ".join(cl_data.get('keywords_to_include', [])[:10])
                    st.code(keywords_text)
            else:
                st.warning("⚠️ Please fill in your name, company name, and key achievement to generate letter")
        
        # Tab 14: Market Insights
        with tab14:
            st.subheader("📈 Job Market Insights")
            st.write("**Market demand, trends, and salary expectations**")
            
            market_data = get_market_insights(result.get('matched_skills', []))
            
            col1, col2 = st.columns(2)
            with col1:
                st.write("### **Your Skills Analysis:**")
                if market_data['skills_analysis']:
                    for skill in market_data['skills_analysis'][:5]:
                        col_skill, col_demand = st.columns([2, 1])
                        with col_skill:
                            st.write(f"**{skill['skill']}**")
                            st.caption(f"💰 ${skill['avg_salary']:,}")
                        with col_demand:
                            st.metric("Demand", skill['demand_score'], delta=skill['trend'])
            
            with col2:
                st.write("### **Trending Skills:**")
                for skill_name, demand, trend in market_data['trending_skills'][:5]:
                    st.write(f"• **{skill_name}** - {trend}")
            
            st.divider()
            st.write("### **Market Saturation:**")
            saturation = market_data.get('market_saturation', {})
            if saturation:
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Avg Demand", saturation.get('average_demand', 'N/A'))
                with col2:
                    st.write(f"**Status:** {saturation.get('status', 'Unknown')}")
                st.write(f"*{saturation.get('advice', '')}*")
            
            st.divider()
            st.write("### **📊 Market Outlook:**")
            for insight in market_data.get('overall_outlook', []):
                st.write(f"• {insight}")
        
        # Tab 9: Salary Insights
        with tab10:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">💰 Salary Analytics</h3>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                exp_level = st.selectbox("Your experience level:", ["junior", "mid", "senior"], key="salary_exp")
            with col2:
                location = st.text_input("Job location:", "remote", key="salary_loc")
            
            salary_data = predict_salary(result.get('matched_skills', []), result.get('missing_skills', []), exp_level, location)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"""
                <div class="metric-card-premium">
                    <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">Est. Salary</h3>
                    <h1 style="margin: 0; font-size: 2rem; color: #10b981;">${salary_data['estimated_salary']:,.0f}</h1>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                range_str = f"${salary_data['salary_range'][0]:,.0f} - ${salary_data['salary_range'][1]:,.0f}"
                st.markdown(f"""
                <div class="metric-card-premium">
                    <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">Range</h3>
                    <p style="margin: 0; font-size: 0.9rem; color: #10b981;">{range_str}</p>
                </div>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                <div class="metric-card-premium">
                    <h3 style="margin: 0 0 0.5rem 0; color: #667eea;">Location</h3>
                    <h1 style="margin: 0; font-size: 1.8rem; color: #667eea;">{salary_data['location_multiplier']:.2f}x</h1>
                </div>
                """, unsafe_allow_html=True)
            
            st.divider()
            st.markdown("""
            <h4 style="color: #667eea;">📊 Salary Insights</h4>
            """, unsafe_allow_html=True)
            for insight in salary_data['insights']:
                st.write(f"• {insight}")
            
            st.divider()
            breakdown_df = pd.DataFrame({
                "Stage": ["Base", "After Skills", "After Location"],
                "Salary": [
                    salary_data['breakdown']['base'],
                    salary_data['breakdown']['after_skills'],
                    salary_data['breakdown']['after_location']
                ]
            })
            st.bar_chart(breakdown_df.set_index('Stage'))
        
        # Tab 10: Certifications
        with tab11:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">🏆 Recommended Certifications</h3>
            """, unsafe_allow_html=True)
            st.write("**Certifications to boost your career**")
            
            certs_data = get_recommended_certifications(result.get('missing_skills', []))
            
            if certs_data['recommendations']:
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Top Recommendations", len(certs_data['recommendations']))
                with col2:
                    st.metric("Total Cost", f"${certs_data['total_cost']:,}")
                with col3:
                    st.metric("Time", f"{certs_data['total_duration_weeks']}w")
                
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">🎓 High-Value Certifications</h4>
                """, unsafe_allow_html=True)
                for cert in certs_data['high_value_certs'][:5]:
                    with st.expander(f"🎓 {cert['certification']} - ${cert['cost']}"):
                        st.write(f"**Skill:** {cert['skill']}")
                        st.write(f"**Difficulty:** {cert['difficulty']}")
                        st.write(f"**ROI:** ${cert['roi_months']:.0f}/month")
                
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">💰 Budget-Friendly Options</h4>
                """, unsafe_allow_html=True)
                for cert in certs_data['affordable_certs'][:5]:
                    st.write(f"• **{cert['certification']}** - ${cert['cost']}")
            else:
                st.info("No specific certifications found")
        
        # Tab 11: Portfolio
        with tab12:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">💡 Portfolio Project Ideas</h3>
            """, unsafe_allow_html=True)
            st.write("**Build real projects to strengthen your skills**")
            
            project_level = st.selectbox("Your current level:", ["beginner", "intermediate", "advanced"], key="proj_level")
            projects_data = get_portfolio_suggestions(result.get('missing_skills', []), project_level)
            
            if projects_data['suggestions']:
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Project Ideas", projects_data['total_suggestions'])
                with col2:
                    st.metric("Est. Time", f"{projects_data['estimated_total_weeks']}w")
                
                st.divider()
                for proj in projects_data['suggestions'][:8]:
                    with st.expander(f"🚀 {proj['project']} ({proj['difficulty']})"):
                        st.write(f"**Skill:** {proj['skill']}")
                        st.write(f"**Category:** {proj['category']}")
                        st.write(f"**Portfolio Value:** {proj['portfolio_value']}")
                        st.write(f"`{', '.join(proj['required_skills'])}`")
            else:
                st.info("No project suggestions available")
        
        # Tab 12: Cover Letter
        with tab13:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">📝 AI Cover Letter</h3>
            """, unsafe_allow_html=True)
            st.write("**AI-personalized cover letter**")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                your_name = st.text_input("Your name:", key="cl_name")
            with col2:
                company_name = st.text_input("Company:", key="cl_company")
            with col3:
                company_mission = st.text_input("Mission (optional):", key="cl_mission")
            
            col1, col2 = st.columns(2)
            with col1:
                key_achievement = st.text_input("Your achievement:", key="cl_achievement")
            with col2:
                exp_level = st.selectbox("Level:", ["junior", "mid", "senior"], key="cl_level")
            
            if your_name and company_name and key_achievement:
                if st.button("✨ Generate Letter", use_container_width=True):
                    cl_data = generate_ai_cover_letter(
                        jd_text, company_name, your_name,
                        result.get('matched_skills', []),
                        result.get('missing_skills', []),
                        key_achievement,
                        exp_level,
                        company_mission
                    )
                    
                    st.divider()
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Company Type", cl_data.get('company_type', 'N/A').title())
                    with col2:
                        st.metric("Personalization", f"{cl_data.get('personalization_score', 0)}%")
                    with col3:
                        st.metric("Tone", cl_data.get('tone', 'Professional').split(',')[0])
                    
                    st.divider()
                    st.text_area("Primary Letter:", cl_data['primary_letter'], height=250, disabled=True)
                    
                    st.download_button(
                        label="⬇️ Download Letter",
                        data=cl_data['primary_letter'],
                        file_name=f"Cover_Letter_{company_name}_{datetime.now().strftime('%Y%m%d')}.txt",
                        use_container_width=True
                    )
            else:
                st.warning("Please fill all required fields")
        
        # Tab 13: Market Insights
        with tab14:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">📈 Market Insights</h3>
            """, unsafe_allow_html=True)
            st.write("**Market trends & salary data**")
            
            market_data = get_market_insights(result.get('matched_skills', []))
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("""
                <h4 style="color: #667eea;">Your Skills Market Value</h4>
                """, unsafe_allow_html=True)
                if market_data['skills_analysis']:
                    for skill in market_data['skills_analysis'][:5]:
                        st.write(f"**{skill['skill']}** - 💰 ${skill['avg_salary']:,}")
            
            with col2:
                st.markdown("""
                <h4 style="color: #667eea;">🔥 Trending Now</h4>
                """, unsafe_allow_html=True)
                for skill_name, demand, trend in market_data['trending_skills'][:5]:
                    st.write(f"• **{skill_name}** {trend}")
            
            st.divider()
            st.markdown("""
            <h4 style="color: #667eea;">📊 Market Status</h4>
            """, unsafe_allow_html=True)
            saturation = market_data.get('market_saturation', {})
            if saturation:
                st.write(f"**Status:** {saturation.get('status', 'Unknown')}")
                st.write(f"{saturation.get('advice', '')}")
        
        # Tab 15: LinkedIn & Debug
        with tab15:
            st.markdown("""
            <h3 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                      -webkit-background-clip: text;
                      -webkit-text-fill-color: transparent;
                      background-clip: text;">🔗 LinkedIn Optimizer</h3>
            """, unsafe_allow_html=True)
            st.write("**Optimize your LinkedIn profile for maximum visibility**")
            
            col1, col2 = st.columns([2, 1])
            with col1:
                job_title_input = st.text_input("Your target job title:", key="li_title")
            with col2:
                exp_years = st.number_input("Experience (years):", 0, 60, 5, key="li_exp")
            
            if job_title_input:
                linkedin_data = optimize_linkedin_profile(
                    job_title_input,
                    result.get('matched_skills', [])[:10],
                    exp_years,
                    "Driven by passion for technology and innovation"
                )
                
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">🎯 Headline Ideas</h4>
                """, unsafe_allow_html=True)
                for idx, headline in enumerate(linkedin_data['headline_suggestions'], 1):
                    st.write(f"**{idx}.** {headline}")
                
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">📝 Profile Summary</h4>
                """, unsafe_allow_html=True)
                summary_rec = linkedin_data.get('summary_recommendations', {})
                if summary_rec:
                    st.text_area("Template:", summary_rec.get('template', ''), height=120, disabled=True)
                    st.markdown("""
                    <h5 style="color: #667eea;">Key Elements:</h5>
                    """, unsafe_allow_html=True)
                    for elem in summary_rec.get('key_elements', []):
                        st.write(f"✓ {elem}")
                
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">💼 Skills Section</h4>
                """, unsafe_allow_html=True)
                skills_opt = linkedin_data.get('skills_optimization', {})
                if skills_opt:
                    st.write(", ".join(skills_opt.get('current_skills', [])[:10]))
                    st.write(skills_opt.get('reorder_recommendation', ''))
                
                st.divider()
                st.markdown("""
                <h4 style="color: #667eea;">⚡ Optimization Tips</h4>
                """, unsafe_allow_html=True)
                for tip in linkedin_data.get('optimization_tips', []):
                    st.write(f"• {tip}")
            else:
                st.info("Enter your job title to get recommendations")
            
            st.divider()
            st.markdown("""
            <h4 style="color: #667eea;">🔧 Debug Info</h4>
            """, unsafe_allow_html=True)
            
            with st.expander("Show Technical Details"):
                cols = st.columns(2)
                with cols[0]:
                    st.write("**Resume Analysis:**")
                    st.code(f"Skills: {result.get('matched_count', 0)}")
                with cols[1]:
                    st.write("**JD Analysis:**")
                    st.code(f"Skills: {result.get('total_jd_skills', 0)}")
        
        # Real-time processing indicator
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; padding: 1rem;">
            <p style="color: #667eea; font-size: 0.9rem;">✨ Real-time analysis complete | Updated: """ + datetime.now().strftime("%H:%M:%S") + """</p>
        </div>
        """, unsafe_allow_html=True)
    
    except ValueError as ve:
        logger.error(f"Validation error: {str(ve)}")
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f5576c15 0%, #f5576c25 100%);
                    padding: 1rem;
                    border-radius: 10px;
                    border-left: 4px solid #f5576c;">
            <strong style="color: #f5576c;">⚠️ Input Error</strong>
            <p>""" + str(ve) + """</p>
        </div>
        """, unsafe_allow_html=True)
        st.info("💡 Ensure your PDF is valid and the job description is complete.")
    except Exception as e:
        logger.error(f"Analysis error: {str(e)}", exc_info=True)
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f5576c15 0%, #f5576c25 100%);
                    padding: 1rem;
                    border-radius: 10px;
                    border-left: 4px solid #f5576c;">
            <strong style="color: #f5576c;">❌ Analysis Error</strong>
            <p>Something went wrong. Please try again with a different file.</p>
        </div>
        """, unsafe_allow_html=True)

else:
    st.markdown("""
    <div style="text-align: center; padding: 3rem 1rem;">
        <h2 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                   -webkit-background-clip: text;
                   -webkit-text-fill-color: transparent;
                   background-clip: text;">Get Started</h2>
        <p style="color: #666; font-size: 1.1rem; margin: 1rem 0;">Let's analyze your resume and skills</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if not resume_file:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea10 0%, #764ba210 100%);
                        padding: 1.5rem;
                        border-radius: 10px;
                        border-left: 4px solid #667eea;">
                <strong>📄 Step 1: Upload Resume</strong>
                <p style="margin-top: 0.5rem; color: #666;">Upload your PDF resume to get started</p>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        if not jd_text:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea10 0%, #764ba210 100%);
                        padding: 1.5rem;
                        border-radius: 10px;
                        border-left: 4px solid #667eea;">
                <strong>💼 Step 2: Add Job Description</strong>
                <p style="margin-top: 0.5rem; color: #666;">Paste or upload the job description</p>
            </div>
            """, unsafe_allow_html=True)
