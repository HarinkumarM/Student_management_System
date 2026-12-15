
const studentForm = document.getElementById("studentForm");
const studentList = document.getElementById("studentList");

const API_URL = "http://127.0.0.1:5000/api/students";

// Display all students
async function loadStudents() {

    const response = await fetch(API_URL);
    const students = await response.json();

    studentList.innerHTML = "";

    students.forEach(student => {

        const row = document.createElement("tr");

        [student.id, student.name, student.email, student.department]
            .forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

        const actionCell = document.createElement("td");

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";

        deleteButton.addEventListener("click", () => {
            deleteStudent(student.id);
        });

        actionCell.appendChild(deleteButton);
        row.appendChild(actionCell);

        studentList.appendChild(row);
    });
}


// Add student
studentForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const student = {
        id: Number(document.getElementById("studentId").value),
        name: document.getElementById("studentName").value.trim(),
        email: document.getElementById("email").value.trim(),
        department: document.getElementById("department").value.trim()
    };

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(student)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Unable to add student");
        }

        alert(result.message);
        studentForm.reset();
        loadStudents();

    } catch (error) {
        alert(error.message);
    }

});


// Delete student
async function deleteStudent(id) {

    if (!confirm("Are you sure you want to delete this student?")) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: "DELETE"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message);
        }

        alert(result.message);
        loadStudents();

    } catch (error) {
        alert(error.message);
    }
}


// Load records when webpage opens
loadStudents();
