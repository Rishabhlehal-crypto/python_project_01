from pathlib import Path


def create_student_profile(name, student_id, dept):

    if not name.strip() or not student_id.strip():
        raise ValueError("Name and Student ID cannot be empty.")

    profile_text = (
        f"STUDENT PROFILE\n"
        f"Name: {name.strip()}\n"
        f"ID: {student_id.strip()}\n"
        f"Dept: {dept.strip()}\n"
    )

    file_path = Path("profile.txt")
    file_path.write_text(profile_text, encoding="utf-8")

    print("[SUCCESS] Profile saved to profile.txt")


if _name_ == "_main_":
    create_student_profile("Rahul Kumar", "GU-1002", "AI & DS")
