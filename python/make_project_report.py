import os
import subprocess
import copy
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Preformatted, Spacer, Paragraph, PageBreak, Image, Table, TableStyle

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PE_PATH = os.path.join(BASE_DIR, "verilog", "pe.v")
TB_PE_PATH = os.path.join(BASE_DIR, "verilog", "tb_pe.v")
WAVE_IMG_PATH = os.path.join(BASE_DIR, "output", "waveform_pe_screenshot.png")
PDF_PATH = os.path.join(BASE_DIR, "Project_Report.pdf")

with open(PE_PATH, "r", encoding="utf-8") as f:
    pe_code = f.read()

with open(TB_PE_PATH, "r", encoding="utf-8") as f:
    tb_pe_lines = f.readlines()

# Clean up any duplicate blank lines in tb_pe.v so it fits on Page 3 cleanly
clean_tb_lines = []
prev_blank = False
for line in tb_pe_lines:
    is_blank = (line.strip() == '')
    if is_blank and prev_blank:
        continue
    clean_tb_lines.append(line)
    prev_blank = is_blank
clean_tb_code = ''.join(clean_tb_lines)

doc = SimpleDocTemplate(
    PDF_PATH,
    pagesize=letter,
    leftMargin=36,
    rightMargin=36,
    topMargin=30,
    bottomMargin=30
)

# Title style: strictly black and white
title_style = ParagraphStyle(
    name="ReportTitle",
    fontName="Helvetica-Bold",
    fontSize=13,
    leading=16,
    textColor=colors.black,
    spaceAfter=4
)

section_style = ParagraphStyle(
    name="SectionHeading",
    fontName="Helvetica-Bold",
    fontSize=10,
    leading=13,
    textColor=colors.black,
    spaceBefore=2,
    spaceAfter=2
)

code_style_pe = ParagraphStyle(
    name="CodeBlockPE",
    fontName="Courier",
    fontSize=7.2,
    leading=9.0,
    textColor=colors.black
)

code_style_tb = ParagraphStyle(
    name="CodeBlockTB",
    fontName="Courier",
    fontSize=5.6,
    leading=5.8,
    textColor=colors.black
)

table_cell_bold = ParagraphStyle(
    name="TableCellBold",
    fontName="Helvetica-Bold",
    fontSize=9,
    leading=12,
    textColor=colors.black
)

table_cell = ParagraphStyle(
    name="TableCell",
    fontName="Helvetica",
    fontSize=9,
    leading=12,
    textColor=colors.black
)

story = []

# ==============================================================================
# PAGE 1: PROJECT TITLE & STUDENT NAMES / WORK TABLE ONLY
# ==============================================================================
story.append(Paragraph("EE224 Digital Systems Project", title_style))

table_data = [
    [Paragraph("Name", table_cell_bold), Paragraph("Work", table_cell_bold)],
    [Paragraph("Dev Tinker", table_cell), Paragraph("Python coding and report writing", table_cell)],
    [Paragraph("Vedant Dhirde", table_cell), Paragraph("Verilog coding", table_cell)]
]
table = Table(table_data, colWidths=[180, 360])
table.setStyle(TableStyle([
    ('GRID', (0,0), (-1,-1), 0.5, colors.black),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f0f0f0')),
    ('TOPPADDING', (0,0), (-1,-1), 3),
    ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
]))
story.append(table)

# PageBreak ensures Page 1 contains ONLY Title and Names / Work
story.append(PageBreak())

# ==============================================================================
# PAGE 2: PART A: PROCESSING ELEMENT (PE) DESIGN (pe.v)
# ==============================================================================
story.append(Paragraph("Part A: Processing Element (PE) Design", title_style))
story.append(Paragraph("1. pe.v", section_style))
story.append(Preformatted(pe_code, code_style_pe))

story.append(PageBreak())

# ==============================================================================
# PAGE 3: PART A: PROCESSING ELEMENT (PE) TESTBENCH (tb_pe.v - Pure EE224 Slide Format)
# ==============================================================================
story.append(Paragraph("Part A: Processing Element (PE) Testbench", title_style))
story.append(Paragraph("2. tb_pe.v", section_style))
story.append(Preformatted(clean_tb_code, code_style_tb))

story.append(PageBreak())

# ==============================================================================
# PAGE 4: PART A: MODELSIM WAVEFORM SCREENSHOT
# ==============================================================================
story.append(Paragraph("Part A: Processing Element (PE) Waveform", title_style))
story.append(Paragraph("3. ModelSim Behavioral Simulation Waveform", section_style))
story.append(Spacer(1, 10))

# Width 540 pt, aspect ratio height = 540 * (550 / 1024) = ~290 pt
story.append(Image(WAVE_IMG_PATH, width=540, height=290))

# Build document with auto-retry if file is locked
for attempt in range(3):
    try:
        story_copy = copy.copy(story)
        doc.build(story_copy)
        print(f"Generated {PDF_PATH} successfully on attempt {attempt+1}.")
        break
    except PermissionError:
        print(f"File locked on attempt {attempt+1}, releasing Acrobat...")
        subprocess.run(["powershell", "-Command", "Stop-Process -Name Acrobat, AcroRd32 -Force -ErrorAction SilentlyContinue"])
        import time
        time.sleep(0.8)
