from cProfile import label
from turtle import bgcolor, width

from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('helvetica','B',15)
        width = self.get_string_width(self.title)+5
        self.set_x((210-width)/2)
        self.set_draw_color(0,1,2)
        self.set_fill_color(230,200,0)
        self.set_text_color(220,50,50)
        self.set_line_width(1)
        self.cell(width,9,self.title, new_x="LMARGIN", new_y="NEXT", align='C', fill=True)
        self.ln(10)
        pass


    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica',"I",12)
        self.set_text_color(128)
        self.cell(0,10, f"Page {self.page_no()}",align='C')

        pass


    def chapter_title(self, num, title):
        self.set_font('helvetica','',12)
        self.set_fill_color(200,230,250)
        self.cell(0,6,f"Chapter {num} : {title}", new_x="LMARGIN", new_y="NEXT",align='L', fill=True)
        pass


    def chapter_body(self, filepath):
        with open(filepath,"rb") as fh:
            txt = fh.read().decode('latin-1')
        self.set_font("Times",size=12)
        
        self.multi_cell(0,5,text=txt)
        self.ln()
        self.set_font(style='I')
        self.cell(0,5,text="End of excerpt")
        pass


    def print_chapter(self,num, title, filepath):
        self.add_page()
        self.chapter_title(num, title)
        self.chapter_body(filepath=filepath)
        pass


pdf = PDF()
pdf.set_title("100 ways to learn programming")
pdf.set_author("Anshul Mehta")


pdf.print_chapter(1,'Getting Started With Programming','para.txt')  
pdf.print_chapter(2,'Which Programming Language to Learn','para.txt')  
pdf.output("Sample2.pdf")  