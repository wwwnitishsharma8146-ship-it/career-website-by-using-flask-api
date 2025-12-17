from sqlalchemy import create_engine, text

db_connection_string = ('mysql+pymysql://3uPkZvJKhbyf1LD.root:mOlKg1vYXnZ2aJsO@gateway01.ap-southeast-1.prod.aws.tidbcloud.com/test?charset=utf8mb4')

engine = create_engine(db_connection_string, connect_args={"ssl":
                                                          {
                                                              "ssl_ca": r"C:\Users\hp\OneDrive\Desktop\isrgrootx1.pem"
                                                          }})

def load_jobs_from_db():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM jobs1"))
        jobs = []
        for row in result.all():
            jobs.append(row._asdict())
        return jobs

def load_job_from_db(job_id):
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM jobs1 WHERE id = :job_id"), {"job_id": job_id})
        row = result.fetchone()
        if row:
            return row._asdict()
        return None
def add_application_to_db(job_id, data):
        with engine.connect() as conn:
            querry =text("insert into applications(job_id,full_name,email,linkedlin_url,education,work_experience,resume_url)values(:job_id,:full_name,:email,:linkedin_url,:education,:experience,:resume_url)")
            conn.execute(querry,job_id=job_id,
                         full_name= data['full_name'],
                         email=data['email'],
                         linkedin_url=data['linkedin'],
                         education=data['education'],
                         work_experience=data['work_experience'],
                         resume_url=data['resume_url'])