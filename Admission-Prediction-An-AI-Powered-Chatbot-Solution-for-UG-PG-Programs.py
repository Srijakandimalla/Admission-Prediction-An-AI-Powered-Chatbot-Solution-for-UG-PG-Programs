def get_basic_info():
    student_info = {}
    print("Chatbot is ready to talk! Type `exit` or `stop` at any time to end the conversation.")
    student_info['name'] = input("AdmissionBot: What is your name?\nYou: ")
    student_info['age'] = input("AdmissionBot: What is your age?\nYou: ")
    student_info['nationality'] = input("AdmissionBot: What is your nationality?\nYou: ")
    student_info['last_degree'] = input("AdmissionBot: What is the last degree you completed? (For UG, you can say 'High School' or 'Intermediate')\nYou: ")
    student_info['course_type'] = input("AdmissionBot: Are you applying for an Undergraduate (UG) or Postgraduate (PG) program?\nYou: ").strip().lower()
    print(f"AdmissionBot: Thank you, {student_info['name']}. Let's proceed with the admission questions!")
    return student_info


pg_course_questions = {
    'mtech': [
        "What was your undergraduate major?",
        "What is your GATE score?",
        "Do you have any research experience?",
        "What are your career goals after MTech?",
        "How would you contribute to our research community?",
    ],
    'mca': [
        "What is your bachelor’s degree percentage?",
        "Do you have any programming experience?",
        "What is your rank in the MCA entrance exam?",
        "Which programming languages are you familiar with?",
        "Have you developed any software or applications before?",
    ],
    'masters': [
        "What was your undergraduate degree?",
        "What is your area of specialization for your Masters?",
        "Do you have any research or work experience?",
        "What projects have you worked on during your undergraduate studies?",
    ],
}

ug_course_questions = {
    'aiml': [
        "Do you have experience with programming languages such as Python or C++?",
        "What high school subjects were you most interested in?",
        "Do you have any experience in AI/ML projects or competitions?",
        "Are you familiar with machine learning concepts like neural networks?",
        "What coding competitions or hackathons have you participated in?",
        "Are you interested in research or software development in AI/ML?",
        "Do you have knowledge of data structures and algorithms?",
        "What inspires you to work in AI/ML?",
        "Have you built any AI models or applications?",
        "Are you familiar with libraries like TensorFlow or PyTorch?",
        "What are your long-term goals in AI/ML?",
        "Do you keep up with AI advancements?",
        "Have you done any AI/ML certifications?",
        "Do you enjoy mathematics and problem-solving?",
        "How do you handle complex coding challenges?"
    ],
    'civil': [
        "What is your JEE score?",
        "Do you have any experience with structural design?",
        "Have you worked on any civil engineering projects?",
        "Are you interested in sustainable building practices?",
        "How do you handle challenging design problems?",
    ],
    'mechanical': [
        "What is your JEE score?",
        "Do you have any experience with mechanical tools or design?",
        "Have you worked on any engineering projects?",
        "What subjects did you excel in during high school?",
        "Do you enjoy working on practical hands-on projects?",
    ],
    'cyber security': [
        "Do you have experience with networking or programming?",
        "What subjects related to computers did you enjoy in high school?",
        "Have you participated in any cybersecurity competitions?",
        "Are you familiar with encryption techniques?",
        "Do you have hands-on experience in ethical hacking?",
    ],
    'data science': [
        "Do you have experience with Python or R?",
        "Have you participated in any data science competitions?",
        "Are you familiar with machine learning algorithms?",
        "Do you have experience with data analysis or big data tools?",
    ],
    'it': [
        "What is your JEE score?",
        "Do you have any coding experience from high school?",
        "What programming languages are you familiar with?",
        "Have you worked on any coding or tech-related projects?",
    ],
}


def ask_course_questions(course_type):
    if course_type == "ug":
        course_field = input("AdmissionBot: What field are you applying for? (e.g., AIML, Civil, Mechanical, Cyber Security, Data Science, IT)\nYou: ").strip().lower()
        questions = ug_course_questions.get(course_field)
    else:
        course_field = input("AdmissionBot: What field are you applying for? (e.g., MTech, MCA, Masters)\nYou: ").strip().lower()
        questions = pg_course_questions.get(course_field)

    if not questions:
        print("AdmissionBot: Sorry, I don't have questions for that course field.")
        return

    for q in questions:
        answer = input(f"AdmissionBot: {q}\nYou: ")
        if answer.lower() in ['exit', 'stop']:
            print("AdmissionBot: Conversation ended by user.")
            return

    print("AdmissionBot: Thank you for your responses! I will process your application and get back to you soon.")
    another = input("AdmissionBot: Is there another student who would like to interact with me? (yes/no)\nYou: ")
    if another.strip().lower() == 'yes':
        main()
    else:
        print("AdmissionBot: Thank you! All interactions have been recorded.")


def main():
    student_info = get_basic_info()
    ask_course_questions(student_info['course_type'])


# Start the chatbot
main()
