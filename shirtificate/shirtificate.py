from fpdf2 import FPDF

user_input = input("Name: ")

pdf = FPDF()
pdf.add_page()
pdf.image("shirtificate.png")
pdf.set_text_color(255, 255, 255)
pdf.text(name)
pdf.output("shirtificate.pdf")
