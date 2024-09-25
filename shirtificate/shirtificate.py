from fpdf import FPDF

name = input("Name: ")

pdf = FPDF(format = "A4")
pdf.add_page(orientation = "p")
pdf.image("shirtificate.png")
pdf.set_font(style="Arial" , size = 13)
pdf.set_text_color(255, 255, 255)
pdf.text(20,5,"CS50 Shirtificate")
pdf.text(20,10,text=name)
pdf.output("shirtificate.pdf")
