"""Main application for the Week 9 IT Helpdesk Ticket Registration System."""

from ticket import create_ticket
from display import display_ticket


def main():
    student_name, student_id, issue, location, priority = create_ticket()

    # Assign the technician based on the selected priority level.
    if priority == "High":
        technician = "Ahmad"
    elif priority == "Medium":
        technician = "Siti"
    else:  # Low
        technician = "Ali"

    display_ticket(
        student_name,
        student_id,
        issue,
        location,
        priority,
        technician,
    )


if __name__ == "__main__":
    main()
