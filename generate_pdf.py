from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

def create_resume():
    c = canvas.Canvas("static/resume.pdf", pagesize=letter)
    width, height = letter
    
    # Header
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, 750, "ANTONY JOE")
    
    c.setFont("Helvetica", 10)
    c.drawString(50, 735, "Kochi, Kerala | +91 9567689795 | tony.akkarakalam@gmail.com")
    c.drawString(50, 720, "LinkedIn: https://www.linkedin.com/in/antony-joe-083444322")
    
    c.line(50, 710, 550, 710)
    
    y = 690
    
    # Education
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "EDUCATION")
    y -= 20
    
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, y, "Master of Computer Applications (MCA)")
    c.setFont("Helvetica", 11)
    c.drawRightString(550, y, "2025 – 2027 (Expected)")
    y -= 15
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "Rajagiri College of Social Sciences (RCSS), Kochi")
    y -= 15
    c.drawString(50, y, "Current Semester: 2")
    y -= 25
    
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, y, "Bachelor of Computer Applications (BCA)")
    c.setFont("Helvetica", 11)
    c.drawRightString(550, y, "2022 – 2025")
    y -= 15
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "St. Berchmans College (SBC), Changanasserry")
    y -= 25
    
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "Class XII (CBSE) - Rajagiri Christu Jayanthi Public School")
    c.drawRightString(550, y, "2022")
    y -= 15
    c.drawString(50, y, "Class X (CBSE) - Rajagiri Christu Jayanthi Public School")
    c.drawRightString(550, y, "2020")
    y -= 30

    # Internship
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "INTERNSHIP")
    y -= 20
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, y, "Flutter App Development Intern")
    c.setFont("Helvetica", 11)
    c.drawRightString(550, y, "June – July 2024")
    y -= 15
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "ICT Academy of Kerala, Technopark Phase 4, Trivandrum")
    y -= 15
    c.drawString(65, y, "• Completed Monsoon Internship in Flutter and Dart")
    y -= 15
    c.drawString(65, y, "• Developed a complete To-Do mobile application as final project")
    y -= 30
    
    # Projects
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "ACADEMIC PROJECTS")
    y -= 20
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, y, "To-Do Mobile Application (Flutter + Dart)")
    c.drawRightString(550, y, "2024")
    y -= 15
    c.setFont("Helvetica", 10)
    c.drawString(65, y, "• Built cross-platform task management app with CRUD operations and local storage")
    y -= 25
    
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, y, "Turf Management System Website")
    c.drawRightString(550, y, "2024")
    y -= 15
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "HTML, CSS, JavaScript, PHP, MySQL")
    y -= 15
    c.drawString(65, y, "• Full-stack web application for turf booking with user authentication and admin panel")
    y -= 30
    
    # Skills
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "TECHNICAL SKILLS")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "Programming Languages: Python, Java, C, C++, Dart")
    y -= 15
    c.drawString(50, y, "Web Technologies: HTML, CSS, JavaScript, PHP, MySQL")
    y -= 15
    c.drawString(50, y, "Mobile Development: Flutter")
    y -= 15
    c.drawString(50, y, "Others: Hardware & Networking fundamentals")
    y -= 30
    
    # Achievements
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "ACHIEVEMENTS & LEADERSHIP")
    y -= 20
    c.setFont("Helvetica", 10)
    c.drawString(50, y, "• Head Coordinator – Gaming Event, Magnera 2024 (Department Fest)")
    y -= 15
    c.drawString(50, y, "• 1st Prize – Escape Room Challenge, Nexcore Intercollegiate Fest, Feb 2024")
    y -= 15
    c.drawString(50, y, "• 2nd Prize – Mr. Detective, AGAROSH 2K24 Intercollegiate Fest, Jan 2024")
    
    c.save()

if __name__ == "__main__":
    create_resume()
