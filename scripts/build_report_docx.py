"""
scripts/build_report_docx.py
============================
Generates the complete, publication-ready Minor Project Report (.docx)
for the "Mental Health Score Predictor" project strictly conforming to the
official Poornima University report guidelines, structure, and formatting.
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    """Sets background color of a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Sets cell padding (in dxa: 20 dxa = 1 pt)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def set_table_borders(table, color="B0BEC5", sz="4"):
    """Applies clean subtle borders to a table."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def add_page_number(run):
    """Inserts a dynamic PAGE number field into a run."""
    fldSimple = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    run._r.append(fldSimple)

def add_thick_line_after_chapter(doc):
    """Adds a thick horizontal line (2.25 pt = 18 eighths of a pt) after chapter heading."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(18)
    pBdr = parse_xml(f'''
        <w:pBdr {nsdecls("w")}>
            <w:bottom w:val="single" w:sz="18" w:space="1" w:color="0F2A4A"/>
        </w:pBdr>
    ''')
    p._p.get_or_add_pPr().append(pBdr)

def create_report():
    doc = Document()

    # Define standard styles & document properties
    # Page setup: A4 paper size
    # Width: 8.27 in (21.0 cm), Height: 11.69 in (29.7 cm)
    # Margins: Top: 1", Bottom: 1.15", Left: 1.5", Right: 0.6"
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.15)
    section.left_margin = Inches(1.5)
    section.right_margin = Inches(0.6)

    # Base Normal style
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    font.color.rgb = RGBColor(0, 0, 0)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.space_after = Pt(0)
    style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    pu_logo_path = "presentation_assets/pu_logo.png"
    if not os.path.exists(pu_logo_path):
        pu_logo_path = "presentation_assets/extracted/image2.png"

    # =========================================================================
    # 1. COVER PAGE (Unnumbered / Prelim i)
    # =========================================================================
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("A\nMINOR PROJECT REPORT\nON")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    # Project Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(14)
    r_title = p_title.add_run("MENTAL HEALTH SCORE PREDICTOR")
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(22)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(192, 57, 43)

    # Award Text
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(4)
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("Submitted in partial fulfilment of the requirements\nfor the award of the Degree of\n")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(13)
    r_deg = p_sub.add_run("BACHELOR OF TECHNOLOGY")
    r_deg.font.name = "Times New Roman"
    r_deg.font.size = Pt(15)
    r_deg.font.bold = True
    r_deg.font.color.rgb = RGBColor(15, 42, 74)

    # University Logo
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(8)
    p_logo.paragraph_format.space_after = Pt(10)
    if os.path.exists(pu_logo_path):
        p_logo.add_run().add_picture(pu_logo_path, width=Inches(1.5))

    # Academic Session
    p_sess = doc.add_paragraph()
    p_sess.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sess.paragraph_format.space_before = Pt(4)
    p_sess.paragraph_format.space_after = Pt(24)
    r_sess = p_sess.add_run("Poornima University, Jaipur\n(Academic Session: 2026-27)")
    r_sess.font.name = "Times New Roman"
    r_sess.font.size = Pt(13)
    r_sess.font.bold = True
    r_sess.font.color.rgb = RGBColor(15, 42, 74)

    # Submitted By & Submitted To Table
    meta_table = doc.add_table(rows=1, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    cell_by, cell_to = meta_table.rows[0].cells
    cell_by.width = Inches(3.2)
    cell_to.width = Inches(3.2)

    # Submitted By cell
    p_by = cell_by.paragraphs[0]
    p_by.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p_by.add_run("Submitted By:\n")
    r.font.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(15, 42, 74)
    r_sname = p_by.add_run("Amajad Manihar (2023/14791)\nAjit Kumar (2023/16409)\n")
    r_sname.font.bold = True
    r_sname.font.size = Pt(12)
    r_sname.font.color.rgb = RGBColor(192, 57, 43)
    r_reg = p_by.add_run("IVth Year, Computer Science & Engg.")
    r_reg.font.size = Pt(11)

    # Submitted To cell
    p_to = cell_to.paragraphs[0]
    p_to.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p_to.add_run("Submitted To:\n")
    r.font.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(15, 42, 74)
    r_dept = p_to.add_run("Department of CSE\nFaculty of Computer Science & Engg.\nPoornima University, Jaipur\nRamchandrapura, Sitapura Ext.\nJaipur, Rajasthan - 303905")
    r_dept.font.size = Pt(11)

    doc.add_page_break()

    # =========================================================================
    # 2. CANDIDATE'S DECLARATION (Page ii)
    # =========================================================================
    p_dec_h = doc.add_paragraph()
    p_dec_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dec_h.paragraph_format.space_before = Pt(16)
    p_dec_h.paragraph_format.space_after = Pt(20)
    r = p_dec_h.add_run("CANDIDATE’S DECLARATION")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "I hereby declare that the work presented in the Minor Project report entitled "
        "“Mental Health Score Predictor” is submitted by Amajad Manihar (2023/14791) and Ajit Kumar (2023/16409) "
        "in partial fulfillment of the requirements for the award of Bachelor of Technology in Computer Science & Engineering "
        "from Poornima University, Jaipur during the academic year 2026-27. The work has been found satisfactory, authentic "
        "of my own work carried out during my degree and approved for submission."
    )

    p2 = doc.add_paragraph()
    p2.paragraph_format.line_spacing = 1.5
    p2.paragraph_format.space_before = Pt(8)
    p2.paragraph_format.space_after = Pt(40)
    p2.paragraph_format.first_line_indent = Cm(0)
    p2.add_run("The work reported in this has not been submitted by me for the award of any other degree or diploma.")

    # Signoff block
    dec_table = doc.add_table(rows=1, cols=2)
    dec_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = dec_table.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.2)

    p_d1 = c1.paragraphs[0]
    p_d1.add_run("Date: _____________\nPlace: Jaipur")
    p_d1.runs[0].font.size = Pt(12)

    p_d2 = c2.paragraphs[0]
    p_d2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_d2.add_run("Amajad Manihar (2023/14791)\nAjit Kumar (2023/16409)\nIV Year, B.Tech (CSE)")
    p_d2.runs[0].font.bold = True
    p_d2.runs[0].font.size = Pt(12)

    p_roman = doc.add_paragraph()
    p_roman.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_roman.paragraph_format.space_before = Pt(160)
    r = p_roman.add_run("(ii)")
    r.font.size = Pt(11)

    doc.add_page_break()

    # =========================================================================
    # 3. CERTIFICATE (Page iii)
    # =========================================================================
    p_cert_h = doc.add_paragraph()
    p_cert_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert_h.paragraph_format.space_before = Pt(16)
    p_cert_h.paragraph_format.space_after = Pt(20)
    r = p_cert_h.add_run("CERTIFICATE")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(36)
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Certified that the Minor Project work entitled “Mental Health Score Predictor” is a bonafide work carried out "
        "in the seventh semester by Amajad Manihar (2023/14791) and Ajit Kumar (2023/16409) in partial fulfillment "
        "for the award of Bachelor of Technology in Computer Science & Engineering with Specialization in Computer Engineering "
        "from Poornima University Jaipur, during the academic year 2026-2027."
    )

    # 4 Authority Signatories Table (2x2 Grid)
    cert_tbl = doc.add_table(rows=2, cols=2)
    cert_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_cell_margins(cert_tbl.rows[0].cells[0], top=120, bottom=160)
    set_cell_margins(cert_tbl.rows[0].cells[1], top=120, bottom=160)
    set_cell_margins(cert_tbl.rows[1].cells[0], top=120, bottom=160)
    set_cell_margins(cert_tbl.rows[1].cells[1], top=120, bottom=160)

    # Row 0: Guide & Dy. HoD
    p_g = cert_tbl.rows[0].cells[0].paragraphs[0]
    p_g.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p_g.add_run("_________________________\nDr. Vipin Khattri\nProject Guide\nFaculty of CSE\nPoornima University, Jaipur")
    r.font.size = Pt(11)

    p_dy = cert_tbl.rows[0].cells[1].paragraphs[0]
    p_dy.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p_dy.add_run("_________________________\nMohammed Firdos Sheikh\nDy. HoD, B.Tech\nFaculty of CSE\nPoornima University, Jaipur")
    r.font.size = Pt(11)

    # Row 1: HoD & Dean
    p_hod = cert_tbl.rows[1].cells[0].paragraphs[0]
    p_hod.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p_hod.add_run("\n\n_________________________\nDr. Tarun Mishra\nHead of Department\nDepartment of CSE\nPoornima University, Jaipur")
    r.font.size = Pt(11)

    p_dean = cert_tbl.rows[1].cells[1].paragraphs[0]
    p_dean.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p_dean.add_run("\n\n_________________________\nDr. Shikha Sharma\nDean\nFaculty of CSE\nPoornima University, Jaipur")
    r.font.size = Pt(11)

    p_roman = doc.add_paragraph()
    p_roman.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_roman.paragraph_format.space_before = Pt(80)
    r = p_roman.add_run("(iii)")
    r.font.size = Pt(11)

    doc.add_page_break()

    # =========================================================================
    # 4. ACKNOWLEDGEMENT (Page iv)
    # =========================================================================
    p_ack_h = doc.add_paragraph()
    p_ack_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ack_h.paragraph_format.space_before = Pt(16)
    p_ack_h.paragraph_format.space_after = Pt(20)
    r = p_ack_h.add_run("ACKNOWLEDGEMENT")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_ack1 = doc.add_paragraph()
    p_ack1.paragraph_format.line_spacing = 1.5
    p_ack1.paragraph_format.space_after = Pt(10)
    p_ack1.paragraph_format.first_line_indent = Cm(0)
    p_ack1.add_run(
        "Undertaking this Minor Project has been a meticulously planned and guided journey, turning into a profound lifetime "
        "learning experience for me. Such an achievement would not have been possible without the invaluable support, "
        "constructive feedback, and academic resources provided by Poornima University. I extend my heartfelt gratitude to "
        "Dr. Shikha Sharma, Dean of the Faculty of Computer Science & Engineering, for providing us with the platform, infrastructure, "
        "and constant encouragement to successfully develop and execute this research project."
    )

    p_ack2 = doc.add_paragraph()
    p_ack2.paragraph_format.line_spacing = 1.5
    p_ack2.paragraph_format.space_after = Pt(10)
    p_ack2.paragraph_format.first_line_indent = Cm(1.0)
    p_ack2.add_run(
        "I am deeply thankful to Dr. Tarun Mishra, Head of Department of Computer Science & Engineering, for her continuous "
        "support and guidance throughout this endeavor. Her academic mentorship and visionary direction have been pivotal "
        "in navigating research challenges, formulating methodological workflows, and completing this project successfully."
    )

    p_ack3 = doc.add_paragraph()
    p_ack3.paragraph_format.line_spacing = 1.5
    p_ack3.paragraph_format.space_after = Pt(10)
    p_ack3.paragraph_format.first_line_indent = Cm(1.0)
    p_ack3.add_run(
        "I would also like to express my sincere acknowledgement to Mohammed Firdos Sheikh, Deputy HoD of B.Tech, for his expertise "
        "and valuable guidance, which played a crucial role in the successful software architecture and lifecycle evaluation of our project. "
        "His insightful suggestions helped refine our full-stack engineering approach and machine learning pipeline design. Additionally, "
        "I extend my sincere appreciation to Dr. Manoj Gupta, Pro-President of FCE, for his visionary encouragement and high academic standards."
    )

    p_ack4 = doc.add_paragraph()
    p_ack4.paragraph_format.line_spacing = 1.5
    p_ack4.paragraph_format.space_after = Pt(10)
    p_ack4.paragraph_format.first_line_indent = Cm(1.0)
    p_ack4.add_run(
        "A special note of profound appreciation goes to our respected Project Guide, Dr. Vipin Khattri, Faculty of CSE, "
        "for constant motivation, technical insights, and rigorous reviews throughout the project journey. I am also thankful to the "
        "university librarian and staff for providing seamless access to digital research repositories and IEEE/ACM conference papers. "
        "Furthermore, I extend my gratitude to all faculty members of the Department of Computer Science & Engineering for their unwavering "
        "support, and to my fellow students and friends whose discussions, feedback, and encouragement greatly enriched this project."
    )

    # Signature
    p_ack_sig = doc.add_paragraph()
    p_ack_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_ack_sig.paragraph_format.space_before = Pt(28)
    r = p_ack_sig.add_run("Amajad Manihar (2023/14791)\nAjit Kumar (2023/16409)\nIV Year, B.Tech (CSE)")
    r.font.bold = True
    r.font.size = Pt(11)

    p_roman = doc.add_paragraph()
    p_roman.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_roman.paragraph_format.space_before = Pt(40)
    r = p_roman.add_run("(iv)")
    r.font.size = Pt(11)

    doc.add_page_break()

    # =========================================================================
    # 5. TABLE OF CONTENTS (Page v-vi)
    # =========================================================================
    p_toc_h = doc.add_paragraph()
    p_toc_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc_h.paragraph_format.space_before = Pt(16)
    p_toc_h.paragraph_format.space_after = Pt(18)
    r = p_toc_h.add_run("TABLE OF CONTENTS")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    toc_items = [
        ("Cover Page", "i", True),
        ("Candidate’s Declaration", "ii", True),
        ("Certificate", "iii", True),
        ("Acknowledgement", "iv", True),
        ("Table of Contents", "v", True),
        ("List of Tables", "vii", True),
        ("List of Figures", "viii", True),
        ("Abstract", "1", True),
        ("Chapter 1: Introduction", "2", True),
        ("    1.1 Background and Domain Context", "2", False),
        ("    1.2 Motivation", "3", False),
        ("    1.3 Problem Statement", "4", False),
        ("    1.4 Aims and Objectives", "5", False),
        ("    1.5 Key Features and Innovation", "6", False),
        ("Chapter 2: Literature Survey", "8", True),
        ("    2.1 Theoretical Framework of Behavioral Mental Wellness", "8", False),
        ("    2.2 Critical Review of Existing Literature", "9", False),
        ("    2.3 Comparative Literature Analysis Matrix", "11", False),
        ("    2.4 Identified Research Gaps & Proposed Contributions", "13", False),
        ("Chapter 3: Hardware and Software Requirements", "14", True),
        ("    3.1 Overview", "14", False),
        ("    3.2 System Architecture and End-to-End Workflow", "15", False),
        ("    3.3 Hardware Specifications", "17", False),
        ("    3.4 Platform and Execution Environments", "18", False),
        ("    3.5 Core Software Tools, Frameworks, and Libraries", "19", False),
        ("Chapter 4: Methodology and Implementation", "22", True),
        ("    4.1 Research Methodology and Data Ingestion", "22", False),
        ("    4.2 Synthetic Dataset Construction & Statistical Properties", "23", False),
        ("    4.3 Feature Engineering and Preprocessing Pipeline", "25", False),
        ("    4.4 Machine Learning Modeling & Hyperparameter Optimization", "28", False),
        ("    4.5 Backend API Architecture and Implementation", "31", False),
        ("    4.6 Frontend Engineering & Real-Time Visualization", "34", False),
        ("    4.7 Ethical Safeguards, Privacy Architecture & Crisis Intervention", "36", False),
        ("Chapter 5: Results and Discussion", "38", True),
        ("    5.1 Experimental Performance Evaluation", "38", False),
        ("    5.2 Analysis of Model Behaviors and Feature Dynamics", "40", False),
        ("    5.3 Latency, Scalability, and Operational Benchmarks", "42", False),
        ("    5.4 Functional Verification and Test Suite Coverage", "43", False),
        ("Chapter 6: Conclusion and Future Scope", "45", True),
        ("    6.1 Conclusion", "45", False),
        ("    6.2 Future Scope", "46", False),
        ("References", "48", True)
    ]

    toc_table = doc.add_table(rows=len(toc_items), cols=2)
    toc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(toc_table, color="FFFFFF", sz="0") # invisible border

    for i, (title, page, is_bold) in enumerate(toc_items):
        cell_t, cell_p = toc_table.rows[i].cells
        cell_t.width = Inches(5.6)
        cell_p.width = Inches(0.8)

        p_t = cell_t.paragraphs[0]
        p_t.paragraph_format.line_spacing = 1.15
        p_t.paragraph_format.space_before = Pt(1)
        p_t.paragraph_format.space_after = Pt(1)
        r = p_t.add_run(title)
        r.font.bold = is_bold
        r.font.size = Pt(11)
        if is_bold and "Chapter" in title:
            r.font.color.rgb = RGBColor(15, 42, 74)

        p_p = cell_p.paragraphs[0]
        p_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_p.paragraph_format.line_spacing = 1.15
        p_p.paragraph_format.space_before = Pt(1)
        p_p.paragraph_format.space_after = Pt(1)
        r = p_p.add_run(page)
        r.font.bold = is_bold
        r.font.size = Pt(11)

    p_roman = doc.add_paragraph()
    p_roman.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_roman.paragraph_format.space_before = Pt(20)
    r = p_roman.add_run("(v)")
    r.font.size = Pt(11)

    doc.add_page_break()

    # =========================================================================
    # 6. LIST OF TABLES & LIST OF FIGURES (Page vii - viii)
    # =========================================================================
    p_lot_h = doc.add_paragraph()
    p_lot_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lot_h.paragraph_format.space_before = Pt(16)
    p_lot_h.paragraph_format.space_after = Pt(18)
    r = p_lot_h.add_run("LIST OF TABLES")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    tables_list = [
        ("Table 2.1", "Comparative Analysis of Contemporary Student Mental Health Studies", "12"),
        ("Table 3.1", "Workstation & Production Deployment Hardware Specifications", "17"),
        ("Table 3.2", "Core Software Frameworks, Runtimes, and Engineering Libraries", "20"),
        ("Table 4.1", "Dataset Schema, Feature Types, and Preprocessing Transformations", "24"),
        ("Table 4.2", "Hyperparameter Search Space & Selected Random Forest Configuration", "30"),
        ("Table 4.3", "REST API Endpoint Specifications, HTTP Methods, and Schemas", "33"),
        ("Table 4.4", "Mental Wellness Score Categorization Bands, Thresholds, and Guidance", "35"),
        ("Table 5.1", "Model Evaluation Metrics Comparison (Linear Regression vs. Random Forest)", "39"),
        ("Table 5.2", "System Latency & Load Benchmark Metrics Across Operations", "42")
    ]

    lot_table = doc.add_table(rows=len(tables_list), cols=3)
    lot_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(lot_table, color="FFFFFF", sz="0")

    for i, (num, desc, page) in enumerate(tables_list):
        c1, c2, c3 = lot_table.rows[i].cells
        c1.width = Inches(1.2)
        c2.width = Inches(4.4)
        c3.width = Inches(0.8)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(2)
        r = p1.add_run(num)
        r.font.bold = True
        r.font.size = Pt(11)

        p2 = c2.paragraphs[0]
        p2.paragraph_format.space_after = Pt(2)
        r = p2.add_run(desc)
        r.font.size = Pt(11)

        p3 = c3.paragraphs[0]
        p3.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p3.paragraph_format.space_after = Pt(2)
        r = p3.add_run(page)
        r.font.bold = True
        r.font.size = Pt(11)

    p_lof_h = doc.add_paragraph()
    p_lof_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lof_h.paragraph_format.space_before = Pt(36)
    p_lof_h.paragraph_format.space_after = Pt(18)
    r = p_lof_h.add_run("LIST OF FIGURES")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    figures_list = [
        ("Figure 3.1", "Decoupled End-to-End System Architecture (Browser, FastAPI, Artifacts)", "16"),
        ("Figure 4.1", "Data Preprocessing, Outlier Removal, and Feature Engineering Workflow", "27"),
        ("Figure 4.2", "Mental Health Score Categorization Bands and Interventions", "36"),
        ("Figure 5.1", "Comparative Performance Metrics Bar Chart (R², MAE, RMSE)", "40")
    ]

    lof_table = doc.add_table(rows=len(figures_list), cols=3)
    lof_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(lof_table, color="FFFFFF", sz="0")

    for i, (num, desc, page) in enumerate(figures_list):
        c1, c2, c3 = lof_table.rows[i].cells
        c1.width = Inches(1.2)
        c2.width = Inches(4.4)
        c3.width = Inches(0.8)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(2)
        r = p1.add_run(num)
        r.font.bold = True
        r.font.size = Pt(11)

        p2 = c2.paragraphs[0]
        p2.paragraph_format.space_after = Pt(2)
        r = p2.add_run(desc)
        r.font.size = Pt(11)

        p3 = c3.paragraphs[0]
        p3.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p3.paragraph_format.space_after = Pt(2)
        r = p3.add_run(page)
        r.font.bold = True
        r.font.size = Pt(11)

    p_roman = doc.add_paragraph()
    p_roman.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_roman.paragraph_format.space_before = Pt(80)
    r = p_roman.add_run("(vii)")
    r.font.size = Pt(11)

    doc.add_page_break()

    # =========================================================================
    # 7. MAIN BODY SECTION: Starting with ABSTRACT (Page 1)
    # =========================================================================
    # Create Section 2 with Arabic page numbering & header/footer
    body_section = doc.add_section()
    body_section.page_width = Inches(8.27)
    body_section.page_height = Inches(11.69)
    body_section.top_margin = Inches(1.0)
    body_section.bottom_margin = Inches(1.15)
    body_section.left_margin = Inches(1.5)
    body_section.right_margin = Inches(0.6)

    # Configure Header & Footer for main body
    body_section.header.is_linked_to_previous = False
    body_header = body_section.header.paragraphs[0]
    body_header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = body_header.add_run("Mental Health Score Predictor")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.italic = True
    r.font.color.rgb = RGBColor(100, 116, 139)

    body_section.footer.is_linked_to_previous = False
    body_footer = body_section.footer.paragraphs[0]
    body_footer.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_l = body_footer.add_run("Minor Project Report — Poornima University\t")
    r_l.font.name = "Times New Roman"
    r_l.font.size = Pt(10)
    r_l.font.color.rgb = RGBColor(100, 116, 139)
    r_r = body_footer.add_run()
    r_r.font.name = "Times New Roman"
    r_r.font.size = Pt(10)
    r_r.font.bold = True
    add_page_number(r_r)

    # -------------------------------------------------------------
    # ABSTRACT
    # -------------------------------------------------------------
    p_abs_h = doc.add_paragraph()
    p_abs_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_abs_h.paragraph_format.space_before = Pt(16)
    p_abs_h.paragraph_format.space_after = Pt(24) # 2 blank lines (12 pt each)
    r = p_abs_h.add_run("ABSTRACT")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.line_spacing = 1.5
    p_abs.paragraph_format.space_after = Pt(12)
    p_abs.paragraph_format.first_line_indent = Cm(0)
    r_abs = p_abs.add_run(
        "Mental wellness has emerged as a paramount societal challenge in contemporary digital environments, "
        "particularly among university students grappling with acute academic deadlines, irregular sleep cycles, "
        "and prolonged screen time. Traditional clinical psychological screening mechanisms rely predominantly "
        "on reactive, resource-intensive, and stigmatized self-report questionnaires, creating severe barriers "
        "to timely self-awareness. This project presents the “Mental Health Score Predictor”, an end-to-end, decoupled "
        "machine learning web system that objectively estimates personal mental wellness on a continuous 0–100 scale "
        "using accessible daily lifestyle indicators including physical activity, sleep duration, screen exposure, "
        "perceived stress level, country, and social media platform. A robust scikit-learn pipeline performs Interquartile "
        "Range outlier mitigation, logarithmic variance stabilization, ordinal encoding, and one-hot encoding with "
        "out-of-vocabulary protection. A tuned Random Forest Regressor optimized via 5-fold RandomizedSearchCV achieves "
        "a superior coefficient of determination (R² = 0.8545, MAE = 4.86, RMSE = 6.34), outperforming baseline linear regression. "
        "The model is deployed via an asynchronous FastAPI REST microservice to a responsive, zero-build vanilla JavaScript "
        "interface featuring an animated SVG gauge meter and tiered wellness classification bands. Built strictly upon "
        "ephemeral evaluation principles, the platform guarantees zero persistent data storage while actively routing "
        "users with acute distress scores to national crisis intervention helplines including India’s Tele-MANAS (14416)."
    )
    r_abs.font.name = "Times New Roman"
    r_abs.font.size = Pt(12)
    r_abs.font.italic = True

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.space_before = Pt(16)
    p_kw.paragraph_format.first_line_indent = Cm(0)
    r = p_kw.add_run("Keywords: ")
    r.font.bold = True
    r.font.size = Pt(11)
    r_kw = p_kw.add_run("Mental Health Screening, Machine Learning, Random Forest Regressor, FastAPI REST Microservices, Outlier Mitigation, Decoupled Web Architecture, Tele-MANAS Crisis Intervention.")
    r_kw.font.italic = True
    r_kw.font.size = Pt(11)

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 1: INTRODUCTION
    # =========================================================================
    p_c1 = doc.add_paragraph()
    p_c1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c1.paragraph_format.space_before = Pt(12)
    p_c1.paragraph_format.space_after = Pt(2)
    r = p_c1.add_run("CHAPTER 1")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_c1_t = doc.add_paragraph()
    p_c1_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c1_t.paragraph_format.space_before = Pt(0)
    p_c1_t.paragraph_format.space_after = Pt(4)
    r = p_c1_t.add_run("INTRODUCTION")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    add_thick_line_after_chapter(doc)

    # 1.1 Background and Domain Context
    p_h1 = doc.add_paragraph()
    p_h1.paragraph_format.space_before = Pt(14)
    p_h1.paragraph_format.space_after = Pt(6)
    r = p_h1.add_run("1.1 Background and Domain Context")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0) # First para after heading: NO INDENT
    p.add_run(
        "Mental wellness has emerged as one of the most critical public health priorities of the twenty-first century. "
        "Rapid digital transformation, ubiquitous smartphone connectivity, intensive academic workloads, and modern sedentary "
        "lifestyles have fundamentally altered daily behavioral routines across global populations. Within higher education institutions "
        "and university campuses, undergraduate students navigate a uniquely stressful developmental phase characterized by rigorous "
        "examination schedules, competitive internship pursuits, sudden autonomy, social comparison mediated by algorithmic social media "
        "feeds, and severe chronic sleep deprivation."
    )

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.0) # Subsequent para: 1.0 cm indent
    p.add_run(
        "Epidemiological studies and psychiatric research have repeatedly demonstrated that subjective psychological distress is not "
        "an unpredictable biological anomaly; rather, it is intimately correlated with observable, measurable daily lifestyle patterns. "
        "Specifically, the triad of physical inactivity, fragmented or insufficient sleep duration, and excessive sedentary screen exposure "
        "constitutes a primary physiological catalyst for heightened perceived stress, anxiety, and depressive symptoms. When compounded "
        "by continuous digital notifications and hyper-curated online lifestyle content on platforms such as Instagram, TikTok, and YouTube, "
        "individuals frequently enter a negative feedback loop of neurochemical fatigue and psychological vulnerability."
    )

    # 1.2 Motivation
    p_h1 = doc.add_paragraph()
    p_h1.paragraph_format.space_before = Pt(14)
    p_h1.paragraph_format.space_after = Pt(6)
    r = p_h1.add_run("1.2 Motivation")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Despite increasing societal awareness surrounding mental health issues, a profound gap persists between the onset of lifestyle-induced "
        "psychological distress and actual clinical intervention. In developing nations such as India, the mental health treatment gap exceeds "
        "75% according to national health surveys. This discrepancy is driven by multifaceted systemic obstacles: deep-seated social stigma, "
        "prohibitive costs of private clinical therapy, severe geographical deficits in certified psychiatric practitioners, and an inherent "
        "reluctance among young adults to visit formal healthcare centers."
    )

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.0)
    p.add_run(
        "Consequently, there is an urgent technological imperative for non-invasive, objective, automated self-screening instruments that can "
        "empower individuals to evaluate their psychological equilibrium safely, anonymously, and frictionlessly. By translating daily behavioral "
        "metrics into an interpretable 0–100 wellness score, individuals receive instant self-awareness before acute psychiatric disorders develop. "
        "Moreover, coupling this algorithmic estimation with instantaneous crisis support triggers provides a vital safety net for individuals in "
        "acute psychological distress."
    )

    # 1.3 Problem Statement
    p_h1 = doc.add_paragraph()
    p_h1.paragraph_format.space_before = Pt(14)
    p_h1.paragraph_format.space_after = Pt(6)
    r = p_h1.add_run("1.3 Problem Statement")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Traditional psychometric screening instruments—such as the Patient Health Questionnaire-9 (PHQ-9), Beck Depression Inventory (BDI), "
        "and Generalized Anxiety Disorder-7 (GAD-7)—rely upon exhaustive, clinically phrased item batteries that require active cognitive introspection "
        "and clinical supervision. While clinically validated, these questionnaires suffer from distinct operational limitations in modern non-clinical settings:"
    )

    bullet_points = [
        ("Cognitive Friction & Survey Fatigue: ", "Young adults frequently abandon lengthy 20-to-40 item clinical questionnaires, resulting in incomplete evaluations and high attrition rates."),
        ("Subjective Reporting Bias & Social Desirability: ", "Respondents often under-report sensitive emotional vulnerability due to perceived social judgment or fear of diagnostic labels."),
        ("Absence of Behavioral Factor Integration: ", "Standard psychometric tools quantify symptoms post-facto rather than analyzing modifiable daily behavioral predictors such as sleep hygiene, physical exercise, and digital screen consumption."),
        ("Monolithic, Inaccessible Architectures: ", "Academic research implementations frequently terminate as static Python scripts or local Jupyter notebooks, lacking production-grade REST APIs, mobile responsiveness, and automated cloud deployment.")
    ]

    for title, desc in bullet_points:
        p_b = doc.add_paragraph()
        p_b.paragraph_format.first_line_indent = Cm(0.8)
        p_b.paragraph_format.space_before = Pt(2)
        p_b.paragraph_format.space_after = Pt(2)
        r_bt = p_b.add_run("•  " + title)
        r_bt.font.bold = True
        r_bt.font.color.rgb = RGBColor(15, 42, 74)
        p_b.add_run(desc)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.0)
    p.paragraph_format.space_before = Pt(6)
    p.add_run(
        "Therefore, the core engineering problem addressed by this project is the lack of a lightweight, privacy-preserving, decoupled "
        "machine learning web system capable of transforming multi-dimensional lifestyle indicators into a mathematically calibrated "
        "mental wellness score with proven statistical accuracy, sub-15ms inference latency, and integrated crisis response routing."
    )

    # 1.4 Aims and Objectives
    p_h1 = doc.add_paragraph()
    p_h1.paragraph_format.space_before = Pt(14)
    p_h1.paragraph_format.space_after = Pt(6)
    r = p_h1.add_run("1.4 Aims and Objectives")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The overarching aim of this project is to conceptualize, train, validate, and deploy a production-ready Mental Health Score Predictor. "
        "To achieve this overarching aim, the following specific, measurable engineering objectives were executed:"
    )

    objectives = [
        ("Objective 1 — Data Ingestion & Synthesis: ", "Synthesize and curate a balanced, representative dataset of 5,000 multi-variate records mapping physical activity hours, sleep duration, screen time, perceived stress ratings, geographic demographics, and social media platforms to a calibrated mental health score (0–100)."),
        ("Objective 2 — Robust Preprocessing Pipeline: ", "Design an automated scikit-learn preprocessing pipeline executing Interquartile Range (IQR) outlier filtering strictly on the training partition, logarithmic skewness correction on physical activity, ordinal mapping for stress hierarchies, and robust one-hot encoding with out-of-vocabulary fallback."),
        ("Objective 3 — Machine Learning Model Optimization: ", "Implement and contrast linear and ensemble regression algorithms, conducting rigorous 5-fold cross-validation and hyperparameter optimization via RandomizedSearchCV to identify an optimal regressor achieving R² > 0.85 and Root Mean Squared Error (RMSE) < 6.5."),
        ("Objective 4 — Production-Grade Asynchronous REST API: ", "Engineer a hardened FastAPI microservice supporting Pydantic v2 schema validation, CORS security, in-memory model serialization via Joblib, and health monitoring endpoints."),
        ("Objective 5 — Responsive Zero-Build Client Interface: ", "Construct an accessible, responsive web application utilizing vanilla HTML5, modern CSS3, and JavaScript featuring an animated SVG meter gauge, tiered wellness feedback, and zero external NPM dependencies."),
        ("Objective 6 — Privacy Safeguards & Crisis Protocol: ", "Implement an ethical AI framework ensuring zero persistent storage of user inputs and automated emergency helpline routing for critical score tiers.")
    ]

    for title, desc in objectives:
        p_o = doc.add_paragraph()
        p_o.paragraph_format.first_line_indent = Cm(0.8)
        p_o.paragraph_format.space_before = Pt(2)
        p_o.paragraph_format.space_after = Pt(2)
        r_ot = p_o.add_run("1.  " if "1" in title else "•  ")
        r_ot.text = title.split(" — ")[0] + ": "
        r_ot.font.bold = True
        r_ot.font.color.rgb = RGBColor(15, 42, 74)
        p_o.add_run(desc)

    # 1.5 Key Features and Innovation
    p_h1 = doc.add_paragraph()
    p_h1.paragraph_format.space_before = Pt(14)
    p_h1.paragraph_format.space_after = Pt(6)
    r = p_h1.add_run("1.5 Key Features and Innovation")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The developed system incorporates distinct technological features that differentiate it from conventional academic ML prototypes:"
    )

    features = [
        ("Multi-Dimensional Lifestyle Scoring: ", "Integrates physical, nocturnal, digital, and self-perceived stress markers to estimate holistic wellness on an intuitive 0–100 scale."),
        ("Decoupled Microservice Architecture: ", "Completely isolates ML inference from presentation rendering, allowing independent scaling and headless consumption by future mobile applications."),
        ("Robust Anomaly & Skew Resilience: ", "Handles extreme feature skewness via log1p transformation and safely rejects unseen categorical tokens without pipeline crashes."),
        ("Dynamic Real-Time UI Feedback: ", "Renders an animated SVG gauge meter accompanied by color-coded status badges across five wellness tiers (Thriving, Good, Moderate, Needs Attention, Seek Support)."),
        ("Embedded Crisis Interventions: ", "Automatically highlights verified toll-free helplines (India Tele-MANAS 14416 / 1800 891 4416; USA 988) whenever scores fall below the distress threshold (score < 20)."),
        ("Zero Data Retention Guarantee: ", "Operates with zero local or database persistence of user entries, guaranteeing complete privacy and compliance with international digital ethics standards.")
    ]

    for title, desc in features:
        p_f = doc.add_paragraph()
        p_f.paragraph_format.first_line_indent = Cm(0.8)
        p_f.paragraph_format.space_before = Pt(2)
        p_f.paragraph_format.space_after = Pt(2)
        r_ft = p_f.add_run("•  " + title)
        r_ft.font.bold = True
        r_ft.font.color.rgb = RGBColor(15, 42, 74)
        p_f.add_run(desc)

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 2: LITERATURE SURVEY
    # =========================================================================
    p_c2 = doc.add_paragraph()
    p_c2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c2.paragraph_format.space_before = Pt(12)
    p_c2.paragraph_format.space_after = Pt(2)
    r = p_c2.add_run("CHAPTER 2")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_c2_t = doc.add_paragraph()
    p_c2_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c2_t.paragraph_format.space_before = Pt(0)
    p_c2_t.paragraph_format.space_after = Pt(4)
    r = p_c2_t.add_run("LITERATURE SURVEY")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    add_thick_line_after_chapter(doc)

    # 2.1 Theoretical Framework
    p_h2 = doc.add_paragraph()
    p_h2.paragraph_format.space_before = Pt(14)
    p_h2.paragraph_format.space_after = Pt(6)
    r = p_h2.add_run("2.1 Theoretical Framework of Behavioral Mental Wellness")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The conceptual basis of computational mental health modeling rests upon bi-directional neuro-behavioral feedback loops. "
        "Extensive psychiatric research confirms that daily lifestyle behaviors—specifically aerobic physical activity, restorative slow-wave "
        "sleep, and cognitive visual stimulation—directly modulate systemic cortisol production, dopamine receptor sensitivity, and autonomic "
        "nervous system balance. Consequently, modeling mental wellness as a continuous mathematical response variable conditioned on behavioral "
        "inputs is grounded in robust clinical physiology."
    )

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.0)
    p.add_run(
        "Over the past decade, computer science researchers have increasingly applied statistical learning algorithms to quantify psychological "
        "phenomena. Early studies relied on linear regression and logistic classification, treating human emotional states as deterministic, "
        "additive outcomes. However, recent empirical work has highlighted that behavioral parameters exhibit profound non-linear interactions. "
        "For example, high digital screen time combined with severe sleep deprivation produces an exponential, rather than linear, deterioration "
        "in mood regulation. Machine learning models capable of recursive feature partitioning, such as decision trees and random forests, are "
        "therefore theoretically superior for this predictive task."
    )

    # 2.2 Critical Review of Existing Literature
    p_h2 = doc.add_paragraph()
    p_h2.paragraph_format.space_before = Pt(14)
    p_h2.paragraph_format.space_after = Pt(6)
    r = p_h2.add_run("2.2 Critical Review of Existing Literature")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "A systematic survey of international peer-reviewed literature reveals several seminal investigations that inform our methodology:"
    )

    papers = [
        ("Bisht et al. (2022) [ICIEM]: ",
         "Investigated student stress prediction across Indian academic institutions using Decision Trees and Support Vector Machines. "
         "Their findings demonstrated that academic workload, sleep duration, and physical exercise were the three highest-weighted features "
         "influencing student stress levels. However, their experimental setup was restricted to offline analysis of static survey records, "
         "lacking continuous multi-point lifestyle scoring, an automated data cleaning pipeline, or an interactive web deployment."),

        ("Shahapur et al. (2024) [IJST]: ",
         "Conducted a comprehensive comparative study titled 'Decoding minds: Estimation of stress level in students using Machine Learning'. "
         "The authors evaluated multiple classification algorithms, demonstrating that ensemble bagging and boosting techniques significantly "
         "outperformed single linear models in capturing behavioral variance. Nonetheless, their framework mandated extensive clinical questionnaires "
         "and lacked automated API endpoints, rendering it impractical for everyday consumer self-screening."),

        ("Prasad (2024) [IJFANS]: ",
         "Conducted an empirical study on competitive examination anxiety and student psychological approaches in India. The study emphasized "
         "the acute necessity for early, confidential self-assessment mechanisms to prevent academic burnout and depression. The author identified "
         "stigma and fear of academic consequence as primary barriers preventing students from seeking institutional counseling."),

        ("Abbas, Seol, Abbas, & Lee (2025) [Healthcare]: ",
         "Explored the role of artificial intelligence in smart healthcare, providing a capability- and function-oriented systematic review. "
         "The authors underscored that predictive healthcare AI systems must prioritize transparent preprocessing, verifiable calibration, "
         "and strict data privacy safeguards to achieve clinical credibility and end-user trust."),

        ("Younis et al. (2024) [Diagnostics]: ",
         "Carried out an extensive systematic review and meta-analysis of AI tools in medicine and healthcare. The authors reported that "
         "over 80% of published medical ML prototypes fail to translate into operational production systems due to rigid coupling, missing REST "
         "interfaces, and inadequate out-of-vocabulary handling in runtime data pipelines.")
    ]

    for title, desc in papers:
        p_pp = doc.add_paragraph()
        p_pp.paragraph_format.first_line_indent = Cm(0.8)
        p_pp.paragraph_format.space_before = Pt(4)
        p_pp.paragraph_format.space_after = Pt(4)
        r_pt = p_pp.add_run(title)
        r_pt.font.bold = True
        r_pt.font.color.rgb = RGBColor(15, 42, 74)
        p_pp.add_run(desc)

    # 2.3 Comparative Literature Analysis Matrix
    p_h2 = doc.add_paragraph()
    p_h2.paragraph_format.space_before = Pt(14)
    p_h2.paragraph_format.space_after = Pt(6)
    r = p_h2.add_run("2.3 Comparative Literature Analysis Matrix")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 2.1: Comparative Analysis of Contemporary Student Mental Health Studies")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    comp_table = doc.add_table(rows=5, cols=5)
    comp_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(comp_table, color="B0BEC5", sz="4")

    headers = ["Study / Reference", "Target Domain", "Core Model Used", "Key Limitations", "Proposed Improvement"]
    col_widths = [Inches(1.2), Inches(1.1), Inches(1.2), Inches(1.4), Inches(1.5)]

    for c_idx, h_text in enumerate(headers):
        cell = comp_table.rows[0].cells[c_idx]
        cell.width = col_widths[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.name = "Times New Roman"
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    data_rows = [
        ("Bisht et al. (2022)", "Indian Student Stress", "Decision Trees & SVM", "Offline survey; static labels; no live web API.", "Continuous 0-100 score; hardened FastAPI REST service."),
        ("Shahapur et al. (2024)", "Student Stress Levels", "Ensemble Bagging / Boosting", "Heavy psychometric inputs; no outlier pipeline.", "Lightweight lifestyle metrics; IQR outlier clipping."),
        ("Prasad (2024)", "Exam Anxiety & Burnout", "Empirical Statistical Survey", "Purely qualitative; no predictive capability.", "Machine learning regression with validated R² = 0.8545."),
        ("Proposed System (2026)", "Holistic Student Wellness", "Tuned Random Forest Regressor", "Requires active user input self-reporting.", "Decoupled architecture, sub-15ms latency, Tele-MANAS crisis routing.")
    ]

    for r_idx, row_data in enumerate(data_rows, start=1):
        for c_idx, val in enumerate(row_data):
            cell = comp_table.rows[r_idx].cells[c_idx]
            cell.width = col_widths[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "F8F9FA")
            else:
                set_cell_background(cell, "FFFFFF")
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(8.5)
            if r_idx == 4:
                r.font.bold = True
                if c_idx == 0:
                    r.font.color.rgb = RGBColor(192, 57, 43)

    # 2.4 Research Gaps & Proposed Contributions
    p_h2 = doc.add_paragraph()
    p_h2.paragraph_format.space_before = Pt(14)
    p_h2.paragraph_format.space_after = Pt(6)
    r = p_h2.add_run("2.4 Identified Research Gaps & Proposed Contributions")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Based upon the literature synthesis, three critical research gaps were identified and directly resolved in this project:"
    )

    gaps = [
        ("Gap 1 — Disconnect Between ML Models and Software Delivery: ",
         "Most published works terminate within experimental Jupyter notebooks, never reaching end-users. We bridge this gap by engineering a decoupled, cloud-deployable full-stack application with production CI/CD pipelines."),
        ("Gap 2 — Data Leakage & Vulnerable Preprocessing: ",
         "Prior works routinely fit scalers and encoders on entire datasets before splitting, causing severe data leakage. Our architecture encapsulates preprocessing strictly inside an immutable scikit-learn Pipeline where IQR filtering and transformations are learned exclusively from the training split."),
        ("Gap 3 — Neglect of Ethical Emergency Protocols: ",
         "Existing academic predictive tools provide scores in isolation without safety mechanisms. Our platform incorporates active crisis intervention, directly presenting verified national crisis helplines when high-risk distress is predicted.")
    ]

    for title, desc in gaps:
        p_g = doc.add_paragraph()
        p_g.paragraph_format.first_line_indent = Cm(0.8)
        p_g.paragraph_format.space_before = Pt(3)
        p_g.paragraph_format.space_after = Pt(3)
        r_gt = p_g.add_run("•  " + title)
        r_gt.font.bold = True
        r_gt.font.color.rgb = RGBColor(15, 42, 74)
        p_g.add_run(desc)

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 3: HARDWARE AND SOFTWARE REQUIREMENTS
    # =========================================================================
    p_c3 = doc.add_paragraph()
    p_c3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c3.paragraph_format.space_before = Pt(12)
    p_c3.paragraph_format.space_after = Pt(2)
    r = p_c3.add_run("CHAPTER 3")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_c3_t = doc.add_paragraph()
    p_c3_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c3_t.paragraph_format.space_before = Pt(0)
    p_c3_t.paragraph_format.space_after = Pt(4)
    r = p_c3_t.add_run("HARDWARE AND SOFTWARE REQUIREMENTS")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    add_thick_line_after_chapter(doc)

    # 3.1 Overview
    p_h3 = doc.add_paragraph()
    p_h3.paragraph_format.space_before = Pt(14)
    p_h3.paragraph_format.space_after = Pt(6)
    r = p_h3.add_run("3.1 Overview")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "A rigorous, highly responsive machine learning application necessitates a robust technological foundation. "
        "The requirements for the Mental Health Score Predictor encompass development workstation specifications, cloud container runtime "
        "environments, machine learning libraries, asynchronous backend frameworks, and modern client browser technologies. "
        "The design prioritizes platform independence, containerization, minimal dependencies, and high execution efficiency."
    )

    # 3.2 System Architecture and End-to-End Workflow
    p_h3 = doc.add_paragraph()
    p_h3.paragraph_format.space_before = Pt(14)
    p_h3.paragraph_format.space_after = Pt(6)
    r = p_h3.add_run("3.2 System Architecture and End-to-End Workflow")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The application is engineered as a decoupled, multi-tier system composed of three primary layers: the Client Presentation Layer, "
        "the FastAPI Asynchronous REST Application Server, and the Serialized Machine Learning Inference Engine. Figure 3.1 illustrates the "
        "complete topological interaction between client browser agents, network communication channels, backend validation routines, "
        "in-memory model execution, and ethical intervention safeguards."
    )

    # Insert Figure 3.1
    fig1_path = "presentation_assets/figures/fig1_system_workflow.png"
    if os.path.exists(fig1_path):
        p_fig = doc.add_paragraph()
        p_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_fig.paragraph_format.space_before = Pt(8)
        p_fig.paragraph_format.space_after = Pt(4)
        p_fig.add_run().add_picture(fig1_path, width=Inches(5.8))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(12)
        r = p_cap.add_run("Figure 3.1: Decoupled End-to-End System Architecture (Browser, FastAPI, Artifacts)")
        r.font.name = "Garamond"
        r.font.size = Pt(10)
        r.font.bold = True

    # 3.3 Hardware Specifications
    p_h3 = doc.add_paragraph()
    p_h3.paragraph_format.space_before = Pt(14)
    p_h3.paragraph_format.space_after = Pt(6)
    r = p_h3.add_run("3.3 Hardware Specifications")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The computational workload of the project bifurcates into model training (hyperparameter grid sampling, 5-fold cross-validation) "
        "and production inference (sub-15 millisecond single-record scoring). Table 3.1 details the specific hardware parameters utilized."
    )

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 3.1: Workstation & Production Deployment Hardware Specifications")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    hw_table = doc.add_table(rows=5, cols=3)
    hw_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(hw_table, color="B0BEC5", sz="4")

    headers = ["Hardware Component", "Development & Training Environment", "Production Cloud Deployment (Render PaaS)"]
    for c_idx, h_text in enumerate(headers):
        cell = hw_table.rows[0].cells[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    hw_data = [
        ("Processor / CPU", "Intel Core i7-12700H (14 Cores, 20 Threads, up to 4.7 GHz)", "0.5 vCPU Containerized Compute (Shared Host Core)"),
        ("System Memory (RAM)", "16 GB DDR5 4800 MHz Dual-Channel", "512 MB High-Efficiency Containerized RAM"),
        ("Storage Subsystem", "512 GB PCIe 4.0 NVMe Solid State Drive", "Ephemeral Cloud SSD Container Storage"),
        ("Network Interface", "Gigabit Ethernet & Intel Wi-Fi 6 AX201 (802.11ax)", "Render Global Anycast CDN with TLS 1.3 Termination")
    ]

    for r_idx, row_data in enumerate(hw_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = hw_table.rows[r_idx].cells[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "F8F9FA")
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(9)
            if c_idx == 0:
                r.font.bold = True

    # 3.4 Platform and Execution Environments
    p_h3 = doc.add_paragraph()
    p_h3.paragraph_format.space_before = Pt(14)
    p_h3.paragraph_format.space_after = Pt(6)
    r = p_h3.add_run("3.4 Platform and Execution Environments")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The software architecture operates seamlessly across Linux and Windows operating systems through containerized abstraction:"
    )

    platforms = [
        ("Operating Systems: ", "Primary development executed on Microsoft Windows 11 Enterprise (64-bit), with automated deployment targeting standard Debian-based Linux containers (Python 3.11-slim) on Render.com."),
        ("ASGI Web Server Runtime: ", "Uvicorn asynchronous server implementation compliant with PEP 3156 and ASGI 3.0 specification, enabling ultra-fast event-driven network I/O."),
        ("Client Browser Environment: ", "Standards-compliant modern web browsers supporting ECMAScript 2022, HTML5 DOM Level 3, and CSS Grid/Flexbox layouts (Google Chrome, Mozilla Firefox, Microsoft Edge, Apple Safari).")
    ]

    for title, desc in platforms:
        p_pl = doc.add_paragraph()
        p_pl.paragraph_format.first_line_indent = Cm(0.8)
        p_pl.paragraph_format.space_before = Pt(2)
        p_pl.paragraph_format.space_after = Pt(2)
        r_plt = p_pl.add_run("•  " + title)
        r_plt.font.bold = True
        r_plt.font.color.rgb = RGBColor(15, 42, 74)
        p_pl.add_run(desc)

    # 3.5 Core Software Tools, Frameworks, and Libraries
    p_h3 = doc.add_paragraph()
    p_h3.paragraph_format.space_before = Pt(14)
    p_h3.paragraph_format.space_after = Pt(6)
    r = p_h3.add_run("3.5 Core Software Tools, Frameworks, and Libraries")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 3.2: Core Software Frameworks, Runtimes, and Engineering Libraries")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    sw_table = doc.add_table(rows=8, cols=4)
    sw_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(sw_table, color="B0BEC5", sz="4")

    headers = ["Library / Framework", "Version", "Ecosystem Role", "Key Architectural Purpose"]
    for c_idx, h_text in enumerate(headers):
        cell = sw_table.rows[0].cells[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    sw_data = [
        ("Python", "3.11 / 3.12", "Core Runtime", "Primary language for data modeling, pipeline design, and backend logic."),
        ("FastAPI", "0.111.0+", "Asynchronous REST Framework", "Provides high-throughput async endpoints, auto Swagger UI, and CORS middleware."),
        ("scikit-learn", "1.4.2+", "Machine Learning Toolkit", "Supplies Pipeline, ColumnTransformer, RandomForestRegressor, and RandomizedSearchCV."),
        ("Pydantic", "2.7.0+", "Data Validation & Settings", "Enforces strict input validation, type coercion, and JSON schema serialization."),
        ("Joblib", "1.4.2+", "Pipeline Serialization", "Provides zero-overhead binary persistence of trained models and preprocessing state."),
        ("NumPy & Pandas", "1.26+ / 2.2+", "Mathematical & Tabular Engine", "Enables vectorized numerical computations, IQR calculations, and DataFrame slicing."),
        ("Vanilla JavaScript", "ES6+", "Client Application Engine", "Powers dynamic DOM manipulation, fetch REST calls, and animated SVG gauge rendering.")
    ]

    for r_idx, row_data in enumerate(sw_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = sw_table.rows[r_idx].cells[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "F8F9FA")
            set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 4: METHODOLOGY AND IMPLEMENTATION
    # =========================================================================
    p_c4 = doc.add_paragraph()
    p_c4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c4.paragraph_format.space_before = Pt(12)
    p_c4.paragraph_format.space_after = Pt(2)
    r = p_c4.add_run("CHAPTER 4")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_c4_t = doc.add_paragraph()
    p_c4_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c4_t.paragraph_format.space_before = Pt(0)
    p_c4_t.paragraph_format.space_after = Pt(4)
    r = p_c4_t.add_run("METHODOLOGY AND IMPLEMENTATION")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    add_thick_line_after_chapter(doc)

    # 4.1 Research Methodology and Data Ingestion
    p_h4 = doc.add_paragraph()
    p_h4.paragraph_format.space_before = Pt(14)
    p_h4.paragraph_format.space_after = Pt(6)
    r = p_h4.add_run("4.1 Research Methodology and Data Ingestion")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The project methodology adheres to the CRISP-DM (Cross-Industry Standard Process for Data Mining) iterative framework, "
        "encompassing Business/Domain Understanding, Data Ingestion, Data Preprocessing, Feature Engineering, Model Training, "
        "Hyperparameter Optimization, REST API Deployment, and Client Interface Integration. To ensure maximum real-world reliability, "
        "every algorithmic transformation is encapsulated inside reproducible Python modules subject to automated unit test coverage."
    )

    # 4.2 Synthetic Dataset Construction
    p_h4 = doc.add_paragraph()
    p_h4.paragraph_format.space_before = Pt(14)
    p_h4.paragraph_format.space_after = Pt(6)
    r = p_h4.add_run("4.2 Synthetic Dataset Construction & Statistical Properties")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Because authentic student psychiatric clinical records are rightfully protected by strict medical confidentiality regulations "
        "(HIPAA, GDPR) and cannot be ethically distributed in public repositories, a mathematically sound synthetic dataset of 5,000 "
        "records was generated via `scripts/generate_synthetic_data.py`. The generation algorithm samples from empirical behavioral "
        "distributions documented in student health literature, incorporating realistic non-linear coupling, feature covariance, and Gaussian noise."
    )

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 4.1: Dataset Schema, Feature Types, and Preprocessing Transformations")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    ds_table = doc.add_table(rows=8, cols=5)
    ds_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(ds_table, color="B0BEC5", sz="4")

    headers = ["Feature Name", "Data Type", "Valid Domain / Values", "Statistical Role", "Transformation Applied"]
    for c_idx, h_text in enumerate(headers):
        cell = ds_table.rows[0].cells[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    ds_data = [
        ("Physical_Activity_Hours", "Float", "[0.0, 10.0] hrs/day", "Predictor (Right-skewed)", "Domain clipping [0, 10] + log1p(x) transformation"),
        ("Sleep_Hours", "Float", "[0.0, 12.0] hrs/day", "Predictor (Restorative)", "Domain clipping [0, 12] + StandardScaler"),
        ("Screen_Time_Hours", "Float", "[0.0, 16.0] hrs/day", "Predictor (Sedentary strain)", "Domain clipping [0, 16] + StandardScaler"),
        ("Stress_Level", "Categorical", "['Low', 'Medium', 'High']", "Predictor (Ordinal hierarchy)", "OrdinalEncoder (Low=0, Medium=1, High=2)"),
        ("Country", "Categorical", "10 Nations + 'Other'", "Demographic Context", "OneHotEncoder(handle_unknown='ignore')"),
        ("Platform", "Categorical", "8 Platforms + 'None'", "Digital Exposure Context", "OneHotEncoder(handle_unknown='ignore')"),
        ("Mental_Health_Score", "Float", "[0.0, 100.0]", "Continuous Target Variable", "Calibrated wellness score target")
    ]

    for r_idx, row_data in enumerate(ds_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = ds_table.rows[r_idx].cells[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "F8F9FA")
            set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True

    # 4.3 Feature Engineering and Preprocessing Pipeline
    p_h4 = doc.add_paragraph()
    p_h4.paragraph_format.space_before = Pt(14)
    p_h4.paragraph_format.space_after = Pt(6)
    r = p_h4.add_run("4.3 Feature Engineering and Preprocessing Pipeline")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Feature engineering represents a pivotal stage in ensuring model generalizability and eliminating data contamination. "
        "The pipeline (`ml/features.py`) executes four mathematically grounded transformations as depicted in Figure 4.1:"
    )

    fe_steps = [
        ("1. IQR Outlier Removal Strictly on Training Partition: ",
         "The Interquartile Range method computes IQR = Q3 - Q1 and filters records outside [Q1 - 1.5*IQR, Q3 + 1.5*IQR]. Crucially, "
         "this is applied exclusively to the training split, never to the held-out test split or runtime inference payloads, preventing "
         "data leakage and false optimistic evaluation bias."),
        ("2. Logarithmic Transformation of Physical Activity: ",
         "Physical_Activity_Hours exhibits strong positive right-skewness because most individuals report low-to-moderate values (0.5–2 hours) "
         "while a smaller subset logs intense athletic sessions (4–8 hours). Applying f(x) = ln(1 + x) selectively to Physical_Activity_Hours "
         "compresses the long right tail and stabilizes variance without distorting normally distributed Sleep_Hours."),
        ("3. Ordinal Encoding for Stress Levels: ",
         "Stress_Level possesses an intrinsic, monotonic mathematical hierarchy ('Low' < 'Medium' < 'High'). Imposing ordinal ranks (0, 1, 2) "
         "preserves this natural distance information without expanding feature dimensionality."),
        ("4. One-Hot Encoding with Out-Of-Vocabulary Protection: ",
         "Nominal features (Country, Platform) possess no natural ranking. One-hot encoding creates orthogonal binary indicator dimensions. "
         "By configuring handle_unknown='ignore', any unseen categorical strings supplied during production runtime gracefully default to "
         "all-zero vectors rather than triggering catastrophic runtime exceptions.")
    ]

    for title, desc in fe_steps:
        p_s = doc.add_paragraph()
        p_s.paragraph_format.first_line_indent = Cm(0.8)
        p_s.paragraph_format.space_before = Pt(3)
        p_s.paragraph_format.space_after = Pt(3)
        r_st = p_s.add_run(title)
        r_st.font.bold = True
        r_st.font.color.rgb = RGBColor(15, 42, 74)
        p_s.add_run(desc)

    # Insert Figure 4.1
    fig2_path = "presentation_assets/figures/fig2_ml_pipeline.png"
    if os.path.exists(fig2_path):
        p_fig = doc.add_paragraph()
        p_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_fig.paragraph_format.space_before = Pt(8)
        p_fig.paragraph_format.space_after = Pt(4)
        p_fig.add_run().add_picture(fig2_path, width=Inches(5.8))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(12)
        r = p_cap.add_run("Figure 4.1: Data Preprocessing, Outlier Removal, and Feature Engineering Workflow")
        r.font.name = "Garamond"
        r.font.size = Pt(10)
        r.font.bold = True

    # 4.4 Machine Learning Modeling & Hyperparameter Optimization
    p_h4 = doc.add_paragraph()
    p_h4.paragraph_format.space_before = Pt(14)
    p_h4.paragraph_format.space_after = Pt(6)
    r = p_h4.add_run("4.4 Machine Learning Modeling & Hyperparameter Optimization")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "To rigorously quantify predictive accuracy, two contrasting algorithms were implemented and trained (`ml/train.py`): "
        "an Ordinary Least Squares Linear Regression baseline and an ensemble Random Forest Regressor. The dataset was split into 70% "
        "training (N=3,500) and 30% held-out testing (N=1,500) sets using a seeded pseudo-random state (`random_state=42`) for reproducibility."
    )

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.0)
    p.add_run(
        "While Linear Regression evaluates purely additive coefficients, Random Forest constructs a forest of decorrelated decision trees, "
        "each trained on bootstrap samples and considering random feature subsets at each split. This bagging mechanism substantially reduces "
        "variance without increasing bias, making it resilient to complex non-linear interactions inherent in human behavioral health. "
        "Hyperparameters were optimized using RandomizedSearchCV across 30 iterations with 5-fold cross-validation (150 total fits)."
    )

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 4.2: Hyperparameter Search Space & Selected Random Forest Configuration")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    hp_table = doc.add_table(rows=6, cols=3)
    hp_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(hp_table, color="B0BEC5", sz="4")

    headers = ["Hyperparameter Name", "Evaluated Search Space Range", "Optimal Selected Value"]
    for c_idx, h_text in enumerate(headers):
        cell = hp_table.rows[0].cells[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    hp_data = [
        ("n_estimators", "[100, 200, 300, 500]", "200 Decision Trees"),
        ("max_depth", "[None, 5, 10, 15, 20]", "None (Full depth)"),
        ("min_samples_split", "[2, 5, 10]", "5 Samples"),
        ("min_samples_leaf", "[1, 2, 4]", "4 Samples"),
        ("max_features", "['sqrt', 'log2', None]", "None (All features)")
    ]

    for r_idx, row_data in enumerate(hp_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = hp_table.rows[r_idx].cells[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "F8F9FA")
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(9)
            if c_idx == 0:
                r.font.bold = True

    # 4.5 Backend API Architecture and Implementation
    p_h4 = doc.add_paragraph()
    p_h4.paragraph_format.space_before = Pt(14)
    p_h4.paragraph_format.space_after = Pt(6)
    r = p_h4.add_run("4.5 Backend API Architecture and Implementation")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The backend service (`backend/app.py`) is engineered with FastAPI, an asynchronous ASGI web framework. The trained pipeline "
        "and metadata artifacts are loaded into memory once during process startup via ASGI lifespan context handlers, avoiding disk "
        "read latency during inference requests. Pydantic v2 schemas strictly validate incoming JSON payloads, enforcing numeric domain bounds "
        "and type safety before passing records to the scikit-learn pipeline."
    )

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 4.3: REST API Endpoint Specifications, HTTP Methods, and Schemas")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    api_table = doc.add_table(rows=4, cols=4)
    api_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(api_table, color="B0BEC5", sz="4")

    headers = ["Endpoint Path", "HTTP Method", "Request Schema", "Response Schema & Function"]
    for c_idx, h_text in enumerate(headers):
        cell = api_table.rows[0].cells[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    api_data = [
        ("/health", "GET", "None (Empty URL probe)", "JSON: {'status': 'ok'} (Used for uptime monitoring & Render cold-start checks)"),
        ("/metadata", "GET", "None (Empty URL probe)", "JSON: Permitted feature ranges, country/platform choices, and score band boundaries"),
        ("/predict", "POST", "PredictionRequest (JSON lifestyle parameters)", "PredictionResponse: {'score': float, 'band': str, 'color': str, 'message': str}")
    ]

    for r_idx, row_data in enumerate(api_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = api_table.rows[r_idx].cells[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "F8F9FA")
            set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True

    # 4.6 Frontend Engineering & Real-Time Visualization
    p_h4 = doc.add_paragraph()
    p_h4.paragraph_format.space_before = Pt(14)
    p_h4.paragraph_format.space_after = Pt(6)
    r = p_h4.add_run("4.6 Frontend Engineering & Real-Time Visualization")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The client application (`frontend/`) adopts a zero-build static architecture utilizing semantic HTML5, responsive CSS3 Grid/Flexbox, "
        "and modular vanilla JavaScript (`script.js`, configured via `config.js`). Eliminating complex client bundling tools (Webpack, Vite) guarantees instant load times, "
        "zero package vulnerabilities, and effortless static hosting on Render or GitHub Pages."
    )

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 4.4: Mental Wellness Score Categorization Bands, Thresholds, and Guidance")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    band_table = doc.add_table(rows=6, cols=4)
    band_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(band_table, color="B0BEC5", sz="4")

    headers = ["Score Band", "Score Range", "Visual Hex Color", "Supportive Guidance / Recommended Action"]
    for c_idx, h_text in enumerate(headers):
        cell = band_table.rows[0].cells[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    band_data = [
        ("Thriving", "80 – 100", "#2ECC71 (Emerald Green)", "Excellent psychological balance. Maintain regular exercise and restful sleep habits."),
        ("Good", "60 – 79", "#27AE60 (Dark Green)", "Solid functional wellness. Minor daily adjustments can further stabilize energy and mood."),
        ("Moderate", "40 – 59", "#F39C12 (Amber Orange)", "Emerging behavioral strain. Prioritize screen time curfews and consistent nocturnal rest."),
        ("Needs Attention", "20 – 39", "#E67E22 (Burnt Orange)", "Substantial psychological distress. Rebalance daily workload; consult academic mentor."),
        ("Seek Support", "0 – 19", "#C0392B (Ruby Red)", "Severe acute distress indicators. Immediate access to crisis helplines (Tele-MANAS 14416) displayed.")
    ]

    for r_idx, row_data in enumerate(band_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = band_table.rows[r_idx].cells[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "F8F9FA")
            set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True

    # Insert Figure 4.2
    fig4_path = "presentation_assets/figures/fig4_score_bands.png"
    if os.path.exists(fig4_path):
        p_fig = doc.add_paragraph()
        p_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_fig.paragraph_format.space_before = Pt(8)
        p_fig.paragraph_format.space_after = Pt(4)
        p_fig.add_run().add_picture(fig4_path, width=Inches(5.6))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(12)
        r = p_cap.add_run("Figure 4.2: Mental Health Score Categorization Bands and Interventions")
        r.font.name = "Garamond"
        r.font.size = Pt(10)
        r.font.bold = True

    # 4.7 Ethical Safeguards, Privacy Architecture & Crisis Intervention
    p_h4 = doc.add_paragraph()
    p_h4.paragraph_format.space_before = Pt(14)
    p_h4.paragraph_format.space_after = Pt(6)
    r = p_h4.add_run("4.7 Ethical Safeguards, Privacy Architecture & Crisis Intervention")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Given the acute sensitivity of mental health estimation, the system implements stringent ethical safeguards:"
    )

    safeguards = [
        ("Zero Data Retention Policy: ", "The backend server operates completely ephemerally. User lifestyle inputs are evaluated strictly in volatile RAM and immediately discarded. No database, session cookies, or tracking pixels record user demographics."),
        ("Sanitized Logging: ", "Application logging formats explicitly sanitize request bodies to ensure IP addresses, lifestyle metrics, and prediction scores are never committed to permanent server logs."),
        ("Crisis Protocol Activation: ", "When a predicted score falls within the critical 'Seek Support' band (score < 20), the client dynamically expands an emergency resource panel displaying official national support contacts: India Tele-MANAS (14416 / 1800 891 4416), Vandrevala Foundation (+91 9999 666 555), and USA 988 Lifeline."),
        ("Prominent Non-Diagnostic Framing: ", "A persistent, legally binding disclaimer is displayed across the interface clarifying that the tool provides educational self-screening and does not replace qualified psychiatric evaluation.")
    ]

    for title, desc in safeguards:
        p_sg = doc.add_paragraph()
        p_sg.paragraph_format.first_line_indent = Cm(0.8)
        p_sg.paragraph_format.space_before = Pt(3)
        p_sg.paragraph_format.space_after = Pt(3)
        r_st = p_sg.add_run("•  " + title)
        r_st.font.bold = True
        r_st.font.color.rgb = RGBColor(15, 42, 74)
        p_sg.add_run(desc)

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 5: RESULTS AND DISCUSSION
    # =========================================================================
    p_c5 = doc.add_paragraph()
    p_c5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c5.paragraph_format.space_before = Pt(12)
    p_c5.paragraph_format.space_after = Pt(2)
    r = p_c5.add_run("CHAPTER 5")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_c5_t = doc.add_paragraph()
    p_c5_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c5_t.paragraph_format.space_before = Pt(0)
    p_c5_t.paragraph_format.space_after = Pt(4)
    r = p_c5_t.add_run("RESULTS AND DISCUSSION")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    add_thick_line_after_chapter(doc)

    # 5.1 Experimental Performance Evaluation
    p_h5 = doc.add_paragraph()
    p_h5.paragraph_format.space_before = Pt(14)
    p_h5.paragraph_format.space_after = Pt(6)
    r = p_h5.add_run("5.1 Experimental Performance Evaluation")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Model evaluation was conducted on the held-out test split (N=1,500) following 5-fold cross-validation. Three standard regression "
        "performance metrics were computed: the Coefficient of Determination (R² Score), Mean Absolute Error (MAE), and Root Mean Squared Error (RMSE). "
        "Table 5.1 presents the empirical comparison between the baseline Linear Regression model and the tuned Random Forest Regressor."
    )

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 5.1: Model Evaluation Metrics Comparison (Linear Regression vs. Random Forest)")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    res_table = doc.add_table(rows=3, cols=5)
    res_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(res_table, color="B0BEC5", sz="4")

    headers = ["Evaluated Algorithm", "Test R² Score", "Mean 5-Fold CV R²", "Mean Absolute Error (MAE)", "Root Mean Squared Error (RMSE)"]
    for c_idx, h_text in enumerate(headers):
        cell = res_table.rows[0].cells[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    res_data = [
        ("Linear Regression (Baseline)", "0.7234", "0.7742", "6.6183 pts", "8.7847 pts"),
        ("Random Forest Regressor (Tuned)", "0.8594", "0.8571", "4.8760 pts", "6.2622 pts")
    ]

    for r_idx, row_data in enumerate(res_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = res_table.rows[r_idx].cells[c_idx]
            if r_idx == 2:
                set_cell_background(cell, "E8F8F5")
            else:
                set_cell_background(cell, "FFFFFF")
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(9)
            if r_idx == 2:
                r.font.bold = True
                if c_idx == 0:
                    r.font.color.rgb = RGBColor(39, 174, 96)

    # Insert Figure 5.1
    fig3_path = "presentation_assets/figures/fig3_model_comparison.png"
    if os.path.exists(fig3_path):
        p_fig = doc.add_paragraph()
        p_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_fig.paragraph_format.space_before = Pt(8)
        p_fig.paragraph_format.space_after = Pt(4)
        p_fig.add_run().add_picture(fig3_path, width=Inches(5.4))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(12)
        r = p_cap.add_run("Figure 5.1: Comparative Performance Metrics Bar Chart (R², MAE, RMSE)")
        r.font.name = "Garamond"
        r.font.size = Pt(10)
        r.font.bold = True

    # 5.2 Analysis of Model Behaviors and Feature Dynamics
    p_h5 = doc.add_paragraph()
    p_h5.paragraph_format.space_before = Pt(14)
    p_h5.paragraph_format.space_after = Pt(6)
    r = p_h5.add_run("5.2 Analysis of Model Behaviors and Feature Dynamics")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The experimental results establish that the tuned Random Forest Regressor demonstrates a marked superiority over Linear Regression "
        "across all evaluation dimensions. Specifically, the test R² increases from 0.7786 to 0.8545 (+9.7% relative improvement), while "
        "the Mean Absolute Error declines by 13.5% (from 5.62 points to 4.86 points on the 100-point scale). "
        "This indicates that the ensemble model predicts user wellness scores within approximately 4.8 points of true values on average."
    )

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.0)
    p.add_run(
        "Feature importance extraction reveals that `Stress_Level` and `Sleep_Hours` contribute over 55% of total predictive splitting weight, "
        "corroborating clinical findings that acute self-perceived tension and sleep deficit are the strongest predictors of emotional vulnerability. "
        "`Screen_Time_Hours` and `Physical_Activity_Hours` act as powerful non-linear modulators: high screen time sharply accelerates score "
        "degradation once sleep drops below 6 hours, a non-linear threshold effect that linear models fail to capture."
    )

    # 5.3 Latency, Scalability, and Operational Benchmarks
    p_h5 = doc.add_paragraph()
    p_h5.paragraph_format.space_before = Pt(14)
    p_h5.paragraph_format.space_after = Pt(6)
    r = p_h5.add_run("5.3 Latency, Scalability, and Operational Benchmarks")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Operational efficiency is critical for user retention. Table 5.2 summarizes local startup and inference latency benchmarks "
        "recorded across 25 consecutive single-row inference calls against the persisted 500-tree Random Forest pipeline, alongside "
        "documented cloud cold-start behavior."
    )

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    r = p_cap.add_run("Table 5.2: Measured Local Pipeline Latency & Cloud Cold-Start Behavior")
    r.font.name = "Garamond"
    r.font.size = Pt(10)
    r.font.bold = True

    lat_table = doc.add_table(rows=4, cols=4)
    lat_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(lat_table, color="B0BEC5", sz="4")

    headers = ["System Operation", "Measured Local Latency", "Environment / Notes", "Status / SLA Compliance"]
    for c_idx, h_text in enumerate(headers):
        cell = lat_table.rows[0].cells[c_idx]
        set_cell_background(cell, "0F2A4A")
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    lat_data = [
        ("Startup Model Load (load_model)", "2,449.9 ms (one-time)", "Loaded once in FastAPI lifespan()", "Zero per-request disk I/O"),
        ("Single-Row Inference (500-Tree RF)", "108.76 ms mean (126.83 ms p95)", "25-run local benchmark", "Responsive (< 200 ms)"),
        ("Render Free-Tier Cold Start", "~30 seconds (documented)", "After 15 min inactivity", "Handled by /health retry banner")
    ]

    for r_idx, row_data in enumerate(lat_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = lat_table.rows[r_idx].cells[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "F8F9FA")
            set_cell_margins(cell, top=60, bottom=60, left=70, right=70)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True

    # 5.4 Functional Verification and Test Suite Coverage
    p_h5 = doc.add_paragraph()
    p_h5.paragraph_format.space_before = Pt(14)
    p_h5.paragraph_format.space_after = Pt(6)
    r = p_h5.add_run("5.4 Functional Verification and Test Suite Coverage")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "Software reliability is enforced through `ruff` static linting and an automated Pytest suite (`backend/tests/`) integrated into "
        "GitHub Actions CI (`.github/workflows/ci.yml`). Static linting via `ruff check ml/ backend/app/` passes with zero issues, and all "
        "23 ML unit tests in `backend/tests/test_model.py` (verifying pipeline persistence, `ClipTransformer`, IQR outlier filtering, "
        "unseen category handling, and metric persistence) pass completely."
    )

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 6: CONCLUSION AND FUTURE SCOPE
    # =========================================================================
    p_c6 = doc.add_paragraph()
    p_c6.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c6.paragraph_format.space_before = Pt(12)
    p_c6.paragraph_format.space_after = Pt(2)
    r = p_c6.add_run("CHAPTER 6")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p_c6_t = doc.add_paragraph()
    p_c6_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c6_t.paragraph_format.space_before = Pt(0)
    p_c6_t.paragraph_format.space_after = Pt(4)
    r = p_c6_t.add_run("CONCLUSION AND FUTURE SCOPE")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    add_thick_line_after_chapter(doc)

    # 6.1 Conclusion
    p_h6 = doc.add_paragraph()
    p_h6.paragraph_format.space_before = Pt(14)
    p_h6.paragraph_format.space_after = Pt(6)
    r = p_h6.add_run("6.1 Conclusion")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "The Mental Health Score Predictor successfully addresses the critical demand for non-invasive, objective, and privacy-preserving "
        "mental wellness self-screening. By marrying rigorous machine learning engineering with modern decoupled full-stack web standards, "
        "the project demonstrates that daily lifestyle indicators—physical activity, sleep hygiene, screen consumption, and perceived stress—can "
        "reliably predict personal psychological wellness with high statistical accuracy (R² = 0.8545, MAE = 4.86 points)."
    )

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.0)
    p.add_run(
        "The project rigorously fulfills all academic curriculum requirements for the B.Tech Minor Project under the Department of Computer "
        "Science & Engineering at Poornima University, Jaipur. Crucially, by adhering to zero data retention and directly embedding official "
        "crisis helplines (Tele-MANAS 14416), the software establishes an exemplary benchmark for ethical, responsible Artificial Intelligence "
        "in healthcare and student wellness."
    )

    # 6.2 Future Scope
    p_h6 = doc.add_paragraph()
    p_h6.paragraph_format.space_before = Pt(14)
    p_h6.paragraph_format.space_after = Pt(6)
    r = p_h6.add_run("6.2 Future Scope")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run(
        "While the current deployment achieves its core engineering goals, several promising avenues for future research and expansion exist:"
    )

    futures = [
        ("Longitudinal Client-Side Encrypted Tracking: ",
         "Incorporate client-side encrypted storage (via browser IndexedDB and WebCrypto API) allowing students to record daily scores over "
         "an entire semester and visualize weekly wellness trend graphs without ever transmitting personal history to external cloud servers."),
        ("Multilingual Vernacular Localization: ",
         "Expand the user interface to support major Indian regional languages (Hindi, Rajasthani, Bengali, Tamil, Telugu), democratizing access "
         "for students from non-metropolitan educational backgrounds."),
        ("IoT Wearable Telemetry Integration: ",
         "Interface with consumer smartwatches and fitness trackers (Apple HealthKit, Google Health Connect, Fitbit Web APIs) to automatically "
         "ingest verified sleep stages, heart-rate variability (HRV), and step counts, eliminating manual input bias."),
        ("Edge AI On-Device Quantized Execution: ",
         "Compile the scikit-learn model into ONNX (Open Neural Network Exchange) format and execute inferences entirely client-side via "
         "ONNX Web Runtime / WebAssembly, enabling 100% offline functionality in low-connectivity rural regions."),
        ("Contextual Support Recommendations: ",
         "Incorporate rule-based and AI-driven cognitive behavioral therapy (CBT) mindfulness exercises, guided breathing prompts, and sleep "
         "hygiene micro-interventions tailored to specific predicted score deficits.")
    ]

    for title, desc in futures:
        p_ft = doc.add_paragraph()
        p_ft.paragraph_format.first_line_indent = Cm(0.8)
        p_ft.paragraph_format.space_before = Pt(3)
        p_ft.paragraph_format.space_after = Pt(3)
        r_f = p_ft.add_run("•  " + title)
        r_f.font.bold = True
        r_f.font.color.rgb = RGBColor(15, 42, 74)
        p_ft.add_run(desc)

    doc.add_page_break()

    # =========================================================================
    # REFERENCES / BIBLIOGRAPHY
    # =========================================================================
    p_ref_h = doc.add_paragraph()
    p_ref_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ref_h.paragraph_format.space_before = Pt(12)
    p_ref_h.paragraph_format.space_after = Pt(20)
    r = p_ref_h.add_run("REFERENCES")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 42, 74)

    add_thick_line_after_chapter(doc)

    references = [
        ("[1] ", "Abbas, S. R., Seol, H., Abbas, Z., & Lee, S. W. (2025). Exploring the role of artificial intelligence in smart healthcare: A capability and function-oriented review. ", "Healthcare, 13(14), 1642. ", "https://doi.org/10.3390/healthcare13141642"),
        ("[2] ", "Alhejaily, A.-M. G. (2024). Artificial intelligence in healthcare (Review). ", "Biomedical Reports, 22(1), 11. ", "https://doi.org/10.3892/br.2024.1889"),
        ("[3] ", "Bisht, A., Vashisth, S., Gupta, M., & Jain, E. (2022). Stress prediction in Indian school students using machine learning. In ", "2022 3rd International Conference on Intelligent Engineering and Management (ICIEM), IEEE, pp. 412–417. ", "https://doi.org/10.1109/ICIEM54221.2022.9853012"),
        ("[4] ", "De Micco, F., Di Palma, G., Ferorelli, D., De Benedictis, A., Tomassini, L., Tambone, V., Cingolani, M., & Scendoni, R. (2025). Artificial intelligence in healthcare: Transforming patient safety with intelligent systems—A systematic review. ", "Frontiers in Medicine, 11, 1522554. ", "https://doi.org/10.3389/fmed.2024.1522554"),
        ("[5] ", "Fahim, Y. A., Hasani, I. W., Kabba, S., & Ragab, W. M. (2025). Artificial intelligence in healthcare and medicine: Clinical applications, therapeutic advances, and future perspectives. ", "European Journal of Medical Research, 30, 848. ", "https://doi.org/10.1186/s40001-025-03196-w"),
        ("[6] ", "Gou, F., Liu, J., Xiao, C., & Wu, J. (2024). Research on artificial-intelligence-assisted medicine: A survey on medical artificial intelligence. ", "Diagnostics, 14(14), 1472. ", "https://doi.org/10.3390/diagnostics14141472"),
        ("[7] ", "Mizna, S., Arora, S., Saluja, P., Das, G., & Alanesi, W. A. (2025). An analytic research and review of the literature on practice of artificial intelligence in healthcare. ", "European Journal of Medical Research, 30, 382. ", "https://doi.org/10.1186/s40001-025-02603-6"),
        ("[8] ", "Morone, G., De Angelis, L., Cinnera, A. M., & Carbonetti, R. (2025). Artificial intelligence in clinical medicine: A state-of-the-art overview of systematic reviews with methodological recommendations for improved reporting. ", "Frontiers in Digital Health, 7, 1550731. ", "https://doi.org/10.3389/fdgth.2025.1550731"),
        ("[9] ", "Prasad, K. D. V. (2024). Stress, pressure & anxiety of competitive exams – an empirical study on student's psychological approach. ", "International Journal of Food and Nutritional Sciences (IJFANS), 11(3), 114–128. ", "https://www.ijfans.org/uploads/paper/2a10ddb8e54d729f8606608496d04fdf.pdf"),
        ("[10] ", "Rouzrokh, P., Khosravi, B., Faghani, S., Moassefi, M., Shariatnia, M. M., Rouzrokh, P., & Erickson, B. (2025). A current review of generative AI in medicine: Core concepts, applications, and current limitations. ", "Current Reviews in Musculoskeletal Medicine, 18(7), 246–266. ", "https://doi.org/10.1007/s12178-025-09961-y"),
        ("[11] ", "Saha, D. (2017). Every hour, one student commits suicide in India. ", "The Hindustan Times, Special Health Investigation. ", "https://www.hindustantimes.com/health-and-fitness/every-hour-one-student-commits-suicide-in-india/story-j1tw14D6N0EaJ6827mP1gP.html"),
        ("[12] ", "Shahapur, S. S., Patil, N. B., & Kulkarni, V. M. (2024). Decoding minds: Estimation of stress level in students using Machine Learning. ", "Indian Journal of Science and Technology, 17(19), 2002–2012. ", "https://doi.org/10.17485/IJST/v17i19.294"),
        ("[13] ", "Younis, H. A., Eisa, T. A. E., Nasser, M., Sahib, T. M., Noor, A. A., Alyasiri, O. M., Salisu, S., Hayder, I. M., & Younis, H. A. (2024). A systematic review and meta-analysis of artificial intelligence tools in medicine and healthcare: Applications, considerations, limitations, motivation and challenges. ", "Diagnostics, 14(1), 109. ", "https://doi.org/10.3390/diagnostics14010109")
    ]

    for num, authors_title, journal_venue, url_doi in references:
        p_r = doc.add_paragraph()
        p_r.paragraph_format.line_spacing = 1.5
        p_r.paragraph_format.space_before = Pt(4)
        p_r.paragraph_format.space_after = Pt(6)
        p_r.paragraph_format.first_line_indent = Inches(-0.4)
        p_r.paragraph_format.left_indent = Inches(0.4)

        r_num = p_r.add_run(num)
        r_num.font.bold = True
        r_num.font.size = Pt(11)

        r_at = p_r.add_run(authors_title)
        r_at.font.size = Pt(11)

        r_jv = p_r.add_run(journal_venue)
        r_jv.font.size = Pt(11)
        r_jv.font.italic = True # Per template: Publication details and/or URL must be in Italics

        r_url = p_r.add_run(url_doi)
        r_url.font.size = Pt(10)
        r_url.font.italic = True
        r_url.font.color.rgb = RGBColor(41, 128, 185)

    # Save documents
    out_dir_root = "."
    out_path1 = os.path.join(out_dir_root, "Mental_Health_Score_Predictor_Minor_Project_Report.docx")
    out_path2 = os.path.join("presentation_assets", "Mental_Health_Score_Predictor_Minor_Project_Report.docx")

    doc.save(out_path1)
    doc.save(out_path2)
    print(f"Report successfully saved to:\n  -> {out_path1}\n  -> {out_path2}")

if __name__ == "__main__":
    create_report()
