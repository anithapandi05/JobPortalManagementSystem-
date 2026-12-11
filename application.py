from database import get_connection

def apply_job(user_id, job_id):
    db = get_connection()
    cur = db.cursor()
    cur.execute("INSERT INTO applications (user_id, job_id) VALUES (%s,%s)", (user_id, job_id))
    db.commit()
    print("Apply pannita! Status: Applied")

def view_applications():
    db = get_connection()
    cur = db.cursor()
    cur.execute("""SELECT users.name, jobs.title, applications.status 
                   FROM applications 
                   JOIN users ON applications.user_id = users.user_id
                   JOIN jobs ON applications.job_id = jobs.job_id""")
    for r in cur.fetchall():
        print(f"{r[0]} -> {r[1]} | Status: {r[2]}")