from fpdf import FPDF

def generate_pdf(summary, output_path):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.multi_cell(0, 10, summary)

    pdf.output(output_path)