from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

def generar_pdf(historial, chat_id):
    if not historial:
        return None

    ruta = f"data/progreso_{chat_id}.pdf"
    doc = SimpleDocTemplate(ruta)
    elements = []

    styles = getSampleStyleSheet()
    elements.append(Paragraph("Historial de Peso", styles["Heading1"]))
    elements.append(Spacer(1, 0.5 * inch))

    data = [["Fecha", "Peso (kg)"]]
    for r in historial:
        data.append([r["fecha"], str(r["peso"])])

    elements.append(Table(data))
    doc.build(elements)

    return ruta
