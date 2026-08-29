def course_bot():
    print("CourseBot: Hi! Welcome to EduTech. Type 'help' to see options or 'bye' to exit.")

    courses = {
        "python": {"duration": "2 months", "fees": "₹6000"},
        "java": {"duration": "3 months", "fees": "₹7000"},
        "web development": {"duration": "4 months", "fees": "₹8000"},
    }

    while True:
        user_input = input("You: ").lower()

        if user_input == "bye":
            print(" CourseBot: Thank you! Have a great day")
            break

        elif user_input == "help":
            print("CourseBot: You can ask things like:")
            print("- What courses are available?")
            print("- Tell me about Python course")
            print("- Fees for Java")
            print("- Duration of Web Development")

        elif "courses" in user_input:
            print("CourseBot: We offer:")
            for c in courses:
                print(f"- {c.title()}")

        elif "python" in user_input:
            print(f" CourseBot: Python course is {courses['python']['duration']} long and costs {courses['python']['fees']}.")

        elif "java" in user_input:
            print(f" CourseBot: Java course is {courses['java']['duration']} long and costs {courses['java']['fees']}.")

        elif "web development" in user_input:
            print(f" CourseBot: Web Development course is {courses['web development']['duration']} long and costs {courses['web development']['fees']}.")

        else:

            print(" CourseBot: Sorry, I didn't understand that. Type 'help' for options.")

# Run the bot
course_bot()
