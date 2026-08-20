# create a simple ai agent   

def create_agent(name, role, goals):
    agent = {
        "name": name,
        "role": role,
        "goals": goals,
        "status": "active"
    }
    return agent


def show_student_timetable(student_name, timetable):
    """Display a student's classes grouped by day."""
    days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")
    lines = [f"Timetable for {student_name}", "=" * (15 + len(student_name))]

    for day in days:
        lines.append(f"\n{day}")
        classes = timetable.get(day, [])
        if not classes:
            lines.append("  No classes")
            continue

        for class_details in classes:
            subject = class_details["subject"]
            time = class_details["time"]
            room = class_details.get("room", "Room not assigned")
            lines.append(f"  {time} - {subject} ({room})")

    schedule = "\n".join(lines)
    print(schedule)
    return schedule


class StudentTimetableChatbot:
    """A simple chatbot for viewing and updating a student's timetable."""

    def __init__(self, student_name, timetable):
        self.student_name = student_name
        self.timetable = timetable

    def help(self):
        return (
            "Commands:\n"
            "  timetable - Show the complete timetable\n"
            "  add - Add a class\n"
            "  help - Show these commands\n"
            "  exit - Close the chatbot"
        )

    def add_class(self):
        day = input("Day: ").strip().capitalize()
        if day not in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"):
            return "Please enter a day from Monday to Saturday."

        subject = input("Subject: ").strip()
        time = input("Time (for example, 09:00-10:00): ").strip()
        room = input("Room: ").strip() or "Room not assigned"

        if not subject or not time:
            return "Subject and time are required."

        self.timetable.setdefault(day, []).append(
            {"subject": subject, "time": time, "room": room}
        )
        return f"Added {subject} on {day} at {time} in {room}."

    def respond(self, message):
        command = message.strip().lower()
        if command == "timetable":
            return show_student_timetable(self.student_name, self.timetable)
        if command == "add":
            return self.add_class()
        if command == "help":
            return self.help()
        if command == "exit":
            return "Goodbye!"
        return "I do not understand that command. Type 'help' to see available commands."

    def start(self):
        print(f"Hello {self.student_name}! I am your timetable chatbot.")
        print("Type 'help' to see what I can do.")

        while True:
            message = input("\nYou: ")
            response = self.respond(message)
            if message.strip().lower() == "timetable":
                continue
            print(f"Bot: {response}")
            if message.strip().lower() == "exit":
                break


def main():
    student_timetable = {
        "Monday": [
            {"time": "09:00-10:00", "subject": "Mathematics", "room": "A101"},
            {"time": "11:00-12:00", "subject": "Physics", "room": "B204"},
        ],
        "Tuesday": [
            {"time": "10:00-11:00", "subject": "Computer Science", "room": "Lab 2"},
        ],
        "Thursday": [
            {"time": "14:00-15:00", "subject": "English", "room": "C103"},
        ],
    }

    chatbot = StudentTimetableChatbot("Student", student_timetable)
    chatbot.start()


if __name__ == "__main__":
    main()
