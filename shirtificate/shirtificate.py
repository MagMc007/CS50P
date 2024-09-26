from fpdf import FPDF


class Shirtificate(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 50)
        self.cell(0, 60, 'CS50 Shirtificate', align='C')


name = input("Name: ")


pdf = Shirtificate(orientation='P', format='A4')

pdf.set_auto_page_break(auto=False)


pdf.add_page()

pdf.set_font('helvetica', 'B', 40)
pdf.set_text_color(255, 255, 255)


shirt_image = 'shirtificate.png'
image_width = 180
image_x = (210 - image_width) / 2
pdf.image(shirt_image, x=image_x, y=60, w=image_width)

pdf.set_y(150)
pdf.cell(0, 10, name + " took CS50", align='C')


pdf.output('shirtificate.pdf')



