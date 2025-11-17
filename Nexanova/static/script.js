function addTrainer() {
    fetch("/trainer", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            name: document.getElementById("name").value,
            subject: document.getElementById("subject").value,
            experience: document.getElementById("exp").value
        })
    }).then(r => r.json()).then(alert);
}
function loadTrainers() {
    fetch("/trainer")
        .then(r => r.json())
        .then(data => {
            let html = "<table border='1' cellpadding='10'>";
            html += "<tr><th>ID</th><th>Name</th><th>Subject</th><th>Experience</th><th>Action</th></tr>";

            data.forEach(t => {
                html += `
                    <tr>
                        <td>${t.id}</td>
                        <td>${t.name}</td>
                        <td>${t.subject}</td>
                        <td>${t.experience}</td>
                        <td>
                            <button onclick="deleteTrainer(${t.id})">Delete</button>
                        </td>
                    </tr>
                `;
            });

            html += "</table>";
            document.getElementById("trainerList").innerHTML = html;
        });
}

function addSubject() {
    fetch("/subject", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            name: document.getElementById("sname").value,
            description: document.getElementById("sdesc").value
        })
    }).then(r => r.json()).then(alert);
}

function loadSubjects() {
    fetch("/subject")
        .then(r => r.json())
        .then(data => {
            document.getElementById("subjectList").innerHTML =
                JSON.stringify(data, null, 2);
        });
}
function deleteTrainer(id) {
    if (!confirm("Are you sure?")) return;

    fetch(`/trainer/delete/${id}`, {
        method: "POST"
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);
        location.reload();
    });
}
