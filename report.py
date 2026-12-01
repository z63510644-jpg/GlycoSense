from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

def build_pdf(result: dict, lang: str, txt: dict) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
                            topMargin=18*mm, bottomMargin=18*mm)
    styles = getSampleStyleSheet()
    title = ParagraphStyle("GS_Title", parent=styles["Title"], textColor=colors.HexColor("#087F7A"), fontSize=22, spaceAfter=10)
    body = ParagraphStyle("GS_Body", parent=styles["BodyText"], leading=16, fontSize=9)
    story = [Paragraph("GlycoSense", title),
             Paragraph("Educational Diabetes-Related Indicator Assessment" if lang=="en" else "تقييم تعليمي للمؤشرات المرتبطة بالسكري", body),
             Spacer(1, 8*mm)]
    band = txt[result["band"]]
    story.append(Paragraph(f"<b>{txt['score']}:</b> {result['score']}/100 — {band}", body))
    story.append(Spacer(1, 5*mm))
    data = [[txt["indicators"], "Value"],
            [txt["age_label"], str(result["data"]["age"])],
            [txt["glucose_label"], f'{result["data"]["glucose"]} mg/dL'],
            [txt["bmi_label"], str(result["data"]["bmi"])],
            [txt["bp_label"], f'{result["data"]["systolic"]} mmHg']]
    table = Table(data, colWidths=[75*mm, 75*mm])
    table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#087F7A")),
                               ("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.lightgrey),
                               ("PADDING",(0,0),(-1,-1),8)]))
    story.extend([table, Spacer(1,6*mm), Paragraph(txt["score_note"],body),
                  Spacer(1,4*mm), Paragraph(txt["disclaimer"],body)])
    doc.build(story)
    return buffer.getvalue()
