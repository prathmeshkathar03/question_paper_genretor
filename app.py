import streamlit as st
import os
from helpers.word_exporter import generate_question_paper
from datetime import date

# Page configuration
st.set_page_config(
    page_title="Question Paper Generator",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Theme definitions
themes = {
    "    Modern Purple": {
        "primary": "#667eea",
        "secondary": "#764ba2",
        "accent": "#48bb78",
        "background": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
        "card_bg": "linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1))",
        "upload_bg": "linear-gradient(135deg, rgba(102, 126, 234, 0.05), rgba(118, 75, 162, 0.05))"
    },
    "🌊 Ocean Blue": {
        "primary": "#0074D9",
        "secondary": "#001f3f",
        "accent": "#2ECC40",
        "background": "linear-gradient(135deg, #0074D9 0%, #001f3f 100%)",
        "card_bg": "linear-gradient(135deg, rgba(0, 116, 217, 0.1), rgba(0, 31, 63, 0.1))",
        "upload_bg": "linear-gradient(135deg, rgba(0, 116, 217, 0.05), rgba(0, 31, 63, 0.05))"
    },
    "🌅 Sunset Orange": {
        "primary": "#FF6B35",
        "secondary": "#F7931E",
        "accent": "#FFD23F",
        "background": "linear-gradient(135deg, #FF6B35 0%, #F7931E 100%)",
        "card_bg": "linear-gradient(135deg, rgba(255, 107, 53, 0.1), rgba(247, 147, 30, 0.1))",
        "upload_bg": "linear-gradient(135deg, rgba(255, 107, 53, 0.05), rgba(247, 147, 30, 0.05))"
    },
    "🌸 Cherry Blossom": {
        "primary": "#FF69B4",
        "secondary": "#FF1493",
        "accent": "#00CED1",
        "background": "linear-gradient(135deg, #FF69B4 0%, #FF1493 100%)",
        "card_bg": "linear-gradient(135deg, rgba(255, 105, 180, 0.1), rgba(255, 20, 147, 0.1))",
        "upload_bg": "linear-gradient(135deg, rgba(255, 105, 180, 0.05), rgba(255, 20, 147, 0.05))"
    },
    "🌿 Forest Green": {
        "primary": "#228B22",
        "secondary": "#006400",
        "accent": "#32CD32",
        "background": "linear-gradient(135deg, #228B22 0%, #006400 100%)",
        "card_bg": "linear-gradient(135deg, rgba(34, 139, 34, 0.1), rgba(0, 100, 0, 0.1))",
        "upload_bg": "linear-gradient(135deg, rgba(34, 139, 34, 0.05), rgba(0, 100, 0, 0.05))"
    },
    "🌑 Dark Mode": {
        "primary": "#BB86FC",
        "secondary": "#3700B3",
        "accent": "#03DAC6",
        "background": "linear-gradient(135deg, #121212 0%, #1E1E1E 100%)",
        "card_bg": "linear-gradient(135deg, rgba(187, 134, 252, 0.1), rgba(55, 0, 179, 0.1))",
        "upload_bg": "linear-gradient(135deg, rgba(187, 134, 252, 0.05), rgba(55, 0, 179, 0.05))"
    },
    "🔥 Fire Red": {
        "primary": "#DC143C",
        "secondary": "#8B0000",
        "accent": "#FF4500",
        "background": "linear-gradient(135deg, #DC143C 0%, #8B0000 100%)",
        "card_bg": "linear-gradient(135deg, rgba(220, 20, 60, 0.1), rgba(139, 0, 0, 0.1))",
        "upload_bg": "linear-gradient(135deg, rgba(220, 20, 60, 0.05), rgba(139, 0, 0, 0.05))"
    },
    "💎 Royal Purple": {
        "primary": "#9370DB",
        "secondary": "#4B0082",
        "accent": "#FFD700",
        "background": "linear-gradient(135deg, #9370DB 0%, #4B0082 100%)",
        "card_bg": "linear-gradient(135deg, rgba(147, 112, 219, 0.1), rgba(75, 0, 130, 0.1))",
        "upload_bg": "linear-gradient(135deg, rgba(147, 112, 219, 0.05), rgba(75, 0, 130, 0.05))"
    }
}

# Sidebar for theme selection
with st.sidebar:
    st.markdown("## 🎨 Theme Settings")
    selected_theme = st.selectbox(
        "Choose Theme",
        options=list(themes.keys()),
        index=0
    )
    
    st.markdown("---")
    st.markdown("### 🌟 Theme Preview")
    theme_colors = themes[selected_theme]
    
    # Show theme colors
    st.markdown(f"""
    <div style="background: {theme_colors['background']}; padding: 1rem; border-radius: 10px; margin: 0.5rem 0;">
        <p style="color: white; text-align: center; margin: 0;"><strong>Header Style</strong></p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div style="background: {theme_colors['card_bg']}; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border-left: 4px solid {theme_colors['primary']};">
        <p style="margin: 0;"><strong>Card Style</strong></p>
    </div>
    """, unsafe_allow_html=True)

# Generate CSS based on selected theme
def generate_css(theme_colors):
    return f"""
<style>
    .main > div {{
        padding-top: 2rem;
    }}
    
    .header-container {{
        background: {theme_colors['background']};
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }}
    
    .header-title {{
        color: white;
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }}
    
    .header-subtitle {{
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
        font-weight: 300;
    }}
    
    .form-container {{
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        border: 1px solid rgba(0,0,0,0.05);
    }}
    
    .stTextInput > div > div > input {{
        border-radius: 10px;
        border: 2px solid #e1e5e9;
        padding: 0.75rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }}
    
    .stTextInput > div > div > input:focus {{
        border-color: {theme_colors['primary']};
        box-shadow: 0 0 0 3px {theme_colors['primary']}20;
    }}
    
    .stDateInput > div > div > input {{
        border-radius: 10px;
        border: 2px solid #e1e5e9;
        padding: 0.75rem;
        font-size: 1rem;
    }}
    
    .stFileUploader > div {{
        border: 2px dashed {theme_colors['primary']};
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        background: {theme_colors['upload_bg']};
        transition: all 0.3s ease;
    }}
    
    .stFileUploader > div:hover {{
        border-color: {theme_colors['secondary']};
        background: {theme_colors['card_bg']};
    }}
    
    .stButton > button {{
        background: {theme_colors['background']};
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px {theme_colors['primary']}50;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px {theme_colors['primary']}70;
    }}
    
    .stDownloadButton > button {{
        background: linear-gradient(135deg, {theme_colors['accent']} 0%, {theme_colors['accent']}CC 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px {theme_colors['accent']}50;
    }}
    
    .stDownloadButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px {theme_colors['accent']}70;
    }}
    
    .stSuccess {{
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }}
    
    .stError {{
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }}
    
    .info-card {{
        background: {theme_colors['card_bg']};
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid {theme_colors['primary']};
    }}
    
    .stSidebar {{
        background: {theme_colors['upload_bg']};
    }}
    
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
</style>
"""

# Apply selected theme
current_theme = themes[selected_theme]
st.markdown(generate_css(current_theme), unsafe_allow_html=True)

# Header section
st.markdown("""
<div class="header-container">
    <h1 class="header-title">📝 Question Paper Generator</h1>
    <p class="header-subtitle">Create professional question papers with ease</p>
</div>
""", unsafe_allow_html=True)

# Show current theme info
st.markdown(f"""
<div style="text-align: center; margin-bottom: 1rem;">
    <span style="background: {current_theme['primary']}20; padding: 0.5rem 1rem; border-radius: 20px; color: {current_theme['primary']}; font-weight: 600;">
        Current Theme: {selected_theme}
    </span>
</div>
""", unsafe_allow_html=True)



# Main form section
st.markdown('<div class="form-container">', unsafe_allow_html=True)

with st.form("question_paper_form", clear_on_submit=False):
    st.markdown("### 📋 Course Information")
    
    # Course details in two columns
    col1, col2 = st.columns(2)
    
    with col1:
        subject_name = st.text_input(
            "📖 Subject Name", 
            value="",
            help="Enter the full subject name"
        )
        semester = st.text_input(
            "📅 Semester", 
            value="",
            help="Enter the semester (e.g., I, II, III, etc.)"
        )
    
    with col2:
        course_code = st.text_input(
            "🔢 Course Code", 
            value="",
            help="Enter the official course code"
        )
        class_name = st.text_input(
            "🎓 Class Name", 
            value="",
            help="Enter the class/branch name"
        )
    
    st.markdown("---")
    st.markdown("### 📅 Examination Details")
    
    # Examination details in two columns
    col1, col2 = st.columns(2)
    
    with col1:
        examination_name = st.text_input(
            "🏆 Examination Name", 
            value="",
            help="Enter the examination name (e.g., Mid Term, End Semester, Unit Test, etc.)"
        )
        
    with col2:
        exam_date = st.date_input(
            "📆 Exam Date", 
            value=date.today(),
            help="Select the examination date"
        )
    
    st.markdown("##### 📁 Upload Question Bank")
    uploaded_file = st.file_uploader(
        "Choose Excel file containing questions",
        type=["xlsx"],
        help="Upload an Excel file (.xlsx) with your question bank"
    )
    
    st.markdown("---")
    
    # Center the submit button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        submitted = st.form_submit_button(
            "🚀 Generate Question Paper",
            use_container_width=True
        )

st.markdown('</div>', unsafe_allow_html=True)

# Processing section
if submitted:
    if uploaded_file:
        with st.spinner("🔄 Generating your question paper..."):
            try:
                input_path = f"temp_{uploaded_file.name}"
                output_path = "Generated_Question_Paper.docx"
                
                # Save uploaded file temporarily
                with open(input_path, "wb") as f:
                    f.write(uploaded_file.read())
                
                # Generate question paper
                generate_question_paper(
                    subject_name=subject_name,
                    course_code=course_code,
                    semester=semester,
                    class_name=class_name,
                    examination_name=examination_name,  # Added examination name parameter
                    date=str(exam_date),
                    file_path=input_path,
                    output_path=output_path
                )
                
                st.success("✅ Question paper generated successfully!")
                
                # Download section with better styling
                st.markdown("### 📥 Download Your Question Paper")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    with open(output_path, "rb") as file:
                        # Create a more descriptive filename
                        filename_parts = []
                        if subject_name:
                            filename_parts.append(subject_name.replace(" ", "_"))
                        if examination_name:
                            filename_parts.append(examination_name.replace(" ", "_"))
                        filename_parts.append(str(exam_date))
                        
                        download_filename = "_".join(filename_parts) + "_Question_Paper.docx"
                        
                        st.download_button(
                            label="📄 Download Word Document",
                            data=file,
                            file_name=download_filename,
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            use_container_width=True
                        )
                
                # Show generation details
                with st.expander("📊 Generation Details"):
                    st.write(f"**Subject:** {subject_name}")
                    st.write(f"**Course Code:** {course_code}")
                    st.write(f"**Semester:** {semester}")
                    st.write(f"**Class:** {class_name}")
                    st.write(f"**Examination:** {examination_name}")  # Added examination name display
                    st.write(f"**Exam Date:** {exam_date}")
                    st.write(f"**Generated On:** {date.today()}")
                
                # Cleanup
                os.remove(input_path)
                os.remove(output_path)
                
            except Exception as e:
                st.error(f"❌ An error occurred while generating the question paper: {str(e)}")
                # Cleanup in case of error
                if os.path.exists(input_path):
                    os.remove(input_path)
                if os.path.exists(output_path):
                    os.remove(output_path)
    else:
        st.error("❌ Please upload an Excel file to generate the question paper.")
        st.markdown("""
        <div class="info-card">
            <h4>📝 How to prepare your Excel file:</h4>
            <p>• Ensure your Excel file contains properly formatted questions<br>
            • Include question types, marks, and difficulty levels<br>
            • Save the file in .xlsx format</p>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; margin-top: 2rem;">
    <p>📝 Question Paper Generator | Built with ❤️ using Streamlit</p>
</div>
""", unsafe_allow_html=True)