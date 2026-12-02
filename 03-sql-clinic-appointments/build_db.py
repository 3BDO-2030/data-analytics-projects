"""SYNTHETIC clinic data in SQLite (seed 11). Patients are anonymous ids; nothing real."""
import sqlite3, numpy as np, pandas as pd, os
rng=np.random.default_rng(11)
if os.path.exists('clinic.db'): os.remove('clinic.db')
con=sqlite3.connect('clinic.db')
con.executescript("""
CREATE TABLE departments(dept_id INTEGER PRIMARY KEY, dept_name TEXT);
CREATE TABLE doctors(doctor_id INTEGER PRIMARY KEY, dept_id INTEGER REFERENCES departments, doctor_name TEXT);
CREATE TABLE patients(patient_id TEXT PRIMARY KEY, age_group TEXT, gender TEXT);
CREATE TABLE appointments(appt_id INTEGER PRIMARY KEY, patient_id TEXT REFERENCES patients, doctor_id INTEGER REFERENCES doctors, appt_date TEXT, status TEXT, wait_minutes INTEGER, fee REAL);
""")
depts=['General Medicine','Pediatrics','Dermatology','Orthopedics','Cardiology']
con.executemany('INSERT INTO departments VALUES(?,?)',list(enumerate(depts,1)))
docs=[(i+1,(i%5)+1,f'Doctor {chr(65+i)}') for i in range(10)]
con.executemany('INSERT INTO doctors VALUES(?,?,?)',docs)
ages=['0-12','13-17','18-35','36-55','56+']
pats=[(f'P{i:04d}',rng.choice(ages,p=[.2,.08,.3,.25,.17]),rng.choice(['F','M'])) for i in range(900)]
con.executemany('INSERT INTO patients VALUES(?,?,?)',pats)
base={1:150,2:180,3:200,4:260,5:300}
rows=[]
for a in range(1,4501):
    p=pats[int(rng.integers(0,900))]; d=docs[int(rng.integers(0,10))]
    date=pd.Timestamp('2025-01-01')+pd.Timedelta(days=int(rng.integers(0,365)))
    if date.dayofweek==4: date+=pd.Timedelta(days=1)
    st=rng.choice(['Completed','No-show','Cancelled'],p=[.78,.13,.09])
    wait=int(max(0,rng.normal(22+3*(d[0]%4),8))) if st=='Completed' else None
    fee=float(base[d[1]]) if st=='Completed' else 0.0
    rows.append((a,p[0],d[0],date.strftime('%Y-%m-%d'),st,wait,fee))
con.executemany('INSERT INTO appointments VALUES(?,?,?,?,?,?,?)',rows); con.commit()
