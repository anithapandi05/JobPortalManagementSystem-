from database import create_tables
from candidate import register_candidate, view_all_candidates
from employer import register_employer, add_company
from job import post_job, view_jobs, delete_job
from application import apply_job, view_applications

create_tables()

while True:
    print("\n===== JOB PORTAL MANAGEMENT SYSTEM =====")
    print("1. Candidate Register")
    print("2. Employer Register + Company Add")
    print("3. Post Job")
    print("4. View All Jobs")
    print("5. Apply for Job")
    print("6. View Applications")
    print("7. Delete Job")
    print("8. View Candidates")
    print("9. Exit")
    ch = input("Choice kudu: ")

    if ch == "1":
        register_candidate(input("Name: "), input("Email: "), input("Password: "), input("City: "))
    elif ch == "2":
        eid = register_employer(input("Name: "), input("Email: "), input("Password: "))
        add_company(input("Company Name: "), input("Location: "), eid)
    elif ch == "3":
        post_job(input("Job Title: "), input("Salary: "), input("Location: "), input("Company ID: "))
    elif ch == "4":
        view_jobs()
    elif ch == "5":
        apply_job(input("Your User ID: "), input("Job ID: "))
    elif ch == "6":
        view_applications()
    elif ch == "7":
        delete_job(input("Job ID to Delete: "))
    elif ch == "8":
        view_all_candidates()
    elif ch == "9":
        print("Bye! Project Mudinjiduchu!")
        break
    else:
        print("Wrong choice!")