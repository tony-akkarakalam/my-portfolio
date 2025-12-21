from fpdf import FPDF
import os

class CLEAN_PDF(FPDF):
    def header(self):
        # Header is generated manually in the body to control control flow better
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'Page ' + str(self.page_no()), 0, 0, 'C')

    def section_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_text_color(0, 0, 0) # Black
        self.cell(0, 8, title, 0, 1, 'L')
        self.line(10, self.get_y(), 200, self.get_y()) # Horizontal line
        self.ln(2)

    def section_body(self, body):
        self.set_font('Arial', '', 10)
        self.set_text_color(50, 50, 50) # Dark Gray
        self.multi_cell(0, 5, body)
        self.ln(3)

    def entry_title(self, title, date=''):
        self.set_font('Arial', 'B', 10)
        self.set_text_color(0, 0, 0)
        self.cell(140, 5, title, 0, 0)
        self.set_font('Arial', 'I', 10)
        self.cell(0, 5, date, 0, 1, 'R')

    def entry_sub(self, subtitle):
        self.set_font('Arial', 'I', 10)
        self.set_text_color(40, 40, 40)
        self.cell(0, 5, subtitle, 0, 1)

    def bullet_point(self, text):
        self.set_font('Arial', '', 10)
        self.set_text_color(50, 50, 50)
        self.cell(5) # Indent
        self.cell(3, 5, chr(149), 0, 0) # Bullet
        self.multi_cell(0, 5, text)

# Create PDF
pdf = CLEAN_PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# --- HEADER ---
pdf.set_font('Arial', 'B', 24)
pdf.cell(0, 10, 'ANTONY JOE', 0, 1, 'C')

pdf.set_font('Arial', '', 10)
pdf.cell(0, 5, 'Kochi, Kerala  |  +91 9567689795  |  tony.akkarakalam@gmail.com', 0, 1, 'C')
pdf.cell(0, 5, 'LinkedIn: linkedin.com/in/antony-joe-083444322', 0, 1, 'C')
pdf.ln(5)

# --- OBJECTIVE ---
pdf.section_title('OBJECTIVE')
pdf.section_body('Passionate MCA student looking forward for an exciting career in the IT industry seeking to leverage my technical and leadership skills for organizational growth and self development.')
pdf.ln(2)

# --- EDUCATION ---
pdf.section_title('EDUCATION')

pdf.entry_title('Rajagiri College of Social Sciences (RCSS)', 'Expected 01/2027')
pdf.entry_sub('Master of Computer Applications (MCA) - Semester 2')
pdf.ln(2)

pdf.entry_title('St. Berchmans College (SBC)', '03/2025')
pdf.entry_sub('Bachelor of Computer Applications (BCA)')
pdf.ln(2)

pdf.entry_title('Rajagiri Christu Jayanthi Public School', '')
pdf.entry_sub('Class XII & Class X (CBSE)')
pdf.ln(2)

# --- TECHNICAL SKILLS ---
pdf.section_title('TECHNICAL SKILLS')
pdf.section_body('Languages: Python, Java, C, C++, Dart, PHP, HTML/CSS, SQL')
pdf.section_body('Soft Skills: Leadership, Problem-Solving, Communication, Creative Thinking')
pdf.ln(2)

# --- EXPERIENCE ---
pdf.section_title('EXPERIENCE')
pdf.entry_title('ICT Academy of Kerala', '06/2024 - 07/2024')
pdf.entry_sub('Intern - Flutter App Development')
pdf.bullet_point('Supported team members in their daily tasks, reducing workload burden.')
pdf.bullet_point('Gained hands-on experience in various software programs and industry practices.')
pdf.bullet_point('Contributed to a positive team environment by collaborating on group projects.')
pdf.ln(2)

# --- PROJECTS ---
pdf.section_title('PROJECTS')
pdf.entry_title('STYLE AI (BCA Major Project)', '')
pdf.bullet_point('Comprehensive AI-powered application integrating Computer Vision and Machine Learning.')
pdf.ln(1)
pdf.entry_title('To-Do Mobile Application', '')
pdf.bullet_point('Cross-platform task management app built with Flutter and Dart.')
pdf.ln(2)

# --- ACHIEVEMENTS ---
pdf.section_title('ACHIEVEMENTS')
pdf.bullet_point('Head Coordinator of Gaming Event, Magnera 2024 (Department Fest).')
pdf.bullet_point('1st Prize in Escape Room Challenge at Nexcore Intercollegiate Competition (Feb 2024).')
pdf.bullet_point('2nd Prize in Mr. Detective at AGAROSH 2K24 Intercollegiate Competition (Jan 2024).')
pdf.ln(2)

# --- TRAININGS & CERTIFICATIONS ---
pdf.section_title('TRAININGS & CERTIFICATIONS')
pdf.bullet_point('Workshop on Statistical Data Science with Python Essentials.')
pdf.bullet_point('AI for Students: Build your own Generative AI Model.')
pdf.bullet_point('Add-on Course: Hardware and Networking.')
pdf.ln(2)

# --- LANGUAGES ---
pdf.section_title('LANGUAGES')
pdf.section_body('English, Malayalam, Hindi')

# Output
valid_path = os.path.join("static", "resume.pdf")
pdf.output(valid_path)
print(f"Resume generated at {valid_path}")
