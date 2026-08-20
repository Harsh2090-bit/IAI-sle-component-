Student Timetable AI Agent

A simple Python-based student timetable assistant that allows users to view and update their class schedule through a command-line chatbot.

Features
View the complete student timetable
Add new classes
Display classes grouped by day
Show information about the AI agent
Simple command-line interface
Easy to extend with additional features
Project Structure
IAI-sle-component-/
│
├── timetable_agent.py
├── README.md
└── CONTRIBUTING.md

Requirements
Python 3.8 or higher
Git (optional, for contributing to the project)

No external Python packages are required for the basic version.

How to Run

Clone the repository:

git clone https://github.com/Harsh2090-bit/IAI-sle-component-.git


Move into the project directory:

cd IAI-sle-component-


Run the agent:

python timetable_agent.py


On some systems, you may need:

python3 timetable_agent.py

Available Commands

Once the program starts, you can use:

help


Displays all available commands.

timetable


Displays the student's timetable.

add


Allows you to add a new class.

agent


Displays information about the timetable agent.

exit


Closes the application.

Example
Hello Student!
I am Timetable Assistant.
Type 'help' to see what I can do.

You: timetable

Monday
  09:00-10:00 - Mathematics (A101)
  11:00-12:00 - Physics (B204)

Tuesday
  10:00-11:00 - Computer Science (Lab 2)

Thursday
  14:00-15:00 - English (C103)

Future Improvements

Possible improvements include:

Save timetable data to a JSON file
Edit and delete classes
Detect timetable conflicts
Natural-language timetable queries
Add an LLM-powered conversational interface
Add a web interface
Add reminders for upcoming classes
Support multiple students
Add database storage
Contributing

Contributions are welcome. Please read CONTRIBUTING.md before submitting changes.

License

This project is open source and available for educational and personal use.
