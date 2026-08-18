import sqlite3


def connect():
    conn = sqlite3.connect("patients.db")
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS patient (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age TEXT,
        pregnant TEXT,
        vaccine TEXT,
        gender TEXT
    )
    """)

    cur.execute("PRAGMA table_info(patient)")
    columns = [row[1] for row in cur.fetchall()]
    if "gender" not in columns:
        cur.execute("ALTER TABLE patient ADD COLUMN gender TEXT")

    cur.execute("UPDATE patient SET gender='Female' WHERE gender IS NULL OR gender = ''")
    cur.execute("DELETE FROM patient WHERE LOWER(COALESCE(gender, '')) != 'female'")
    conn.commit()
    conn.close()


def insert(name, age, pregnant, vaccine, gender="Female"):
    if str(gender).strip().lower() != "female":
        raise ValueError("Only female records are allowed.")

    conn = sqlite3.connect("patients.db")
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO patient VALUES (NULL, ?, ?, ?, ?, ?)",
        (name, age, pregnant, vaccine, "Female")
    )
    conn.commit()
    conn.close()


def view():
    conn = sqlite3.connect("patients.db")
    cur = conn.cursor()
    cur.execute("""
        SELECT *
        FROM patient
        WHERE LOWER(COALESCE(gender, 'female')) = 'female'
        ORDER BY name, id
    """)
    rows = cur.fetchall()
    conn.close()

    grouped = {}
    for patient_id, name, age, pregnant, vaccine, gender in rows:
        key = (str(name).strip().lower(), str(age).strip(), str(pregnant).strip())
        if key not in grouped:
            grouped[key] = [patient_id, name, age, pregnant, [vaccine]]
        else:
            if vaccine not in grouped[key][4]:
                grouped[key][4].append(vaccine)

    return [
        (patient_id, name, age, pregnant, ", ".join(vaccines))
        for patient_id, name, age, pregnant, vaccines in grouped.values()
    ]


def delete(patient_id):
    conn = sqlite3.connect("patients.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM patient WHERE id=?", (patient_id,))
    conn.commit()
    conn.close()


def update(patient_id, name, age, pregnant, vaccine, gender="Female"):
    if str(gender).strip().lower() != "female":
        raise ValueError("Only female records are allowed.")

    conn = sqlite3.connect("patients.db")
    cur = conn.cursor()
    cur.execute(
        "UPDATE patient SET name=?, age=?, pregnant=?, vaccine=?, gender=? WHERE id=?",
        (name, age, pregnant, vaccine, "Female", patient_id)
    )
    conn.commit()
    conn.close()