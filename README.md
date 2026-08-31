# Week 9 Tutorial 9 - IT Helpdesk Ticket Registration System

## 1. Purpose of the Application
This project is a simple **IT Helpdesk Ticket Registration System** for the City University Malaysia IT Support team.

Students can report common technical problems such as:
- Unable to login to LMS
- WiFi connection problem
- Printer malfunction
- Password reset request
- Other IT support issues

Before a technician investigates the problem, the program creates a helpdesk ticket containing the student's information, issue, location, priority, assigned technician, and ticket status.

## 2. Tech Stack
- Python 3
- Modular Python programming
- Command Line Interface (CLI)
- Visual Studio Code

## 3. Project Structure
```text
week_9/
├── main.py
├── ticket.py
├── display.py
└── README.md
```

### `ticket.py`
Collects the user's ticket details:
- Student Name
- Student ID
- Issue
- Location
- Priority: High / Medium / Low

### `main.py`
Controls the program flow and assigns a technician based on priority:
- **High** → Ahmad
- **Medium** → Siti
- **Low** → Ali

### `display.py`
Displays the completed helpdesk ticket with a default status of **Pending**.

## 4. How to Use
1. Open the `week_9` folder in Visual Studio Code.
2. Open the VS Code terminal.
3. Make sure Python 3 is installed.
4. Run:

```bash
python main.py
```

5. Enter the requested ticket information.
6. Select a priority level: `High`, `Medium`, or `Low`.
7. The program automatically assigns the correct technician and displays the helpdesk ticket.

## 5. Example Run
```text
=== IT Helpdesk Ticket ===
Student Name : izzad
Student ID : 12345678910
Issue : blue screen pc
Location : lab 101 level 1
Priority (High/Medium/Low): High

========== HELPDESK TICKET ==========
Student Name : izzad
Student ID   : 12345678910
Issue        : blue screen pc
Location     : lab 101 level 1
Priority     : High
Technician   : Ahmad
Status       : Pending
=====================================
```

## 6. Demonstration
A screen recording or GIF can be created by running `python main.py` in the VS Code terminal and demonstrating ticket registration for the High, Medium, and Low priority options.
