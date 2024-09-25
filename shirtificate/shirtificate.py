from fpdf import FPDF

name = input("Name: ")

pdf = FPDF()
pdf.add_page()
pdf.image("shirtificate.png")
pdf
pdf.set_text_color(255, 255, 255)

pdf.text(text=name)
pdf.output("shirtificate.pdf")
