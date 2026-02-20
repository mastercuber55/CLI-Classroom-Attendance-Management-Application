# -------------------------------
# CLASSROOM ATTENDANCE MANAGER
# -------------------------------

students = {
    "Apurva": {
        "rollno": 1,
        "daysPresent": 0,
        "attendancePercent": 0.00
    }
}

records = {
    "8 Feb": {
        "Apurva": "absent"
    }
}

# -------------------------------
# STUDENT MANAGEMENT FUNCTIONS
# -------------------------------

def addStudent(name):
    name = name.capitalize()

    student = {
        "rollno": len(students) + 1,
        "daysPresent": 0,
        "attendancePercent": 0.00
    }

    students[name] = student

    for date in records:
        records[date][name] = "absent"

    print("Added student:", name)


def removeStudent(name):
    name = name.capitalize()

    if name not in students:
        print("Student not found")
        return

    del students[name]

    for date in records:
        if name in records[date]:
            del records[date][name]

    print("Removed student:", name)


def getStudent(name):
    name = name.capitalize()

    if name not in students:
        print("Student not found")
        return None

    totalWorkingDays = len(records)
    student = students[name]

    if totalWorkingDays == 0:
        student["attendancePercent"] = 0
    else:
        student["attendancePercent"] = (
            student["daysPresent"] / totalWorkingDays
        ) * 100

    return student

# -------------------------------
# ATTENDANCE MANAGEMENT FUNCTIONS
# -------------------------------

def updateAttendanceOfAStudent(date, name, statusNew):
    name = name.capitalize()

    if date not in records:
        records[date] = {}

    if name not in students:
        print("Student not found")
        return

    if name not in records[date]:
        records[date][name] = "absent"

    statusCurrent = records[date][name]
    student = students[name]

    if statusCurrent == "present" and statusNew == "absent":
        student["daysPresent"] -= 1
    elif statusCurrent == "absent" and statusNew == "present":
        student["daysPresent"] += 1

    records[date][name] = statusNew


def updateAttendanceOfAllStudents(date):
    if date not in records:
        records[date] = {}
        for studentName in students:
            records[date][studentName] = "absent"

    for studentName in students:
        status = input(
            "Status of student " + studentName + ": "
        ).lower()

        while status != "present" and status != "absent":
            print("ERROR: status must be either 'present' or 'absent'")
            status = input(
                "Status of student " + studentName + ": "
            ).lower()

        updateAttendanceOfAStudent(date, studentName, status)

# -------------------------------
# DISPLAY FUNCTIONS
# -------------------------------

def getAttendanceOfADate(date):
    if date not in records:
        print("No records found for this date")
        return

    for studentName, status in records[date].items():
        student = students[studentName]
        print(student["rollno"], ".", studentName, status)


def getAttendanceOverall():
    for studentName in students:
        student = getStudent(studentName)
        if student:
            print(
                student["rollno"],
                ".",
                studentName,
                student["attendancePercent"]
            )

# -------------------------------
# MAIN PROGRAM
# -------------------------------

def main():
    while True:
        options = """
        #### CLASSROOM ATTENDANCE MANAGER ####
        Select an option from below by number
        1. Add Student
        2. Remove Student
        3. Get Student
        4. Update Specific Student
        5. Update All Students one by one
        6. Get attendance of all students of a date
        7. Get overall attendance of all students
        8. Exit Application
        """

        selectedOption = input(options)
        if not selectedOption.isdigit():
            print("ERROR: Enter a numerical option")
            continue
        selectedOption = int(selectedOption)
        if selectedOption < 1 or selectedOption > 8:
            print("ERROR: Option must be between 1 and 8")
            continue

        if selectedOption == 1:
            addStudent(input("Enter name of the student to add: "))
        elif selectedOption == 2:
            removeStudent(input("Enter name of the student to remove: "))
        elif selectedOption == 3:
            studentName = input("Enter name of the student to check: ")
            student = getStudent(studentName)
            if student:
                print(student["rollno"], ".", studentName, student["attendancePercent"])

        elif selectedOption == 4:
            date = input("Enter date for attendance: ")
            name = input("Enter name of the student: ")
            status = input("Was the student 'present' or 'absent': ").lower()

            while status != "present" and status != "absent":
                print("ERROR: status must be either 'present' or 'absent'")
                status = input("Was the student 'present' or 'absent': ").lower()
            updateAttendanceOfAStudent(date, name, status)
        elif selectedOption == 5:
            date = input("Enter date for attendance: ")
            updateAttendanceOfAllStudents(date)
        elif selectedOption == 6:
            date = input("Enter date for attendance: ")
            getAttendanceOfADate(date)
        elif selectedOption == 7:
            getAttendanceOverall()
        elif selectedOption == 8:
            consent = input("Are you sure you wish to quit? (y for yes): ")
            if consent.lower() == "y":
                break
main()