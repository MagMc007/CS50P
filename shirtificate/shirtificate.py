from fpdf2 import FPDF

class PDF(FPDF):


user_input = input("Name: ")
pdf = FPDF()
pdf.add_page()
pdf.cell(text = name
         )
pdf.output("shirtificate.pdf")
