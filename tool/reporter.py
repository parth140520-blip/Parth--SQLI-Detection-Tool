from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch

def generate_report(results):

    doc = SimpleDocTemplate("Advanced_SQLi_Report.pdf")
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("Advanced SQL Injection Report", styles["Title"]))
    elements.append(Spacer(1, 0.3 * inch))

    data = [["URL", "Parameter", "Payload", "Response Time", "Vulnerable"]]

    for r in results:
        data.append([
            r["url"],
            r["param"],
            r["payload"],
            str(r["response_time"]),
            str(r["vulnerable"])
        ])

    table = Table(data)
    table.setStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('GRID', (0,0), (-1,-1), 1, colors.black)
    ])

    elements.append(table)
    doc.build(elements)
