from fpdf import FPDF

# Create a custom FPDF class to simplify centering text
class Shirtificate(FPDF):
    def header(self):
        # Add title at the top, centered
        self.set_font('Arial', 'B', 24)
        self.cell(0, 20, 'CS50 Shirtificate', ln=True, align='C')

# Get user's name
name = input("Enter your name: ")

# Create instance of Shirtificate class
pdf = Shirtificate(orientation='P', format='A4')

# Disable automatic page breaks to avoid overflow
pdf.set_auto_page_break(auto=False)

# Add a page
pdf.add_page()

# Set font for the name
pdf.set_font('Arial', 'B', 40)
pdf.set_text_color(255, 255, 255)  # White text

# Image dimensions and position
shirt_image = 'shirtificate.png'
image_width = 180  # width of the shirt image
image_x = (210 - image_width) / 2  # Centering the image horizontally (A4 width is 210mm)
pdf.image(shirt_image, x=image_x, y=60, w=image_width)

# Add the user's name on top of the image, centered
pdf.set_y(150)  # Position the text vertically (adjust as needed)
pdf.cell(0, 10, name, align='C')

# Output the PDF to a file
pdf.output('shirtificate.pdf')

print("Shirtificate created successfully!")
