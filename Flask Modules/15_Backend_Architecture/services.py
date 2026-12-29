from repositories import save_student,fetch_students
def create_student(name): return save_student(name)
def list_students(): return fetch_students()
