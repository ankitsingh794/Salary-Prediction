from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

# Define color scheme
DARK_BLUE = RGBColor(0, 51, 102)
ACCENT_BLUE = RGBColor(0, 102, 204)
LIGHT_GRAY = RGBColor(240, 240, 240)
TEXT_COLOR = RGBColor(40, 40, 40)

def add_title_slide(title, subtitle):
    """Add a title slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BLUE
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    title_p = title_frame.paragraphs[0]
    title_p.text = title
    title_p.font.size = Pt(54)
    title_p.font.bold = True
    title_p.font.color.rgb = RGBColor(255, 255, 255)
    title_p.alignment = PP_ALIGN.CENTER
    
    # Add subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1.5))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.word_wrap = True
    subtitle_p = subtitle_frame.paragraphs[0]
    subtitle_p.text = subtitle
    subtitle_p.font.size = Pt(28)
    subtitle_p.font.color.rgb = RGBColor(255, 255, 255)
    subtitle_p.alignment = PP_ALIGN.CENTER
    
    # Add footer
    footer_box = slide.shapes.add_textbox(Inches(0.5), Inches(7), Inches(9), Inches(0.4))
    footer_frame = footer_box.text_frame
    footer_p = footer_frame.paragraphs[0]
    footer_p.text = "By Ankit Singh | November 2025"
    footer_p.font.size = Pt(14)
    footer_p.font.italic = True
    footer_p.font.color.rgb = RGBColor(200, 200, 200)
    footer_p.alignment = PP_ALIGN.CENTER

def add_content_slide(title, content_points):
    """Add a content slide with title and bullet points"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # Add title bar
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(1))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    
    # Add title text
    title_frame = title_shape.text_frame
    title_p = title_frame.paragraphs[0]
    title_p.text = title
    title_p.font.size = Pt(44)
    title_p.font.bold = True
    title_p.font.color.rgb = RGBColor(255, 255, 255)
    title_p.space_before = Pt(10)
    title_p.space_after = Pt(10)
    title_frame.margin_left = Inches(0.5)
    
    # Add content
    content_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.3), Inches(8.6), Inches(5.8))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    for i, point in enumerate(content_points):
        if i > 0:
            text_frame.add_paragraph()
        p = text_frame.paragraphs[i]
        p.text = point
        p.font.size = Pt(20)
        p.font.color.rgb = TEXT_COLOR
        p.level = 0
        p.space_before = Pt(8)
        p.space_after = Pt(8)
        p.line_spacing = 1.3

def add_two_column_slide(title, left_title, left_points, right_title, right_points):
    """Add a two-column content slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # Add title bar
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    
    # Add title text
    title_frame = title_shape.text_frame
    title_p = title_frame.paragraphs[0]
    title_p.text = title
    title_p.font.size = Pt(40)
    title_p.font.bold = True
    title_p.font.color.rgb = RGBColor(255, 255, 255)
    title_p.space_before = Pt(8)
    title_frame.margin_left = Inches(0.5)
    
    # Left column title
    left_title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.1), Inches(4.5), Inches(0.5))
    left_title_frame = left_title_box.text_frame
    left_title_p = left_title_frame.paragraphs[0]
    left_title_p.text = left_title
    left_title_p.font.size = Pt(22)
    left_title_p.font.bold = True
    left_title_p.font.color.rgb = ACCENT_BLUE
    
    # Left column content
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.7), Inches(4.5), Inches(5.5))
    left_text_frame = left_box.text_frame
    left_text_frame.word_wrap = True
    for i, point in enumerate(left_points):
        if i > 0:
            left_text_frame.add_paragraph()
        p = left_text_frame.paragraphs[i]
        p.text = point
        p.font.size = Pt(16)
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(4)
        p.space_after = Pt(4)
    
    # Right column title
    right_title_box = slide.shapes.add_textbox(Inches(5.3), Inches(1.1), Inches(4.2), Inches(0.5))
    right_title_frame = right_title_box.text_frame
    right_title_p = right_title_frame.paragraphs[0]
    right_title_p.text = right_title
    right_title_p.font.size = Pt(22)
    right_title_p.font.bold = True
    right_title_p.font.color.rgb = ACCENT_BLUE
    
    # Right column content
    right_box = slide.shapes.add_textbox(Inches(5.3), Inches(1.7), Inches(4.2), Inches(5.5))
    right_text_frame = right_box.text_frame
    right_text_frame.word_wrap = True
    for i, point in enumerate(right_points):
        if i > 0:
            right_text_frame.add_paragraph()
        p = right_text_frame.paragraphs[i]
        p.text = point
        p.font.size = Pt(16)
        p.font.color.rgb = TEXT_COLOR
        p.space_before = Pt(4)
        p.space_after = Pt(4)

# Slide 1: Title Slide
add_title_slide(
    "💼 Salary Prediction System",
    "Machine Learning Solution for Employee Salary Estimation"
)

# Slide 2: Project Overview
add_content_slide(
    "📊 Project Overview",
    [
        "🎯 Objective: Predict employee annual salaries using ML ensemble techniques",
        "",
        "📈 Dataset: 607 real employee records from Kaggle",
        "",
        "🤖 Models: 8 ensemble algorithms (Random Forest, XGBoost, LightGBM, Stacking, etc.)",
        "",
        "💡 Best Performance: Stacking Ensemble with R² Score = 0.5154",
        "",
        "🌐 Deployment: Interactive web interface using Streamlit"
    ]
)

# Slide 3: Features & Technologies
add_two_column_slide(
    "🔧 Technical Architecture",
    "Input Features",
    [
        "✓ Job Title",
        "✓ Experience Level",
        "✓ Education",
        "✓ Company Location",
        "✓ Company Size",
        "✓ Department",
        "✓ Age",
        "✓ Hours/Week"
    ],
    "Tech Stack",
    [
        "🐍 Python 3.14",
        "📚 scikit-learn 1.7.2",
        "⚡ XGBoost 3.1.1",
        "💨 LightGBM 4.6.0",
        "📊 Plotly 6.3.1",
        "🌐 Streamlit 1.50.0",
        "🔢 NumPy, Pandas",
        "📈 Seaborn, Matplotlib"
    ]
)

# Slide 4: Model Performance
add_two_column_slide(
    "📈 Model Evaluation Results",
    "8 Ensemble Models",
    [
        "🥇 Stacking Ensemble",
        "   R² = 0.5154, RMSE = ₹35.7L",
        "",
        "🥈 Voting Classifier",
        "   Optimized voting strategy",
        "",
        "🥉 Gradient Boosting",
        "   High accuracy predictions",
        "",
        "✓ All models: Train/Val/Test"
    ],
    "Metrics Used",
    [
        "📌 R² Score (Coefficient of Determination)",
        "",
        "📌 RMSE (Root Mean Square Error)",
        "",
        "📌 MAE (Mean Absolute Error)",
        "",
        "📌 MAPE (Mean Absolute %)",
        "",
        "✓ Cross-validation: 5-fold"
    ]
)

# Slide 5: Key Features & Deployment
add_content_slide(
    "✨ Key Features & Deployment",
    [
        "✓ Real-time Salary Predictions: Instant estimates from all 8 models",
        "",
        "✓ Multi-Model Comparison: Evaluate predictions across algorithms",
        "",
        "✓ Interactive Visualizations: Salary distribution, trends, and model comparison charts",
        "",
        "✓ Model Performance Analytics: Detailed metrics and validation results",
        "",
        "✓ Streamlit Web Interface: User-friendly multi-page application",
        "",
        "✓ GitHub Repository: github.com/ankitsingh794/Salary-prediction"
    ]
)

# Save presentation
prs.save('Salary_Prediction_Project.pptx')
print("✅ PowerPoint presentation created successfully!")
print("📁 Saved as: Salary_Prediction_Project.pptx")
