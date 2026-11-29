create database student_task_manager;

use student_task_manager;

create table students 
(
student_id int primary key auto_increment,
first_name varchar(100),
last_name varchar(100),
gender varchar(20),
mobile_number varchar(50),
email varchar(50),
course_name varchar(100),
admission_date date
);

insert into students
(
	first_name,
    last_name,
    gender,
    mobile_number,
    email,
    course_name,
    admission_date
)
value
(
	'Rahul',
    'patil',
    'mail',
    '9874563210',
    'rahul@gmail',
    'python',
    curdate()
);

insert into students
(
	first_name,
    last_name,
    gender,
    mobile_number,
    email,
    course_name,
    admission_date
)
value
(
	'akshara',
    'harer',
    'female',
    '987459876',
    'harer10@gmail',
    'java',
    curdate()
),
(
	'raj',
    'patil',
    'male',
    '9874563210',
    'raj10@gmail',
    'cpp',
    curdate()
);
select * from students;
update students set gender = "male" where student_id in (1,2,4);

CREATE TABLE attendance
(
	attendance_id INT PRIMARY KEY AUTO_INCREMENT,
	student_id INT,
    attendance_date DATE,
    attendance_status VARCHAR(20),
    remarks TEXT,
    FOREIGN KEY (student_id)
    REFERENCES students(student_id)
);
create table tasks
(
	task_id int auto_increment primary key,
    task_name varchar(100) not null,
    due_date date,
    maximum_marks int not null default 100,
    task_description text
);

show tables;

drop table tasks;


CREATE TABLE student_tasks(student_task_id INT PRIMARY KEY AUTO_INCREMENT,student_id INT,task_id INT,marks_obtained INT,submission_date DATE,submission_status VARCHAR(50),remarks text,FOREIGN KEY (student_id)REFERENCES students(student_id),FOREIGN KEY (task_id)REFERENCES tasks(task_id));

create table users(user_id int primary key auto_increment,username varchar(100),password varchar(100),full_name varchar(200));
drop table userse;

insert into users(username,password,full_name) values('Kartik__09_h','1234567.8','kartik harer');