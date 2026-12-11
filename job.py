from database import get_connection

def post_job(title, salary, location, company_id):
    db = get_connection()
    cur = db.cursor()
    cur.execute("INSERT INTO jobs (title, salary, location, company_id) VALUES (%s,%s,%s,%s)", (title, salary, location, company_id))
    db.commit()
    print("Job Post aayiduchu!")

def view_jobs():
    db = get_connection()
    cur = db.cursor()
    cur.execute("SELECT jobs.job_id, jobs.title, jobs.salary, jobs.location, companies.company_name FROM jobs JOIN companies ON jobs.company_id = companies.company_id")
    rows = cur.fetchall()
    if not rows:
        print("Jobs illa!")
    for r in rows:
        print(f"ID:{r[0]} | {r[1]} | Rs.{r[2]} | {r[3]} | {r[4]}")
    return rows

def delete_job(job_id):
    db = get_connection()
    cur = db.cursor()
    cur.execute("DELETE FROM jobs WHERE job_id=%s", (job_id,))
    db.commit()
    print("Job Delete aayiduchu!")