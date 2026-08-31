"""Display module for the Week 9 IT Helpdesk tutorial."""


def display_ticket(student_name, student_id, issue, location, priority, technician, status="Pending"):
    """Display a formatted IT helpdesk ticket."""
    print("\n========== HELPDESK TICKET ==========")
    print(f"Student Name : {student_name}")
    print(f"Student ID   : {student_id}")
    print(f"Issue        : {issue}")
    print(f"Location     : {location}")
    print(f"Priority     : {priority}")
    print(f"Technician   : {technician}")
    print(f"Status       : {status}")
    print("=====================================")
