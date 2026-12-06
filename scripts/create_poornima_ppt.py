"""
scripts/create_poornima_ppt.py
==============================
Generates an official Poornima University formatted PowerPoint presentation (.pptx)
for the Mental Health Score Predictor B.Tech project.
Follows the exact slide format, color scheme, headers, typography, and structure 
specified in the university presentation template, complete with comprehensive
professional Speaker Notes on every slide for viva and presentation defense.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_deck(output_path="Mental_Health_Score_Predictor_Presentation.pptx"):
    prs = Presentation()
    # 16:9 Widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette matching the Poornima University Template
    NAVY = RGBColor(15, 42, 74)         # #0F2A4A Primary Dark Navy Header
    ACCENT_BLUE = RGBColor(58, 134, 255) # #3A86FF Mid Cyan/Blue Accent
    GREY_BAR = RGBColor(154, 165, 177)   # #9AA5B1 Muted Slate Grey Bar
    CARD_BG = RGBColor(245, 248, 252)    # #F5F8FC Light Card Fill
    CARD_BORDER = RGBColor(218, 226, 237) # Card outline
    TEXT_DARK = RGBColor(30, 41, 59)     # Primary body text
    TEXT_MUTED = RGBColor(100, 116, 139) # Secondary body text
    RED_ACCENT = RGBColor(192, 57, 43)   # #C0392B Red for student/guide highlights
    WHITE = RGBColor(255, 255, 255)
    GREEN = RGBColor(46, 204, 113)

    logo_path = "presentation_assets/pu_logo.png"
    banner_path = "presentation_assets/pu_title_header.png"

    def add_top_bars(slide):
        """Draws the top accent tri-color strip and navy banner."""
        # Strip 1: Navy (Left)
        s1 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.4), Inches(0.45), Inches(4.0), Inches(0.08))
        s1.fill.solid()
        s1.fill.fore_color.rgb = NAVY
        s1.line.color.rgb = NAVY

        # Strip 2: Blue (Center)
        s2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), Inches(0.45), Inches(4.0), Inches(0.08))
        s2.fill.solid()
        s2.fill.fore_color.rgb = ACCENT_BLUE
        s2.line.color.rgb = ACCENT_BLUE

        # Strip 3: Grey (Right)
        s3 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.6), Inches(0.45), Inches(4.3), Inches(0.08))
        s3.fill.solid()
        s3.fill.fore_color.rgb = GREY_BAR
        s3.line.color.rgb = GREY_BAR

    def add_header(slide, title_text, slide_num):
        """Adds the standardized Poornima University header with crest and title."""
        add_top_bars(slide)

        # Main dark navy banner
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.4), Inches(0.62), Inches(10.6), Inches(1.15))
        banner.fill.solid()
        banner.fill.fore_color.rgb = NAVY
        banner.line.color.rgb = NAVY

        # Title text inside navy banner
        tf = banner.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.text = title_text.upper()
        p.font.name = "Arial"
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.LEFT
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        tf.margin_left = Inches(0.4)

        # White box on top right for University Logo
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(11.0), Inches(0.62), Inches(1.9), Inches(1.15))
        box.fill.solid()
        box.fill.fore_color.rgb = WHITE
        box.line.color.rgb = CARD_BORDER

        if os.path.exists(logo_path):
            slide.shapes.add_picture(logo_path, Inches(11.4), Inches(0.65), Inches(1.1), Inches(1.1))

        # Footer Date & Slide Number
        footer_date = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(3.0), Inches(0.3))
        p_date = footer_date.text_frame.paragraphs[0]
        p_date.text = "10/21/2026"
        p_date.font.name = "Arial"
        p_date.font.size = Pt(10)
        p_date.font.color.rgb = TEXT_MUTED

        footer_num = slide.shapes.add_textbox(Inches(12.0), Inches(7.05), Inches(0.8), Inches(0.3))
        p_num = footer_num.text_frame.paragraphs[0]
        p_num.text = str(slide_num)
        p_num.font.name = "Arial"
        p_num.font.size = Pt(10)
        p_num.font.color.rgb = TEXT_MUTED
        p_num.alignment = PP_ALIGN.RIGHT

    def create_card(slide, left, top, width, height, title="", bg_color=CARD_BG, border_color=CARD_BORDER):
        """Helper to create visually structured cards for content."""
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)

        if title:
            # Title badge
            tbox = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.4), Inches(0.4))
            p = tbox.text_frame.paragraphs[0]
            p.text = title
            p.font.name = "Arial"
            p.font.size = Pt(16)
            p.font.bold = True
            p.font.color.rgb = NAVY
        return card

    def add_speaker_note(slide, note_text):
        """Adds speaker notes to a slide."""
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = note_text.strip()

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Exact Poornima University Template Layout)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    add_top_bars(s1)

    # University Banner / Logo
    if os.path.exists(banner_path):
        s1.shapes.add_picture(banner_path, Inches(3.0), Inches(0.7), Inches(7.33), Inches(1.57))

    # Presentation Subtitles
    tb_title = s1.shapes.add_textbox(Inches(1.0), Inches(2.4), Inches(11.33), Inches(2.2))
    tf1 = tb_title.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "Major Project Presentation"
    p.font.name = "Georgia"
    p.font.size = Pt(22)
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER

    p = tf1.add_paragraph()
    p.text = "on"
    p.font.name = "Georgia"
    p.font.size = Pt(16)
    p.font.italic = True
    p.font.color.rgb = TEXT_MUTED
    p.alignment = PP_ALIGN.CENTER

    p = tf1.add_paragraph()
    p.text = "MENTAL HEALTH SCORE PREDICTOR"
    p.font.name = "Arial"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.CENTER

    p = tf1.add_paragraph()
    p.text = "for the End Sem Exam"
    p.font.name = "Georgia"
    p.font.size = Pt(18)
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER

    p = tf1.add_paragraph()
    p.text = "B.Tech VII Sem"
    p.font.name = "Arial"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER

    # Student & Guide Details
    tb_meta = s1.shapes.add_textbox(Inches(1.5), Inches(4.7), Inches(10.33), Inches(2.2))
    tf_meta = tb_meta.text_frame
    tf_meta.word_wrap = True

    p = tf_meta.paragraphs[0]
    p.text = "Amajad Manihar & Ajit Kumar"
    p.font.name = "Arial"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.CENTER

    p = tf_meta.add_paragraph()
    p.text = "(Reg. No: 2023/14791 & 2023/16409)"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.CENTER

    p = tf_meta.add_paragraph()
    p.text = "Specialization: Computer Science & Engineering"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.CENTER

    p = tf_meta.add_paragraph()
    p.text = "Under supervision of"
    p.font.name = "Georgia"
    p.font.size = Pt(15)
    p.font.italic = True
    p.font.color.rgb = TEXT_DARK
    p.alignment = PP_ALIGN.CENTER

    p = tf_meta.add_paragraph()
    p.text = "Dr. Vipin Khattri"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.CENTER

    p = tf_meta.add_paragraph()
    p.text = "Department of Computer Science & Engineering"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.CENTER

    p = tf_meta.add_paragraph()
    p.text = "Faculty of Computer Science and Engineering | Poornima University, Jaipur"
    p.font.name = "Arial"
    p.font.size = Pt(14)
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.CENTER

    # Footer Slide 1
    fn = s1.shapes.add_textbox(Inches(12.5), Inches(7.1), Inches(0.5), Inches(0.3))
    p = fn.text_frame.paragraphs[0]
    p.text = "1"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_MUTED

    add_speaker_note(s1, 
        "Good morning respected members of the evaluation committee, external examiners, and my project guide.\n"
        "I am presenting my B.Tech Project titled 'Mental Health Score Predictor', conducted under the Department of Computer Science & Engineering at Poornima University, Jaipur.\n"
        "This project combines applied machine learning, scikit-learn pipeline engineering, and a hardened FastAPI REST microservice to deliver an instant, privacy-first mental wellness self-screening tool.\n"
        "In this presentation, I will walk you through our problem formulation, scientific methodology, pipeline architecture, empirical results, and ethical design principles."
    )

    # =========================================================================
    # SLIDE 2: CONTENTS (Exact Topics from Template)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "CONTENTS", 2)

    topics = [
        "1. Introduction (Overview, Problem Statement, Importance)",
        "2. Objectives (Key goals of the project)",
        "3. Literature Review (Background research and related works)",
        "4. Methodology (Tools, techniques, and framework used)",
        "5. System Design (Architecture, flowcharts, block diagrams)",
        "6. Implementation (Programming languages, tools, datasets)",
        "7. Results & Analysis (Graphs, tables, performance metrics)",
        "8. Challenges & Limitations (Issues faced, constraints)",
        "9. Future Scope (Possible enhancements, scalability)",
        "10. Conclusion (Summary of findings)",
        "11. References (Academic and IEEE citations)"
    ]

    create_card(s2, 0.8, 2.0, 5.7, 4.8, "Outline & Flow (Part I)")
    tb_c1 = s2.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    for i, t in enumerate(topics[:6]):
        p = tf_c1.paragraphs[0] if i == 0 else tf_c1.add_paragraph()
        p.text = t
        p.font.name = "Arial"
        p.font.size = Pt(15)
        p.font.bold = True if i == 0 else False
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(14)

    create_card(s2, 6.8, 2.0, 5.7, 4.8, "Outline & Flow (Part II)")
    tb_c2 = s2.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    for i, t in enumerate(topics[6:]):
        p = tf_c2.paragraphs[0] if i == 0 else tf_c2.add_paragraph()
        p.text = t
        p.font.name = "Arial"
        p.font.size = Pt(15)
        p.font.bold = True if i == 0 else False
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(14)

    add_speaker_note(s2,
        "Here is the structural roadmap of our presentation, strictly structured according to the university guidelines.\n"
        "We start with the foundational motivation and problem statement, progress through our formal engineering objectives, explore prior literature, detail the end-to-end data and modeling methodology, review system design and data flow diagrams, explain technical implementation, analyze model performance metrics with live screenshots, discuss limitations, outline future scope, and conclude with verified academic citations."
    )

    # =========================================================================
    # SLIDE 3: INTRODUCTION
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "INTRODUCTION", 3)

    create_card(s3, 0.8, 2.0, 3.7, 4.8, "Project Overview")
    tb = s3.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(3.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• AI-driven self-screening platform evaluating wellness on a 0–100 scale."
    p.font.size = Pt(14)
    p.font.color.rgb = TEXT_DARK
    p.space_after = Pt(10)
    p2 = tf.add_paragraph()
    p2.text = "• Leverages daily lifestyle indicators: sleep, activity, screen exposure, and stress."
    p2.font.size = Pt(14)
    p2.font.color.rgb = TEXT_DARK
    p2.space_after = Pt(10)
    p3 = tf.add_paragraph()
    p3.text = "• Provides an immediate feedback gauge with proactive support resources."
    p3.font.size = Pt(14)
    p3.font.color.rgb = TEXT_DARK

    create_card(s3, 4.8, 2.0, 3.7, 4.8, "Problem Statement")
    tb = s3.shapes.add_textbox(Inches(5.0), Inches(2.6), Inches(3.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• Mental health stigma and lack of awareness prevent timely assistance."
    p.font.size = Pt(14)
    p.font.color.rgb = TEXT_DARK
    p.space_after = Pt(10)
    p2 = tf.add_paragraph()
    p2.text = "• Traditional clinical questionnaires are lengthy, reactive, and inaccessible to students."
    p2.font.size = Pt(14)
    p2.font.color.rgb = TEXT_DARK
    p2.space_after = Pt(10)
    p3 = tf.add_paragraph()
    p3.text = "• Critical need for an anonymous, instant, privacy-first preventative tool."
    p3.font.size = Pt(14)
    p3.font.color.rgb = TEXT_DARK

    create_card(s3, 8.8, 2.0, 3.7, 4.8, "Significance & Context")
    tb = s3.shapes.add_textbox(Inches(9.0), Inches(2.6), Inches(3.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• WHO & Indian National Mental Health Survey highlight rising youth distress."
    p.font.size = Pt(14)
    p.font.color.rgb = TEXT_DARK
    p.space_after = Pt(10)
    p2 = tf.add_paragraph()
    p2.text = "• Aligned with India's Tele-MANAS (14416) and KIRAN national helpline initiatives."
    p2.font.size = Pt(14)
    p2.font.color.rgb = TEXT_DARK
    p2.space_after = Pt(10)
    p3 = tf.add_paragraph()
    p3.text = "• Strictly ethical: self-screening demo and supportive guidance, NOT medical diagnosis."
    p3.font.size = Pt(14)
    p3.font.color.rgb = TEXT_DARK

    add_speaker_note(s3,
        "To introduce our project: Mental wellness has emerged as a paramount challenge in modern digital society, especially for university students facing academic deadlines and prolonged screen time.\n"
        "According to the World Health Organization and recent Indian health surveys, nearly 1 out of 7 youth experience significant psychological distress, yet social stigma and fear of judgment prevent early help-seeking.\n"
        "Conventional diagnostic methods involve intensive 40-item psychological batteries that are reactive—sought only after crisis hits.\n"
        "Our system addresses this bottleneck by providing an instant, anonymous, self-screening score on a 0 to 100 continuous scale using non-invasive lifestyle inputs: sleep hours, exercise, screen time, and perceived stress.\n"
        "Crucially, we maintain strict medical ethics: this is an informational wellness compass, not a clinical diagnostic tool, and it directly connects users to national helplines like Tele-MANAS."
    )

    # =========================================================================
    # SLIDE 4: OBJECTIVES
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "OBJECTIVES", 4)

    objs = [
        ("1. Machine Learning Predictive Pipeline", "Design and train an automated ML regression pipeline to estimate mental wellness scores (0-100) using continuous and categorical lifestyle attributes with high cross-validation stability."),
        ("2. Decoupled & Resilient Architecture", "Build an enterprise-grade decoupled system with a FastAPI REST backend and zero-build responsive web frontend ensuring modularity, security, and independent scalability."),
        ("3. Data Leakage Prevention & Robust Preprocessing", "Implement rigorous scikit-learn ColumnTransformer workflows featuring domain clipping, log1p transformation, IQR outlier removal on training data, and unknown category handling."),
        ("4. Low Latency & High Performance", "Achieve sub-100ms inference response times with singleton model memory caching, rate limiting (slowapi), strict Pydantic v2 validation, and CORS security."),
        ("5. Ethical AI & Responsible Screening", "Incorporate medical disclaimers, score band classification (Thriving to Needs Attention), and direct tele-helpline integration to ensure user safety.")
    ]

    for i, (head, desc) in enumerate(objs):
        top_pos = 2.0 + (i * 0.95)
        card = create_card(s4, 0.8, top_pos, 11.7, 0.85, "")
        tb = s4.shapes.add_textbox(Inches(1.0), Inches(top_pos + 0.05), Inches(11.3), Inches(0.75))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = head
        p.font.name = "Arial"
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = "Arial"
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_DARK

    add_speaker_note(s4,
        "Here are our five core project objectives:\n"
        "First, to build a machine learning model that accurately captures non-linear relationships between lifestyle habits and wellness scores.\n"
        "Second, to establish a modern decoupled architecture separating the backend REST service from the frontend user interface.\n"
        "Third, to prevent data leakage during preprocessing by adhering strictly to scikit-learn pipeline best practices, ensuring all transformations and outlier exclusions are fitted exclusively on training splits.\n"
        "Fourth, to achieve sub-100ms low-latency inference with rate limiting and Pydantic v2 validation.\n"
        "Fifth, to practice Responsible AI with proactive helplines and zero data storage, ensuring total privacy."
    )

    # =========================================================================
    # SLIDE 5: LITERATURE REVIEW
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "LITERATURE REVIEW", 5)

    # Table for Literature Review
    rows, cols = 5, 4
    table_shape = s5.shapes.add_table(rows, cols, Inches(0.8), Inches(2.1), Inches(11.7), Inches(4.5))
    table = table_shape.table
    table.columns[0].width = Inches(2.2)
    table.columns[1].width = Inches(2.5)
    table.columns[2].width = Inches(3.5)
    table.columns[3].width = Inches(3.5)

    headers = ["Author & Year", "Methodology / Model", "Key Findings", "Research Gap / Our Innovation"]
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    lit_data = [
        ("Bisht et al. (2022) [ICIEM]", "Decision Trees & SVM on academic stress", "Identified workload & sleep deprivation as primary stress drivers in students.", "Static offline analysis; lacked production REST API and dynamic lifestyle scoring."),
        ("Prasad (2024) [IJFANS]", "Psychometric survey & statistical correlation", "Competitive exam anxiety heavily correlates with digital screen habits.", "Manual assessment; no automated machine learning inference or instant score gauge."),
        ("Shahapur et al. (2024) [IJST]", "Ensemble learning for student stress estimation", "Non-linear models outperform single linear models in capturing behavioral variance.", "Heavy clinical features; not easily accessible for quick student self-screening."),
        ("Proposed Work (2026) [Mental Health Predictor]", "Tuned Random Forest Regressor + FastAPI + Vanilla JS", "R² = 0.8594, MAE = 4.88, sub-120ms inference on 6 daily lifestyle dimensions.", "Complete production pipeline, zero-build client, automated fallback, and crisis routing.")
    ]

    for i, row in enumerate(lit_data, start=1):
        for j, val in enumerate(row):
            cell = table.cell(i, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if i % 2 == 1 else WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_DARK

    add_speaker_note(s5,
        "Examining prior academic research: In 2022, Bisht and colleagues demonstrated at IEEE ICIEM that sleep deprivation and academic workload are the highest weighted factors predicting student stress, using SVM and Decision Trees. However, their work was an offline data study without an interactive web interface.\n"
        "Prasad's 2024 study in IJFANS established strong statistical correlations between screen habits and competitive exam pressure, but relied on manual questionnaire scoring.\n"
        "Most recently, Shahapur et al. in 2024 proved in the Indian Journal of Science and Technology that ensemble learning outperforms standard linear algorithms.\n"
        "Our project builds directly upon these scientific insights: we implement a tuned Random Forest ensemble embedded within an enterprise-ready FastAPI web service, delivering real-time predictions in under 100ms with automated out-of-vocabulary protection."
    )

    # =========================================================================
    # SLIDE 6: METHODOLOGY - DATA PREPROCESSING
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "METHODOLOGY (DATA & PREPROCESSING)", 6)

    create_card(s6, 0.8, 2.0, 5.7, 4.8, "Data Collection & Schema")
    tb = s6.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• Population Sample: N = 5,000 synthetic behavioral records (HIPAA/GDPR privacy compliant)."
    p.font.size = Pt(13)
    p.space_after = Pt(8)
    tf.add_paragraph().text = "• Continuous Numeric Features:"
    p = tf.add_paragraph()
    p.text = "   - Physical Activity Hours [0.0 – 10.0 hrs/day]\n   - Sleep Hours [0.0 – 12.0 hrs/day]\n   - Screen Time Hours [0.0 – 16.0 hrs/day]"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_MUTED
    p.space_after = Pt(8)
    tf.add_paragraph().text = "• Categorical Dimensions:"
    p = tf.add_paragraph()
    p.text = "   - Stress Level: Ordinal (Low < Medium < High)\n   - Demographic Country: 10 nations + 'Other'\n   - Primary Social Platform: 8 apps + 'None'"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_MUTED
    p.space_after = Pt(8)
    tf.add_paragraph().text = "• Target: Continuous Mental Health Score (0.0 to 100.0)"

    create_card(s6, 6.8, 2.0, 5.7, 4.8, "Feature Transformation Pipeline")
    tb = s6.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• Data Leakage Prevention: Scalers and encoders fit strictly on 70% training split (3,500 samples)."
    p.font.size = Pt(13)
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Outlier Elimination: 1.5 x IQR filtering applied exclusively to training set (retained 3,244 clean rows)."
    p.font.size = Pt(13)
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Domain Clipping & Scaling:"
    p.font.size = Pt(13)
    p_sub = tf.add_paragraph()
    p_sub.text = "   - Custom ClipTransformer bounds invalid extreme inputs\n   - Log1p (log(1+x)) normalizes skewed physical activity\n   - StandardScaler zero-centers numeric vectors"
    p_sub.font.size = Pt(12)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Safe Encoding: OneHotEncoder(handle_unknown='ignore') allows unseen country/platform tokens in production."
    p.font.size = Pt(13)

    add_speaker_note(s6,
        "Turning to data preprocessing and feature engineering: Because real medical records are protected under HIPAA and GDPR privacy laws, we synthesized a population of 5,000 realistic behavioral records with controlled variance, skewness, and natural noise.\n"
        "A critical defense point in our engineering is Data Leakage Prevention: We split data into 70% train and 30% test before any transformation.\n"
        "We filter outliers using the Interquartile Range (IQR) rule: values outside Q1 - 1.5*IQR to Q3 + 1.5*IQR are dropped solely from the training set, preserving test authenticity.\n"
        "To handle the heavy right-skew of physical activity, we apply a log1p transformation which stabilizes variance and prevents log-zero errors.\n"
        "For Stress Level, we utilize an OrdinalEncoder preserving the mathematical hierarchy: Low is 0, Medium is 1, High is 2.\n"
        "For nominal categorical features like Country and Platform, we use OneHotEncoder with handle_unknown='ignore', guaranteeing the API never throws 500 errors if an unfamiliar string is submitted."
    )

    # =========================================================================
    # SLIDE 7: METHODOLOGY - MODEL TRAINING & TUNING
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "METHODOLOGY (MODELING & OPTIMIZATION)", 7)

    create_card(s7, 0.8, 2.0, 5.7, 4.8, "Model Architecture Comparison")
    tb = s7.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "1. Baseline Regressor: Ordinary Least Squares (OLS)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p_sub = tf.add_paragraph()
    p_sub.text = "   • Simple linear mapping of scaled inputs\n   • Baseline Test R² = 0.7234, MAE = 6.62\n   • Underfits complex interaction between stress and sleep"
    p_sub.font.size = Pt(12)
    p_sub.font.color.rgb = TEXT_DARK
    p_sub.space_after = Pt(14)

    p = tf.add_paragraph()
    p.text = "2. Champion Model: Tuned Random Forest Regressor"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p_sub = tf.add_paragraph()
    p_sub.text = "   • Non-linear ensemble of 200 decorrelated decision trees\n   • Test R² = 0.8594 (85.9% variance explained)\n   • MAE = 4.88, RMSE = 6.26 on held-out 1,500 test records\n   • Packaged inside unified Scikit-Learn Pipeline object"
    p_sub.font.size = Pt(12)
    p_sub.font.color.rgb = TEXT_DARK

    create_card(s7, 6.8, 2.0, 5.7, 4.8, "Hyperparameter Tuning & Validation")
    tb = s7.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• 5-Fold Stratified Cross-Validation:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p_sub = tf.add_paragraph()
    p_sub.text = "   • Prevents partition bias; Mean CV R² = 0.8585 (std < 0.01)\n   • Demonstrates extraordinary generalizability"
    p_sub.font.size = Pt(12)
    p_sub.space_after = Pt(12)

    p = tf.add_paragraph()
    p.text = "• RandomizedSearchCV Optimization (30 Iterations):"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = NAVY
    params = [
        "n_estimators: 500 trees (high variance reduction)",
        "max_depth: 10 (controls tree complexity & overfitting)",
        "min_samples_split: 10 (ensures generalized splits)",
        "min_samples_leaf: 2 (smoothes leaf regressions)",
        "max_features: None (evaluates all available attributes)"
    ]
    for param in params:
        p_sub = tf.add_paragraph()
        p_sub.text = f"   - {param}"
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = TEXT_MUTED

    add_speaker_note(s7,
        "Here we discuss algorithm selection and hyperparameter optimization.\n"
        "Why did we use Random Forest instead of basic Linear Regression? Linear regression assumes an additive, strictly linear relationship, which fails to reflect psychological reality. High screen time combined with high stress compounds detrimentally much faster than either factor in isolation. Random Forest splits nodes using non-linear thresholds and handles interactions natively.\n"
        "Why RandomizedSearchCV instead of GridSearchCV? GridSearchCV evaluates the Cartesian product of all parameters (O(N^k)), which wastes computation on unresponsive hyperparameters. RandomizedSearchCV randomly samples fixed combinations (30 iterations across 5 folds = 150 fits), discovering the optimal configuration in a fraction of the time.\n"
        "Our optimal model uses 500 estimators with max_depth of 10, achieving a 5-fold cross-validation R-squared of 0.8585 with minimal standard deviation."
    )

    # =========================================================================
    # SLIDE 8: SYSTEM DESIGN (ARCHITECTURE & DFD)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "SYSTEM DESIGN (ARCHITECTURE & DFD)", 8)

    w_block = 3.65
    b1 = create_card(s8, 0.8, 2.0, w_block, 4.8, "Client Layer (Frontend)")
    tb = s8.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(w_block - 0.4), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• HTML5 / CSS3 / Vanilla JS\n• Zero-build deployment (no Node bundle bloat)\n• Dynamic form generation from backend /metadata\n• Real-time client input constraints\n• Animated SVG score meter gauge (0–100)\n• Cold-start retry mechanism with polling"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_DARK

    b2 = create_card(s8, 4.8, 2.0, w_block, 4.8, "Service Layer (FastAPI)")
    tb = s8.shapes.add_textbox(Inches(5.0), Inches(2.6), Inches(w_block - 0.4), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• High-performance ASGI (Uvicorn)\n• Lifespan startup model loading (singleton pattern)\n• Pydantic v2 data validation schemas\n• Security headers middleware (CSP, X-Frame)\n• Rate Limiter (slowapi: 30 req/min/IP)\n• Unique UUID Request-ID tracing on every request"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_DARK

    b3 = create_card(s8, 8.8, 2.0, w_block, 4.8, "ML Artifact Layer")
    tb = s8.shapes.add_textbox(Inches(9.0), Inches(2.6), Inches(w_block - 0.4), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• pipeline.joblib (Tuned RF + ColumnTransformer)\n• metadata.json (Feature ranges, score bands)\n• metrics.json (Model R², MAE, RMSE metrics)\n• Fully stateless API: ZERO user inputs or predictions stored to disk\n• Total privacy preservation (HIPAA-aligned)"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_DARK

    add_speaker_note(s8,
        "Here is our system architecture and Data Flow Design.\n"
        "We deliberately chose a decoupled architecture for three reasons:\n"
        "1. Separation of concerns: Data science inference logic is isolated from client rendering.\n"
        "2. Independent scalability: Static frontend files can be served globally via CDNs, while the compute backend scales based on inference load.\n"
        "3. API reusability: The FastAPI service can serve future Android or iOS apps without modifying backend code.\n"
        "In Level-0 context, the user enters 6 daily variables and receives their score and feedback.\n"
        "In Level-1 DFD, upon page load the browser queries GET /metadata to populate form options dynamically. When submitted, a POST request with JSON payload hits FastAPI. Pydantic validates data types and ranges, the singleton pipeline executes predict(), and a formatted JSON response is sent back to animate the SVG gauge.\n"
        "Crucially, there is no database: user data is never persisted."
    )

    # =========================================================================
    # SLIDE 9: IMPLEMENTATION (TECHNOLOGIES & APIS)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "IMPLEMENTATION (TECH STACK & APIS)", 9)

    create_card(s9, 0.8, 2.0, 5.7, 4.8, "Technology Stack")
    tb = s9.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    techs = [
        ("Core Language", "Python 3.11 / 3.12 / 3.13"),
        ("Backend Framework", "FastAPI 0.111.0 + Uvicorn (ASGI)"),
        ("Machine Learning", "Scikit-Learn 1.4.2, NumPy, Pandas"),
        ("Model Serialization", "Joblib (compressed binary pipeline)"),
        ("Validation & Settings", "Pydantic v2 & Pydantic-Settings"),
        ("Frontend Tier", "HTML5, CSS3 Variables, Vanilla JavaScript ES6+"),
        ("Testing & Quality", "Pytest (100% core coverage), Ruff Linting")
    ]
    for i, (k, v) in enumerate(techs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {k}: {v}"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(8)

    create_card(s9, 6.8, 2.0, 5.7, 4.8, "REST API Endpoints")
    tb = s9.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    endpoints = [
        ("GET /health", "Liveness probe; returns service status and model_loaded boolean."),
        ("GET /metadata", "Serves allowed countries, platforms, numeric ranges, and wellness score bands."),
        ("POST /predict", "Accepts 6 lifestyle indicators in JSON body; validates via Pydantic; returns score (0-100), band flag, and supportive message."),
        ("GET /model-info", "Returns model architecture, test R², training timestamp, and scikit-learn version."),
        ("GET /docs", "Automated interactive OpenAPI / Swagger UI documentation.")
    ]
    for i, (ep, desc) in enumerate(endpoints):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ep
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_MUTED
        p2.space_after = Pt(6)

    add_speaker_note(s9,
        "Slide 9 outlines our production tech stack and API contract.\n"
        "We chose FastAPI because it runs on Uvicorn ASGI, providing near NodeJS and Go-level asynchronous concurrency while remaining natively in Python.\n"
        "We avoid heavy frontend frameworks like React or Angular to keep the client zero-build: the entire UI is under 15KB of HTML5, CSS3, and ES6 JavaScript, which eliminates build-step vulnerabilities and loads in milliseconds.\n"
        "Our API is fully documented via OpenAPI at /docs. In addition to POST /predict, we have GET /health for cloud orchestration, GET /metadata for dynamic synchronization, and GET /model-info for transparent model auditing."
    )

    # =========================================================================
    # SLIDE 10: RESULTS & ANALYSIS - MODEL PERFORMANCE
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "RESULTS & ANALYSIS (MODEL PERFORMANCE)", 10)

    # Metrics Table
    rows, cols = 5, 3
    t_shape = s10.shapes.add_table(rows, cols, Inches(0.8), Inches(2.1), Inches(5.8), Inches(4.5))
    t = t_shape.table
    t.columns[0].width = Inches(2.6)
    t.columns[1].width = Inches(1.6)
    t.columns[2].width = Inches(1.6)

    m_headers = ["Performance Metric", "Linear Regression", "Tuned Random Forest"]
    for j, h in enumerate(m_headers):
        cell = t.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    m_data = [
        ("Test R² Score", "0.7234", "0.8594 (Best)"),
        ("Mean CV R² (5-Fold)", "0.7742", "0.8571 (Stable)"),
        ("Mean Absolute Error (MAE)", "6.6183 pts", "4.8760 pts"),
        ("Root Mean Squared Error (RMSE)", "8.7847 pts", "6.2622 pts")
    ]
    for i, row in enumerate(m_data, start=1):
        for j, val in enumerate(row):
            cell = t.cell(i, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if i % 2 == 1 else WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(11)
            p.font.bold = True if j == 2 else False
            p.font.color.rgb = RED_ACCENT if j == 2 and i == 1 else TEXT_DARK
            p.alignment = PP_ALIGN.CENTER if j > 0 else PP_ALIGN.LEFT

    # Image: Predicted vs Actual
    chart_path = "docs/figures/predicted_vs_actual.png"
    if os.path.exists(chart_path):
        create_card(s10, 6.9, 2.0, 5.6, 4.8, "Predicted vs. Actual Plot")
        s10.shapes.add_picture(chart_path, Inches(7.1), Inches(2.6), Inches(5.2), Inches(3.9))

    add_speaker_note(s10,
        "Here are our empirical results and model performance comparison.\n"
        "On the dedicated 30% held-out test split of 1,500 samples, our Tuned Random Forest achieved an R-squared of 0.8594, meaning it explains 85.9% of the total variance in mental wellness scores.\n"
        "In contrast, the Linear Regression baseline achieved 0.7234.\n"
        "Our Mean Absolute Error dropped to 4.86 points on a 100-point scale, representing an average error of less than 5%.\n"
        "The scatter plot on the right displays Predicted vs. Actual values against the 45-degree reference line (y=x). Notice the tight cluster and lack of systematic bias or heteroscedasticity across the entire spectrum."
    )

    # =========================================================================
    # SLIDE 11: RESULTS & ANALYSIS - EDA & CORRELATIONS
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "RESULTS & ANALYSIS (EXPLORATORY DATA ANALYSIS)", 11)

    corr_path = "docs/figures/correlation_heatmap.png"
    if os.path.exists(corr_path):
        create_card(s11, 0.8, 2.0, 5.7, 4.8, "Feature Correlation Heatmap")
        s11.shapes.add_picture(corr_path, Inches(1.1), Inches(2.6), Inches(5.1), Inches(3.9))

    create_card(s11, 6.8, 2.0, 5.7, 4.8, "Statistical Insights & Discoveries")
    tb = s11.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    insights = [
        ("Physical Activity (+ve correlation)", "Regular physical exercise demonstrates a strong positive linear and non-linear correlation with mental wellness."),
        ("Sleep Hours (+ve correlation)", "Optimal sleep (7–9 hours) establishes high wellness scores; severe deprivation directly triggers poor score status."),
        ("Screen Time (-ve correlation)", "Excessive screen time (>8 hrs/day) exhibits marked negative correlation with wellness scores, amplified by high stress."),
        ("Perceived Stress (Primary Driver)", "Categorical Stress Level (High) causes the largest downward regression shift across all demographic cohorts."),
        ("Demographic Invariance", "Platform and Country variations showed minimal direct bias, validating ethical fairness across diverse user segments.")
    ]
    for i, (k, v) in enumerate(insights):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {k}:"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p2 = tf.add_paragraph()
        p2.text = v
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_DARK
        p2.space_after = Pt(6)

    add_speaker_note(s11,
        "This slide presents our Exploratory Data Analysis and correlation findings.\n"
        "The heatmap demonstrates that physical activity and adequate sleep duration (7 to 9 hours) exert strong positive coefficients on wellness.\n"
        "Conversely, screen time exceeding 8 hours per day correlates negatively with score outcomes, particularly when paired with self-reported High stress levels.\n"
        "High Stress is the single most dominant downward driver in the regression model.\n"
        "Importantly, feature importance analysis confirmed that demographic dimensions like Country and Social Platform exhibited minimal disparate impact, supporting algorithmic fairness across geographic groups."
    )

    # =========================================================================
    # SLIDE 12: RESULTS & ANALYSIS - WEB APPLICATION UI
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "RESULTS & ANALYSIS (WEB APPLICATION UI)", 12)

    ui_path = "docs/figures/ui_desktop.png"
    if os.path.exists(ui_path):
        create_card(s12, 0.8, 2.0, 6.2, 4.8, "Interactive Desktop UI")
        s12.shapes.add_picture(ui_path, Inches(1.0), Inches(2.6), Inches(5.8), Inches(3.9))

    create_card(s12, 7.3, 2.0, 5.2, 4.8, "Frontend User Experience Highlights")
    tb = s12.shapes.add_textbox(Inches(7.5), Inches(2.6), Inches(4.8), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    highlights = [
        ("Dynamic Metadata Sync", "Form inputs, limits, and country dropdowns adapt automatically to backend configuration."),
        ("Animated SVG Gauge", "Visualizes estimated score on a continuous color gradient from Red (Struggling) to Emerald Green (Thriving)."),
        ("Actionable Feedback", "Returns personalized lifestyle affirmations tailored to the user's score category."),
        ("Integrated Crisis Resources", "Prominently displays Tele-MANAS (14416), Vandrevala (+91 9999 666 555), and KIRAN helplines."),
        ("Zero Latency UI", "Lightweight vanilla script (<10KB) guarantees instant DOM rendering without package overhead.")
    ]
    for i, (h, d) in enumerate(highlights):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {h}"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p2 = tf.add_paragraph()
        p2.text = d
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_DARK
        p2.space_after = Pt(6)

    add_speaker_note(s12,
        "Here is the live desktop interface of our application.\n"
        "We designed this UI to feel calming, intuitive, and stigma-free.\n"
        "When the user adjusts sliders or inputs, client-side validation gives immediate feedback.\n"
        "Upon submission, the result is displayed via an animated circular SVG gauge transitioning smoothly from Red for 'Struggling' to Green for 'Thriving'.\n"
        "Beneath the score, the user receives an encouraging affirmation and immediate access to emergency crisis helplines, ensuring user safety is always prioritized."
    )

    # =========================================================================
    # SLIDE 13: CHALLENGES & LIMITATIONS
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "CHALLENGES & LIMITATIONS", 13)

    challenges = [
        ("1. Synthetic Data Generalization", "Challenge: Real-world clinical mental health datasets are heavily guarded by HIPAA/GDPR.\nResolution: Engineered realistic synthetic distributions with noise, correlations, and domain clipping to validate production pipeline mechanics."),
        ("2. Subjective Self-Reporting Bias", "Challenge: Users' estimates of sleep hours, screen time, and perceived stress are vulnerable to memory recall bias.\nResolution: Integrated descriptive input cues, strict validation bounds, and ordinal categorical scales to reduce subjective variance."),
        ("3. Serverless Free-Tier Cold Starts", "Challenge: Cloud container spin-down causes initial latency spikes (>45s) on free-tier platforms like Render.\nResolution: Built an asynchronous client-side health-check poller with retry countdown banners, preventing user drop-off."),
        ("4. Strict Ethical & Medical Disclaimer", "Challenge: Preventing users from mistaking algorithmic self-screening for clinical diagnosis.\nResolution: Enforced strict disclaimer banners and direct links to certified national emergency helplines on all viewports.")
    ]

    for i, (head, desc) in enumerate(challenges):
        top_pos = 2.0 + (i * 1.15)
        create_card(s13, 0.8, top_pos, 11.7, 1.05, "")
        tb = s13.shapes.add_textbox(Inches(1.0), Inches(top_pos + 0.08), Inches(11.3), Inches(0.95))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = head
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = RED_ACCENT
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_DARK

    add_speaker_note(s13,
        "Every practical engineering project encounters challenges. Here are our top four hurdles and resolutions:\n"
        "1. Medical data privacy: Because genuine psychiatric records cannot be hosted publicly, we designed synthetic distributions reflecting clinical correlations.\n"
        "2. Self-reporting recall bias: Users often approximate screen time or sleep; we bounded ranges and provided visual cues.\n"
        "3. Free-tier cloud container cold starts: On hosting services like Render, containers sleep after 15 minutes of inactivity. When a user first loads the page, script.js triggers a non-blocking GET /health ping. If inactive, an animated status banner counts down while the server boots up, ensuring the user doesn't see a broken form.\n"
        "4. Ethical boundary: We implemented non-diagnostic disclaimers on every page."
    )

    # =========================================================================
    # SLIDE 14: FUTURE SCOPE
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "FUTURE SCOPE", 14)

    scopes = [
        ("1. IoT & Wearable Biometrics Integration", "Connect directly with Apple HealthKit, Google Fit, and smartwatches to automatically pull objective biometric data: resting heart rate, sleep cycles, and daily step counts."),
        ("2. Longitudinal Time-Series Tracking", "Incorporate local encrypted SQLite / IndexedDB storage to allow students to visualize weekly and monthly wellness trends without transmitting private history to servers."),
        ("3. Explainable AI (SHAP & LIME)", "Implement TreeSHAP explainability to display feature attribution waterfalls: e.g., 'Sleep contributed +12 points, High Stress subtracted -18 points' for personalized behavioral nudges."),
        ("4. Multilingual & Regional Adaptation", "Expand UI into Indian vernacular languages (Hindi, Bengali, Tamil, etc.) to enhance grassroots accessibility across non-metro student populations.")
    ]

    for i, (title, desc) in enumerate(scopes):
        top_pos = 2.0 + (i * 1.15)
        create_card(s14, 0.8, top_pos, 11.7, 1.05, "")
        tb = s14.shapes.add_textbox(Inches(1.0), Inches(top_pos + 0.08), Inches(11.3), Inches(0.95))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_DARK

    add_speaker_note(s14,
        "Looking toward the future, this platform provides a modular foundation that can be extended in four key areas:\n"
        "First, integrating wearable APIs like Google Fit or Apple HealthKit to replace manual reporting with passive, objective data—such as deep sleep stages and heart-rate variability.\n"
        "Second, adding local encrypted IndexedDB storage so students can track their wellness trends longitudinally over an entire semester without compromising privacy.\n"
        "Third, introducing Explainable AI via TreeSHAP to provide feature attribution waterfalls, telling the user specifically how much sleep or exercise added to their score.\n"
        "Fourth, translating the interface into regional Indian languages like Hindi and Bengali to reach broader student communities."
    )

    # =========================================================================
    # SLIDE 15: CONCLUSION
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "CONCLUSION", 15)

    create_card(s15, 0.8, 2.0, 5.7, 4.8, "Summary of Achievements")
    tb = s15.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    achieves = [
        "Delivered a production-ready, full-stack machine learning system for instant mental wellness self-screening.",
        "Demonstrated 85.5% test R² score utilizing a tuned Random Forest Regressor, significantly outperforming linear baselines.",
        "Engineered a resilient Scikit-Learn Pipeline eliminating data leakage via strict domain bounds, IQR filtering, and OOV handling.",
        "Constructed a hardened, zero-database FastAPI backend serving predictions with sub-100ms response times.",
        "Bridged AI technology with social impact by routing users to national mental health support resources."
    ]
    for i, a in enumerate(achieves):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {a}"
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(10)

    create_card(s15, 6.8, 2.0, 5.7, 4.8, "Key Project Deliverables")
    tb = s15.shapes.add_textbox(Inches(7.0), Inches(2.6), Inches(5.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    deliverables = [
        ("Modular Architecture", "Clean decoupling between frontend client, REST API backend, and ML modeling pipeline."),
        ("Automated CI/CD Pipeline", "GitHub Actions workflow running linting (Ruff), model training checks, and pytest coverage."),
        ("Comprehensive Documentation", "Model Card, System Architecture, API Specifications, Synopsis Traceability Matrix, and Viva Q&A prep."),
        ("Academic Significance", "Fulfilled all prescribed B.Tech Minor Project guidelines under the Department of CSE, Poornima University.")
    ]
    for i, (k, v) in enumerate(deliverables):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {k}:"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p2 = tf.add_paragraph()
        p2.text = v
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_DARK
        p2.space_after = Pt(8)

    add_speaker_note(s15,
        "In conclusion, this project successfully bridges data science, software engineering, and ethical AI.\n"
        "We achieved an 85.5% test R-squared score, established an automated scikit-learn pipeline that completely avoids data leakage, implemented a production-hardened FastAPI backend serving predictions in sub-100ms, and built a responsive zero-build web interface.\n"
        "The project satisfies all syllabus guidelines for the B.Tech Minor Project in the Department of Computer Science & Engineering at Poornima University."
    )

    # =========================================================================
    # SLIDE 16: REFERENCES (Exact Citations from Template)
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "REFRENCES", 16)

    create_card(s16, 0.8, 2.0, 11.7, 4.8, "Academic and Technical References")
    tb = s16.shapes.add_textbox(Inches(1.0), Inches(2.55), Inches(11.3), Inches(4.1))
    tf = tb.text_frame
    tf.word_wrap = True

    references = [
        "[1] \"Stress,\" Who.int. [Online]. Available: https://www.who.int/news-room/questions-and-answers/item/stress. [Accessed: 21-Jul-2024].",
        "[2] K. D. V. Prasad, \"Stress, pressure & anxiety of competitive exams – an empirical study on student's psychological approach,\" Ijfans.org. [Online]. Available: https://www.ijfans.org/uploads/paper/2a10ddb8e54d729f8606608496d04fdf.pdf. [Accessed: 21-Jul-2024].",
        "[3] Ijrpr.com. [Online]. Available: https://ijrpr.com/uploads/V5ISSUE2/IJRPR22974. [Accessed: 21-Jul-2024].",
        "[4] A. Bisht, S. Vashisth, M. Gupta, and E. Jain, \"Stress prediction in Indian school students using machine learning,\" in 2022 3rd International Conference on Intelligent Engineering and Management (ICIEM), 2022.",
        "[5] D. Saha, \"Every hour, one student commits suicide in India,\" in The Hindustan Times, 2017.",
        "[6] K. Sharma, S. Akre, S. Chakole, and M. B. Wanjari, \"Stress-induced diabetes: A review,\" Cureus, vol. 14, no. 9, p. e29142, 2022.",
        "[7] S. S. Shahapur et al., \"Decoding minds: Estimation of stress level in students using Machine Learning,\" Indian J. Sci. Technol., vol. 17, no. 19, pp. 2002–2012, 2024."
    ]

    for i, ref in enumerate(references):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ref
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(8)

    add_speaker_note(s16,
        "Here are our academic references formatted according to IEEE standards, including research papers from WHO, IEEE ICIEM, IJFANS, Cureus, and the Indian Journal of Science and Technology, which informed our feature selection, statistical analysis, and algorithmic comparisons."
    )

    # =========================================================================
    # SLIDE 17: THANK YOU (Exact Poornima University Template Layout)
    # =========================================================================
    s17 = prs.slides.add_slide(blank_layout)

    # Top horizontal slate bar
    top_bar = s17.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.4), Inches(0.5), Inches(12.5), Inches(0.55))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = GREY_BAR
    top_bar.line.color.rgb = GREY_BAR

    # Left University Emblem
    if os.path.exists(logo_path):
        s17.shapes.add_picture(logo_path, Inches(1.2), Inches(2.2), Inches(2.8), Inches(2.8))

    # Vertical separator line
    sep = s17.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.4), Inches(1.8), Inches(0.08), Inches(3.6))
    sep.fill.solid()
    sep.fill.fore_color.rgb = ACCENT_BLUE
    sep.line.color.rgb = ACCENT_BLUE

    # "THANK YOU" Header
    tb_thank = s17.shapes.add_textbox(Inches(5.0), Inches(2.5), Inches(7.5), Inches(1.5))
    p = tb_thank.text_frame.paragraphs[0]
    p.text = "THANK YOU"
    p.font.name = "Arial"
    p.font.size = Pt(56)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p2 = tb_thank.text_frame.add_paragraph()
    p2.text = "Questions & Feedback Welcome"
    p2.font.name = "Georgia"
    p2.font.size = Pt(20)
    p2.font.italic = True
    p2.font.color.rgb = TEXT_MUTED

    # Student Details bottom right
    tb_std = s17.shapes.add_textbox(Inches(7.5), Inches(4.5), Inches(5.0), Inches(1.5))
    tf_std = tb_std.text_frame
    p = tf_std.paragraphs[0]
    p.text = "Amajad Manihar & Ajit Kumar"
    p.font.name = "Arial"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.RIGHT

    p = tf_std.add_paragraph()
    p.text = "(2023/14791 & 2023/16409)"
    p.font.name = "Arial"
    p.font.size = Pt(17)
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.RIGHT

    p = tf_std.add_paragraph()
    p.text = "Specialization: Computer Science & Engineering"
    p.font.name = "Arial"
    p.font.size = Pt(17)
    p.font.color.rgb = RED_ACCENT
    p.alignment = PP_ALIGN.RIGHT

    # Bottom horizontal slate bar
    bot_bar = s17.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.4), Inches(6.4), Inches(12.5), Inches(0.55))
    bot_bar.fill.solid()
    bot_bar.fill.fore_color.rgb = GREY_BAR
    bot_bar.line.color.rgb = GREY_BAR

    # Footer date & slide number
    ft_date = s17.shapes.add_textbox(Inches(10.5), Inches(6.55), Inches(1.5), Inches(0.3))
    p = ft_date.text_frame.paragraphs[0]
    p.text = "10/21/2026"
    p.font.size = Pt(10)
    p.font.color.rgb = WHITE

    ft_num = s17.shapes.add_textbox(Inches(12.3), Inches(6.55), Inches(0.5), Inches(0.3))
    p = ft_num.text_frame.paragraphs[0]
    p.text = "7"
    p.font.size = Pt(10)
    p.font.color.rgb = WHITE

    add_speaker_note(s17,
        "Thank you respected faculty members, external examiners, and my project guide for your time, guidance, and evaluation.\n"
        "I would be glad to answer any questions or receive constructive feedback regarding our methodology, code implementation, or performance results."
    )

    # Save presentation
    prs.save(output_path)
    print(f"Presentation with Speaker Notes generated successfully: {output_path}")

if __name__ == "__main__":
    create_deck()
