from flask import Flask, request, jsonify, render_template
from models import Trainer, Subject

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/trainer-page")
def page_trainers():
    return render_template("trainers.html")

@app.route("/subject-page")
def page_subjects():
    return render_template("subjects.html")

# -------------------- TRAINER API --------------------

@app.route("/trainer", methods=["POST"])
def add_trainer():
    data = request.json
    Trainer.add(data["name"], data["subject"], data["experience"])
    return jsonify({"message": "Trainer added successfully"})

@app.route("/trainer", methods=["GET"])
def get_trainers():
    trainers = Trainer.get_all()
    return jsonify([dict(t) for t in trainers])

@app.route("/trainer/delete/<int:id>", methods=["POST"])
def delete_trainer(id):
    Trainer.delete(id)
    return jsonify({"message": "Trainer deleted successfully"})


@app.route("/trainer/<int:id>", methods=["GET"])
def get_trainer_by_id(id):
    trainer = Trainer.get(id)
    return jsonify(dict(trainer))

@app.route("/trainer/<subject>/topic", methods=["GET"])
def trainer_by_subject(subject):
    trainers = Trainer.get_by_subject(subject)
    return jsonify([dict(t) for t in trainers])

# -------------------- SUBJECT API --------------------

@app.route("/subject", methods=["POST"])
def add_subject():
    data = request.json
    Subject.add(data["name"], data["description"])
    return jsonify({"message": "Subject added"})

@app.route("/subject", methods=["GET"])
def get_subjects():
    subjects = Subject.get_all()
    return jsonify([dict(s) for s in subjects])

@app.route("/subject/<int:id>", methods=["GET"])
def subject_with_trainers(id):
    subject = Subject.get(id)
    trainers = Trainer.get_by_subject(subject["name"])
    return jsonify({
        "subject": dict(subject),
        "trainers": [dict(t) for t in trainers]
    })

if __name__ == "__main__":
    app.run(debug=True)
