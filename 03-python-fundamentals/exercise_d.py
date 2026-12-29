# List of CS subjects
cs_subjects = [
    "Introduction to Programming",
    "Data Structures and Algorithms",
    "Discrete Mathematics",
    "Computer Organization and Architecture",
    "Operating Systems",
    "Object-Oriented Programming (OOP)",
    "Computer Networks",
    "Database Management Systems (DBMS)",
    "Distributed Systems",
    "Compilers and Programming Languages",
    "Cybersecurity and Cryptography",
    "Cloud Computing",
    "Software Engineering",
    "Theory of Computation",
    "Web Development",
    "Human-Computer Interaction (HCI)",
    "Artificial Intelligence",
    "Machine Learning",
    "Data Science and Big Data",
    "Computer Vision",
    "Natural Language Processing (NLP)",
    "Computer Graphics"
]

# Get the cs subject name from the user
cs_subject_name = input("Enter the CS subject name: ").strip().lower()

# A loop that goes through each item in the cs subject until it finds a match
# We have access to two values: the i which represents the index starting from 1, and the cs_subject which is the item itself
for i, cs_subject in enumerate(cs_subjects, start=1):
    # We check if there is match, regardless of case
    if cs_subject.lower()==cs_subject_name:
        print(f"CS Subject Found! Position {i}")
        break;
else:
    print("Not Found!")
