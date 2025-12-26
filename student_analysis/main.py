from analysis import get_students_from_user
from db import insert_students_into_db

# Step 1: Take input
students = get_students_from_user()

# Step 2: Insert into MySQL
insert_students_into_db(students)
