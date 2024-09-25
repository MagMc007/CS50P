from fpdf2 import FPDF

class PDF():
    


user_input = input("Name: ")
pdf = FPDF()
pdf.add_page()
pdf.cell(text = name
         )
pdf.output("shirtificate.pdf")
