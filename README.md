# Student Learning Portal - OOP1 Assignment

## Overview
This project is a Python-based **Student Learning Portal** system that demonstrates Object-Oriented Programming (OOP) concepts while following Digital Public Goods (DPG) standards.

## Domain
**Education** - Student Learning Portal / Digital Exam & Results Management System

## Features Implemented

### Task 1 - OOP Basics ✓
**Two Classes Created:**

1. **Student Class**
   - Attributes: `student_id`, `name`, `age`, `_email` (private), `courses_enrolled`
   - Instance Methods:
     - `enroll_course()` - Enroll in a course
     - `display_info()` - Display student information
     - `_mask_email()` - Privacy helper method
   - Class Methods:
     - `get_total_students()` - Get total student count
     - `create_sample_student()` - Factory method for testing
   - Object Creation and Interaction: Demonstrated in `main()`

2. **Course Class**
   - Attributes: `course_id`, `course_name`, `instructor`, `max_students`, `enrolled_students`
   - Instance Methods:
     - `add_student()` - Add student to course
     - `display_info()` - Display course information
   - Class Methods:
     - `get_total_courses()` - Get total course count

3. **StudentPortal Class (Bonus)**
   - Main system coordinator
   - Manages students and courses using dictionaries

### Task 2 - Python Data Structures ✓
**Dictionary Data Structure:**
- `students_db` - Stores Student objects with student_id as key
- `courses_db` - Stores Course objects with course_id as key

**Functions:**
- `add_student()` - Add records to dictionary
- `add_course()` - Add course records
- `display_all_students()` - Loop through and display all students
- `display_all_courses()` - Loop through and display all courses
- `find_student()` - Lookup student by ID (dictionary key access)
- `find_course()` - Lookup course by ID

### Task 3 - Methods & DPG Alignment ✓
**Instance Methods:**
- `enroll_course()`, `display_info()`, `add_student()`, etc.

**Class Methods:**
- `Student.get_total_students()` - Track total students
- `Student.create_sample_student()` - Factory pattern
- `Course.get_total_courses()` - Track total courses

## Digital Public Goods (DPG) Standards Compliance

### 1. ✓ Open-Source
- **Uploaded to GitHub** (as required)
- Code is freely available for inspection and modification
- No proprietary dependencies

### 2. ✓ Inclusive and Accessible Design
- Clear, readable code with comprehensive documentation
- Descriptive variable names and comments
- Simple console interface accessible to all users
- No barriers to entry (Python is free and cross-platform)

### 3. ✓ Privacy-Respecting
- **Email addresses are masked** when displayed (`_mask_email()` method)
- Private attributes use underscore prefix (`_email`)
- No personal data stored in plain text outputs
- Student information only displays necessary details

### 4. ✓ Modular and Reusable
- Separate classes for different concerns (Student, Course, Portal)
- Each class has single responsibility
- Methods are small and focused
- Easy to extend with new features
- Can be imported and reused in other projects

## Project Structure
```
OOP1_Assignment/
├── student_portal.py    # Main program file
├── README.md           # This documentation
├── sample_output.txt   # Program execution output
└── screenshots/        # Program execution and code screenshots
    ├── Screenshot (135).png
    ├── Screenshot (136).png
    ├── Screenshot (137).png
    ├── Screenshot (138).png
    └── Screenshot (139).png
```

## How to Run

### Prerequisites
- Python 3.6 or higher installed

### Execution Steps
1. Open terminal/command prompt
2. Navigate to project directory:
   ```bash
   cd c:\Users\alpha\Downloads\Assignments\OOP1_Assignment
   ```
3. Run the program:
   ```bash
   python student_portal.py
   ```

## Sample Output
The program will:
1. Create 3 students and 2 courses
2. Enroll students in courses
3. Display all students with masked emails (privacy-respecting)
4. Display all courses with enrollment status
5. Show portal statistics using class methods
6. Demonstrate dictionary lookup functionality

**See `sample_output.txt` or the screenshots in the `screenshots/` folder for full program output.**

## Assignment Requirements Checklist

- [x] **Two classes** with attributes and methods (Student, Course)
- [x] **Object creation** and interaction demonstrated
- [x] **One data structure** implemented (Dictionary - `students_db`, `courses_db`)
- [x] **Add and display functions** for data structure
- [x] **Instance method** implemented (multiple: `enroll_course`, `display_info`, `add_student`)
- [x] **Class method** implemented (`get_total_students()`, `get_total_courses()`)
- [x] **DPG Standards** followed:
  - [x] Open-source (uploaded to GitHub)
  - [x] Inclusive and accessible design
  - [x] Privacy-respecting (email masking)
  - [x] Modular and reusable architecture

## Code Quality
- **Docstrings** for all classes and methods
- **Type hints** in method signatures
- **Clear comments** explaining logic
- **Consistent naming** conventions (snake_case for methods, PascalCase for classes)
- **Error handling** for edge cases (course full, duplicate enrollment)

## Future Enhancements
- Add grade management system
- Implement data persistence (JSON/database)
- Add user authentication
- Create web interface
- Add unit tests

## Author
**Student Name:** Alpha Dumbuya  
**Student ID:** 905007050  
**Program:** Bachelor in Information Technology (BIT)  
**Course:** BIT1102 - PROG211 Object-Oriented Programming 1  
**Semester:** 03 (September 2026 to February 2027)  
**Instructor:** Amandus Benjamin Coker

## License
This project is submitted as an academic assignment and follows Limkokwing University's academic integrity policies.

---

**Note:** This solution demonstrates fundamental OOP concepts while maintaining alignment with Digital Public Goods principles to ensure the code is ethical, sustainable, and beneficial for educational purposes.
