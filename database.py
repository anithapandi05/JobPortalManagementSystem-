import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_mysql_password",
        database="job_portal"
    )

def create_tables():
    db = get_connection()
    cursor = db.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS job_portal")
    cursor.execute("USE job_portal")

    cursor.execute("""CREATE TABLE IF NOT EXISTS users (
        user_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100), email VARCHAR(100) UNIQUE,
        password VARCHAR(100), role VARCHAR(20), city VARCHAR(50))""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS companies (
        company_id INT AUTO_INCREMENT PRIMARY KEY,
        company_name VARCHAR(100), location VARCHAR(100),
        employer_id INT, FOREIGN KEY (employer_id) REFERENCES users(user_id))""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS jobs (
        job_id INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(100), salary DECIMAL(10,2),
        location VARCHAR(100), company_id INT,
        FOREIGN KEY (company_id) REFERENCES companies(company_id))""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS applications (
        application_id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT, job_id INT, status VARCHAR(20) DEFAULT 'Applied',
        FOREIGN KEY (user_id) REFERENCES users(user_id),
        FOREIGN KEY (job_id) REFERENCES jobs(job_id))""")

    db.commit()
    print("Database & Tables Ready!")