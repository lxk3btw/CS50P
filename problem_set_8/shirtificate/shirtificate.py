from fpdf import FPDF

def main():
    name = input("Name: ")

    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()

    # Title
    pdf.set_font("helvetica", "B", 50)
    pdf.cell(0, 20, "CS50 Shirtificate", align="C")
    pdf.ln(20)

    # Shirt image
    pdf.image("shirtificate.png", x=10, y=70, w=190)

    # Name
    pdf.set_font("helvetica", "B", 30)
    pdf.set_text_color(255, 255, 255)  # White color
    pdf.cell(0, 185, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")

if __name__ == "__main__":
    main()

#pdf.cell(208, -275, f"{name} took CS50", align="C")
