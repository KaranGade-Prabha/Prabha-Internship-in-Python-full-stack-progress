_students=[]
_next_id=1
def save_student(name):
    global _next_id
    row={"id":_next_id,"name":name}; _next_id+=1
    _students.append(row); return row
def fetch_students(): return list(_students)
