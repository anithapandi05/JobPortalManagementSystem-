from database import get_connection

def register_candidate(name, email, password, city):
    db = get_connection()
    cur = db.cursor()
    cur.execute("INSERT INTO users (name, email, password, role, city) VALUES (%s,%s,%s,'Seeker',%s)", (name, email, password, city))
    db.commit()
    print("Candidate Register aayiduchu!")

def view_all_candidates():
    db = get_connection()
    cur = db.cursor()
    cur.execute("SELECT * FROM users WHERE role='Seeker'")
    for row in cur.fetchall():
        print(row)