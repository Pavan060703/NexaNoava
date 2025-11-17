from database import get_db

class Trainer:
    @staticmethod
    def add(name, subject, experience):
        db = get_db()
        db.execute("INSERT INTO trainer(name,subject,experience) VALUES (?,?,?)",
                   (name, subject, experience))
        db.commit()

    @staticmethod
    def get_all():
        db = get_db()
        return db.execute("SELECT * FROM trainer").fetchall()

    @staticmethod
    def get(id):
        db = get_db()
        return db.execute("SELECT * FROM trainer WHERE id=?", (id,)).fetchone()

    @staticmethod
    def delete(id):
        conn = sqlite3.connect("data.db")
        cur = conn.cursor()

        print("Executing SQL delete for id:", id)  # DEBUG

        cur.execute("DELETE FROM trainers WHERE id = ?", (id,))
        conn.commit()
        conn.close()


    @staticmethod
    def get_by_subject(subject):
        db = get_db()
        return db.execute("SELECT * FROM trainer WHERE subject=?", (subject,)).fetchall()


class Subject:
    @staticmethod
    def add(name, description):
        db = get_db()
        db.execute("INSERT INTO subject(name,description) VALUES (?,?)",
                   (name, description))
        db.commit()

    @staticmethod
    def get_all():
        db = get_db()
        return db.execute("SELECT * FROM subject").fetchall()

    @staticmethod
    def get(id):
        db = get_db()
        return db.execute("SELECT * FROM subject WHERE id=?", (id,)).fetchone()
