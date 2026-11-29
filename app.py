from flask import Flask, render_template, request,redirect,url_for,session
from db_config import get_database_cannection

app = Flask(__name__)

app.secret_key = 'student_task_manager'

# Route for the login page
@app.route("/login", methods=["GET", "POST"])
def login():

    
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
    
        # database connection
        connection =get_database_cannection()

        # cursor  object
        cursor=connection.cursor(dictionary=True)

        query=""" SELECT * FROM users WHERE username= %s AND password = %s"""

        cursor.execute(query,(username,password))
        user=cursor.fetchone()
        cursor.close()
        connection.close()
           

        # Check if the username and password are correct
        if user:
            session['user_id']=user['user_id']
            session['full_name']=user['full_name']

            return redirect('/')
        else:
            error_message = "Invalid username or password. Please try again."
            return render_template("login.html", error=error_message)
    return render_template("login.html",error= None)


# Logout Route
@app.route("/logout")
def logout():
    session.clear()
    return redirect('/login')

# Dahboard Page
@app.route("/")
def home():

    # Check user login
    if 'user_id' not in session:
        return redirect('/login')
    # create a connection to the database
    connection = get_database_cannection()

    # create a cursor to execute SQL queries
    cursor = connection.cursor()

    # SQL query to count the number of students in the database
    query = """select count(*) from students"""

    # execute the query and fetch the result
    cursor.execute(query)

    # fetch the count of students from the result
    total_students = cursor.fetchone()[0]
    
    # fetch the count of courses
    cursor.execute("SELECT COUNT(*) FROM student_tasks")
    total_assignments = cursor.fetchone()[0]

    # fetch the count of tasks
    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    # fetch the count of attendance records
    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_attendance_records = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return render_template("index.html", total_students=total_students, total_assignments=total_assignments, total_tasks=total_tasks, total_attendance_records=total_attendance_records)


#add student
@app.route('/add_student', methods=['GET', 'POST'])
def add_student():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
        
    if request.method == 'POST':
        # Get the form data
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        course_name = request.form['course_name']
        email = request.form['email']

        #create a database connection
        connection = get_database_cannection()
        
        #create a cursor object to execute SQL queries
        cursor = connection.cursor(dictionary=True)
        
        #define the SQL query to insert a new student record into the database
        query = """INSERT INTO students (first_name, last_name, gender, mobile_number, course_name, email, admission_date) VALUES (%s, %s, %s, %s, %s, %s, CURDATE())"""


        #execute the query with the form data
        cursor.execute(query, (first_name, last_name, gender, mobile_number, course_name, email))
        
        #commit the changes to the database
        connection.commit()

        #close the cursor and connection
        cursor.close()
        connection.close()

        return redirect('/students')  # Redirect to the students page after adding a student
    return render_template('add_student.html')


@app.route('/students')
def students():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    
    #creating a database connection
    connection = get_database_cannection()

    #create a cursor object to execute SQL queries
    cursor = connection.cursor(dictionary=True)
    
    #define the SQL query to retrieve all student records from the database, ordered by student_id in descending order
    query = "SELECT * FROM students ORDER BY student_id DESC"
    
    #execute the query to retrieve all student records
    cursor.execute(query)

    #fetch all results
    student_list = cursor.fetchall()

    #close the cursor and connection
    cursor.close()
    connection.close()

    return render_template('students.html', students=student_list)





@app.route('/edit_student/<int:student_id>',methods=['GET', 'POST'])

def edit_student(student_id):

# Check user login
    if 'user_id' not in session:
         return redirect('/login')

    #creating a database connection
    connection = get_database_cannection()

    #create a cursor object to execute SQL queries
    cursor = connection.cursor(dictionary=True)

    if request.method == 'POST':
        #Get form data

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        course_name = request.form['course_name']
        email = request.form['email']

        #sql update query
        query = """
            UPDATE students SET first_name=%s,last_name=%s,gender=%s,mobile_number=%s,email=%s,course_name=%s WHERE student_id=%s"""

        cursor.execute(query, (first_name, last_name, gender, mobile_number,  email,course_name,student_id))

        #commit the changes to the database
        connection.commit()
        
        #close the cursor and connection
        cursor.close()
        connection.close()
        
        return redirect('/students')  # Redirect to the students page after adding a student
       
    

        #define the SQL query to retrieve all student records from the database, ordered by student_id in descending order
    query = """SELECT * FROM students WHERE student_id=%s"""


        #execute the query to retrieve all student records
    cursor.execute(query,(student_id,))

        #fetch all results
    student = cursor.fetchone()

        #close the cursor and connection
    cursor.close()
    connection.close()

    return render_template('edit_student.html', student=student)


@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):

# Check user login
    if 'user_id' not in session:
         return redirect('/login')

    Connection =get_database_cannection()

    cursor = Connection.cursor(dictionary=True)

    query = """DELETE FROM students WHERE student_id=%s"""

    cursor.execute(query,(student_id,))

    Connection.commit()

    cursor.close()
    Connection.close()
    return redirect('/students')

#attendance data

@app.route("/attendance", methods=["GET", "POST"])
def attendance():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    
    connection =get_database_cannection()
    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":
        student_id = request.form["student_id"]
        attendance_status = request.form["attendance_status"]
        attendance_date = request.form["attendance_date"]
        remark = request.form["remarks"]

        # SQL query to insert attendance record into the database
        query = """INSERT INTO attendance (student_id, attendance_status, attendance_date, remarks) VALUES (%s, %s, %s, %s)"""

        cursor.execute(query, (student_id, attendance_status, attendance_date, remark))
        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for("attendance"))

    # Fetch the list of students for the dropdown
    cursor.execute("SELECT student_id, first_name, last_name FROM students ORDER BY  first_name ASC ")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("attendance.html", students=students)

#attendance report

@app.route("/attendance_report")
def attendance_report():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    
    connection =get_database_cannection()
    cursor = connection.cursor(dictionary=True)

    # SQL query to fetch attendance records along with student details
    query = """
        SELECT a.attendance_id, a.student_id, s.first_name, s.last_name, s.course_name, a.attendance_date, a.attendance_status, a.remarks
        FROM attendance a
        JOIN students s ON a.student_id = s.student_id
        ORDER BY a.attendance_id DESC
    """

    cursor.execute(query)

    # Fetch attendance records

    attendances = cursor.fetchall()
    
    cursor.close()
    connection.close()

    return render_template("attendance_report.html", attendances=attendances)


@app.route("/add_task", methods=["GET", "POST"])
def add_task():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    

    if request.method == "POST":
        connection =get_database_cannection()
        cursor = connection.cursor(dictionary=True)

        task_name = request.form["task_name"]
        task_description = request.form["task_description"]
        due_date = request.form["due_date"]
        maximum_marks = request.form["maximum_marks"]

        # SQL query to insert attendance record into the database
        query = """INSERT INTO tasks (task_name, task_description, due_date, maximum_marks) VALUES (%s, %s, %s, %s)"""

        cursor.execute(query, (task_name, task_description, due_date, maximum_marks))
        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for("tasks"))
    return render_template("add_task.html")

@app.route('/tasks')
def tasks():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    
    #creating a database connection
    connection = get_database_cannection()

    #create a cursor object to execute SQL queries
    cursor = connection.cursor(dictionary=True)
    
    #define the SQL query to retrieve all student records from the database, ordered by student_id in descending order
    query = "SELECT * FROM tasks ORDER BY task_id DESC"
    
    #execute the query to retrieve all student records
    cursor.execute(query)

    #fetch all results
    task_list = cursor.fetchall()
    
    #close the cursor and connection
    cursor.close()
    connection.close()

    return render_template('tasks.html', tasks=task_list)

#Assign Task Page

@app.route("/assign_task", methods=["GET", "POST"])
def assign_task():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    
    connection = get_database_cannection()
    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":
        # Get the form data
        student_id = request.form["student_id"]
        task_id = request.form["task_id"]
        submission_status = request.form["submission_status"]
        marks_obtained = request.form["marks_obtained"]
        remarks = request.form["remarks"]

        # SQL query to insert an assignment record into the database
        query = """INSERT INTO student_tasks (student_id, task_id, submission_status, marks_obtained, remarks,submission_date) VALUES (%s, %s, %s, %s, %s,CURDATE())"""

        cursor.execute(
            query, (student_id, task_id, submission_status, marks_obtained, remarks)
        )
        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for("student_tasks"))

    # Fetch the list of students and tasks for the dropdowns
    cursor.execute("SELECT student_id, first_name, last_name FROM students ORDER BY first_name ASC")
    students = cursor.fetchall()

    cursor.execute("SELECT task_id, task_name FROM tasks ORDER BY task_name ASC")
    tasks = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("assign_task.html", students=students, tasks=tasks)


@app.route("/student_tasks")
def student_tasks():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    
    connection = get_database_cannection()
    cursor = connection.cursor(dictionary=True)

    # SQL query to fetch assignment records along with student and task details
    query = """SELECT a.student_task_id, a.student_id, s.first_name, s.last_name, a.submission_date,a.task_id, t.task_name, a.submission_status, a.marks_obtained, a.remarks,t.maximum_marks FROM student_tasks a JOIN students s ON a.student_id = s.student_id JOIN tasks t ON a.task_id = t.task_id ORDER BY a.student_task_id DESC """

    cursor.execute(query)
    assignments = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("student_tasks.html", tasks=assignments)

#Attendance Summary

@app.route("/attendance_summary")
def attendance_summary():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    
    connection = get_database_cannection()
    cursor = connection.cursor(dictionary=True)
    query = """SELECT attendance_date,count(attendance_id) as total_records,sum(CASE WHEN attendance_status = 'Present' THEN 1 ELSE 0 END) as present_count,sum(CASE WHEN attendance_status = 'Absent' THEN 1 ELSE 0 END) as absent_count,sum(CASE WHEN attendance_status = 'Leave' THEN 1 ELSE 0 END) as leave_count FROM attendance GROUP BY attendance_date ORDER BY attendance_date DESC """
    # SQL query to fetch assignment records along with student and task details
    """query = "SELECT 
                    attendance_id, 
                    COUNT(attendance_id) AS total_records,
                    SUM(CASE WHEN attendance_status = 'Present' THEN 1 ELSE 0 END )
                    AS total_present,
                    SUM(CASE WHEN attendance_status = 'Absent' THEN 1 ELSE 0 END )
                    AS total_absent,
                    SUM(CASE WHEN attendance_status = 'Leave' THEN 1 ELSE 0 END )
                    AS total_leave

                FROM attendance

                GROUP BY attendance_date

                ORDER BY attendance_date DESC

     
             """

    cursor.execute(query)
    attendance_summary_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("attendance_summary.html", attendance_summary_records=attendance_summary_records)


# Performance Report page

@app.route("/student_performance")
def student_performance():

# Check user login
    if 'user_id' not in session:
         return redirect('/login')
    
    connection = get_database_cannection()
    cursor = connection.cursor(dictionary=True)

    # SQL query to fetch student performance records
    query = """SELECT s.student_id, s.first_name, s.last_name, s.course_name, COUNT(st.student_task_id) AS total_tasks, SUM(st.marks_obtained) AS total_marks, AVG(st.marks_obtained) AS average_marks, SUM(CASE WHEN st.submission_status = 'Submitted' THEN 1 ELSE 0 END) AS submitted_tasks FROM students s LEFT JOIN student_tasks st ON s.student_id = st.student_id GROUP BY s.student_id,s.first_name,s.last_name,s.course_name ORDER BY total_marks DESC"""

    cursor.execute(query)
    students = cursor.fetchall()
    cursor.close()
    connection.close()

    return render_template("performance_report.html", students=students)

if __name__ == '__main__':
    app.run(debug=True)