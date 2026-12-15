"""
Student Learning Portal - OOP Assignment
A simple education management system following DPG principles

This program demonstrates:
- Object-Oriented Programming concepts
- Python data structures (dictionary)
- Instance and class methods
- Digital Public Goods alignment (open-source, privacy-respecting, modular)

Author: Alpha Dumbuya
Student ID: 905007050
Program: Bachelor in Information Technology (BIT)
Course: BIT1102 - PROG211 Object-Oriented Programming 1
Semester: 03 (September 2026 to February 2027)
Instructor: Amandus Benjamin Coker
"""


class Student:
    """
    Represents a student in the learning portal
    """
    # Class variable to track total number of students
    total_students = 0
    
    def __init__(self, student_id, name, age, email):
        """
        Initialize a new student
        
        Args:
            student_id (str): Unique identifier for the student
            name (str): Student's full name
            age (int): Student's age
            email (str): Student's email (stored securely, not displayed)
        """
        self.student_id = student_id
        self.name = name
        self.age = age
        self._email = email  # Private attribute for privacy
        self.courses_enrolled = []
        Student.total_students += 1
    
    def enroll_course(self, course_name):
        """
        Instance method: Enroll student in a course
        
        Args:
            course_name (str): Name of the course to enroll in
        """
        if course_name not in self.courses_enrolled:
            self.courses_enrolled.append(course_name)
            print(f"{self.name} enrolled in {course_name}")
        else:
            print(f"{self.name} is already enrolled in {course_name}")
    
    def display_info(self):
        """
        Instance method: Display student information (privacy-respecting)
        """
        print(f"\n--- Student Information ---")
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Email: {self._mask_email()}")  # Masked for privacy
        print(f"Courses Enrolled: {', '.join(self.courses_enrolled) if self.courses_enrolled else 'None'}")
    
    def _mask_email(self):
        """
        Private helper method: Mask email for privacy protection
        
        Returns:
            str: Masked email address
        """
        if '@' in self._email:
            local, domain = self._email.split('@')
            masked_local = local[0] + '*' * (len(local) - 2) + local[-1] if len(local) > 2 else local[0] + '*'
            return f"{masked_local}@{domain}"
        return "***"
    
    @classmethod
    def get_total_students(cls):
        """
        Class method: Get total number of students in the system
        
        Returns:
            int: Total number of students
        """
        return cls.total_students
    
    @classmethod
    def create_sample_student(cls, student_id):
        """
        Class method: Create a sample student for testing
        
        Args:
            student_id (str): ID for the sample student
            
        Returns:
            Student: A new Student instance with sample data
        """
        return cls(student_id, "Sample Student", 20, "alphadumbuya7@gmail.com")


class Course:
    """
    Represents a course in the learning portal
    """
    # Class variable to track all courses
    total_courses = 0
    
    def __init__(self, course_id, course_name, instructor, max_students=30):
        """
        Initialize a new course
        
        Args:
            course_id (str): Unique identifier for the course
            course_name (str): Name of the course
            instructor (str): Instructor's name
            max_students (int): Maximum number of students allowed
        """
        self.course_id = course_id
        self.course_name = course_name
        self.instructor = instructor
        self.max_students = max_students
        self.enrolled_students = []
        Course.total_courses += 1
    
    def add_student(self, student):
        """
        Instance method: Add a student to the course
        
        Args:
            student (Student): Student object to add
        """
        if len(self.enrolled_students) < self.max_students:
            if student.student_id not in [s.student_id for s in self.enrolled_students]:
                self.enrolled_students.append(student)
                student.enroll_course(self.course_name)
            else:
                print(f"{student.name} is already enrolled in {self.course_name}")
        else:
            print(f"Course {self.course_name} is full!")
    
    def display_info(self):
        """
        Instance method: Display course information
        """
        print(f"\n--- Course Information ---")
        print(f"Course ID: {self.course_id}")
        print(f"Course Name: {self.course_name}")
        print(f"Instructor: {self.instructor}")
        print(f"Enrolled Students: {len(self.enrolled_students)}/{self.max_students}")
        if self.enrolled_students:
            print("Student List:")
            for student in self.enrolled_students:
                print(f"  - {student.name} (ID: {student.student_id})")
    
    @classmethod
    def get_total_courses(cls):
        """
        Class method: Get total number of courses in the system
        
        Returns:
            int: Total number of courses
        """
        return cls.total_courses


class StudentPortal:
    """
    Main portal system to manage students and courses using a dictionary data structure
    """
    
    def __init__(self):
        """
        Initialize the student portal with empty dictionaries
        """
        # Using dictionary as the required data structure
        self.students_db = {}  # Key: student_id, Value: Student object
        self.courses_db = {}   # Key: course_id, Value: Course object
    
    def add_student(self, student):
        """
        Add a student to the portal database
        
        Args:
            student (Student): Student object to add
        """
        self.students_db[student.student_id] = student
        print(f"Student {student.name} added to portal")
    
    def add_course(self, course):
        """
        Add a course to the portal database
        
        Args:
            course (Course): Course object to add
        """
        self.courses_db[course.course_id] = course
        print(f"Course {course.course_name} added to portal")
    
    def display_all_students(self):
        """
        Display all students in the portal (using dictionary iteration)
        """
        print("\n" + "="*50)
        print("ALL STUDENTS IN PORTAL")
        print("="*50)
        
        if not self.students_db:
            print("No students registered yet.")
        else:
            for student_id, student in self.students_db.items():
                student.display_info()
    
    def display_all_courses(self):
        """
        Display all courses in the portal (using dictionary iteration)
        """
        print("\n" + "="*50)
        print("ALL COURSES IN PORTAL")
        print("="*50)
        
        if not self.courses_db:
            print("No courses available yet.")
        else:
            for course_id, course in self.courses_db.items():
                course.display_info()
    
    def find_student(self, student_id):
        """
        Find a student by ID using dictionary lookup
        
        Args:
            student_id (str): Student ID to search for
            
        Returns:
            Student or None: Student object if found, None otherwise
        """
        return self.students_db.get(student_id)
    
    def find_course(self, course_id):
        """
        Find a course by ID using dictionary lookup
        
        Args:
            course_id (str): Course ID to search for
            
        Returns:
            Course or None: Course object if found, None otherwise
        """
        return self.courses_db.get(course_id)
    
    def display_statistics(self):
        """
        Display portal statistics using class methods
        """
        print("\n" + "="*50)
        print("PORTAL STATISTICS")
        print("="*50)
        print(f"Total Students: {Student.get_total_students()}")
        print(f"Total Courses: {Course.get_total_courses()}")
        print(f"Students in Database: {len(self.students_db)}")
        print(f"Courses in Database: {len(self.courses_db)}")


def main():
    """
    Main function demonstrating the Student Learning Portal system
    """
    print("="*50)
    print("STUDENT LEARNING PORTAL SYSTEM")
    print("Following Digital Public Goods Standards")
    print("="*50)
    
    # Create portal instance
    portal = StudentPortal()
    
    # Create students
    student1 = Student("S001", "Alice Johnson", 20, "alphadumbuya7@gmail.com")
    student2 = Student("S002", "Bob Smith", 22, "alphadumbuya7@gmail.com")
    student3 = Student("S003", "Carol Williams", 19, "alphadumbuya7@gmail.com")
    
    # Add students to portal (using dictionary)
    portal.add_student(student1)
    portal.add_student(student2)
    portal.add_student(student3)
    
    # Create courses
    course1 = Course("C101", "Introduction to Python", "Dr. Brown", max_students=2)
    course2 = Course("C102", "Object-Oriented Programming", "Prof. Davis", max_students=3)
    
    # Add courses to portal (using dictionary)
    portal.add_course(course1)
    portal.add_course(course2)
    
    # Enroll students in courses
    print("\n--- Enrollment Process ---")
    course1.add_student(student1)
    course1.add_student(student2)
    course1.add_student(student3)  # This should show "Course is full"
    
    course2.add_student(student1)
    course2.add_student(student3)
    
    # Display all information
    portal.display_all_students()
    portal.display_all_courses()
    portal.display_statistics()
    
    # Demonstrate dictionary lookup
    print("\n--- Finding Student by ID ---")
    found_student = portal.find_student("S002")
    if found_student:
        found_student.display_info()
    
    # Demonstrate class method
    print("\n--- Using Class Method ---")
    sample_student = Student.create_sample_student("S999")
    sample_student.display_info()


if __name__ == "__main__":
    main()
