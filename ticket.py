"""Ticket creation module for the Week 9 IT Helpdesk tutorial."""


def create_ticket():
    """Collect ticket details from the user and return them as a tuple."""
    print("=== IT Helpdesk Ticket ===")

    student_name = input("Student Name : ").strip()
    student_id = input("Student ID : ").strip()
    issue = input("Issue : ").strip()
    location = input("Location : ").strip()

    while True:
        priority = input("Priority (High/Medium/Low): ").strip().capitalize()
        if priority in ("High", "Medium", "Low"):
            break
        print("Invalid priority. Please enter High, Medium, or Low.")

    return student_name, student_id, issue, location, priority
