from database import get_connection

def register_employer(name, email, password):
    db = get_connection()
    cur = db.cursor()
    cur.execute("INSERT INTO users (name, email, password, role) VALUES (%s,%s,%s,'Employer')", (name, email, password))
    db.commit()
    print("Employer Register aayiduchu! ID:", cur.lastrowid)
    return cur.lastrowid

def add_company(company_name, location, employer_id):
    db = get_connection()
    cur = db.cursor()
    cur.execute("INSERT INTO companies (company_name, location, employer_id) VALUES (%s,%s,%s)", (company_name, location, employer_id))
    db.commit()
    print("Company Add aayiduchu!")