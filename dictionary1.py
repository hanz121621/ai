# Artificial Intelligence Lab - Question 1
# Student Dictionary with nested courses and assessments

student = {
    "Full name": "Hana Nigussie",
    "ID": "MTUUR/4317/16",
    "Sex": "Female",
    "Age": 22,
    "Year": 3,
    "Courses": {
        "Mobile application development": {
            "Assessment": {
                "Test": 18,
                "Assignment": 15,
                "Project": 22,
                "quizzes": 12,
                "final exam": 35
            },
            "Grade": "A"
        },
        "Artificial intelligence and Expert systems": {
            "Assessment": {
                "Test": 20,
                "Assignment": 18,
                "Project": 25,
                "quizzes": 10,
                "final exam": 30
            },
            "Grade": "B+"
        },
        "Internet Programming": {
            "Assessment": {
                "Test": 16,
                "Assignment": 14,
                "Project": 20,
                "quizzes": 13,
                "final exam": 38
            },
            "Grade": "A-"
        },
        "System and network administration": {
            "Assessment": {
                "Test": 19,
                "Assignment": 16,
                "Project": 23,
                "quizzes": 11,
                "final exam": 32
            },
            "Grade": "A"
        }
    }
}

# V. Print the Full Name from dictionary
print("Full Name from dictionary:")
print(student["Full name"])

# VI. Display all information stored inside dictionary
print("\nAll information stored inside the dictionary:")
import pprint
pprint.pprint(student)

# VII. Display the assessment value of Mobile application development only
print("\nAssessment value of Mobile application development only:")
print(student["Courses"]["Mobile application development"]["Assessment"])

# VIII. Display the Final exam result of Internet Programming only
print("\nFinal exam result of Internet Programming only:")
print(student["Courses"]["Internet Programming"]["Assessment"]["final exam"] )