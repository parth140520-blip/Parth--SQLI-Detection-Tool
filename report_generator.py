from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch

def generate_report(results, metrics, filename="SQLi_Report.pdf"):
    doc = SimpleDocTemplate(filename)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("SQL Injection Detection Report", styles["Title"]))
    elements.append(Spacer(1, 0.5 * inch))

    data = [["Payload", "Response Time", "Length", "Status", "Vulnerable"]]

    for r in results:
        data.append([
            r["payload"],
            str(r["response_time"]),
            str(r["length"]),
            str(r["status"]),
            str(r["vulnerable"])
        ])

    table = Table(data)
    table.setStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('GRID', (0,0), (-1,-1), 1, colors.black)
    ])

    elements.append(table)
    elements.append(Spacer(1, 0.5 * inch))

    elements.append(Paragraph("Performance Metrics:", styles["Heading2"]))

    for key, value in metrics.items():
        elements.append(Paragraph(f"{key}: {value}", styles["Normal"]))

    doc.build(elements)
