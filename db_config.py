import mysql.connector

# Functoin for Database connection
def get_database_cannection():

    #Database Connection Details
    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "7o5cQ1Vuk8csqLP.root",
        password ="raBvlHtrN9nGFPbN",
        database = "student_task_manager",
        port=4000

    )

    return connection