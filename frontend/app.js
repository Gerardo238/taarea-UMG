const API_URL = "http://localhost:5000/estudiantes";

async function listarEstudiantes() {
    const res = await fetch(API_URL);
    const data = await res.json();
    const tabla = document.getElementById("tablaBody");
    tabla.innerHTML = "";
    data.forEach(est => {
        tabla.innerHTML += `
        <tr>
            <td>${est.ID}</td>
            <td>${est.Nombre}</td>
            <td>${est.Apellidos}</td>
            <td>${est.Edad}</td>
            <td>${est.Carrera}</td>
            <td>${est.Carnet}</td>
            <td>${est.Universidad}</td>
            <td>
                <button onclick="editarEstudiante(${est.ID})">Editar</button>
                <button onclick="eliminarEstudiante(${est.ID})">Eliminar</button>
            </td>
        </tr>`;
    });
}

document.getElementById("formEstudiante").addEventListener("submit", async e => {
    e.preventDefault();
    const id = document.getElementById("id").value;
    const est = {
        ID: parseInt(id),
        Nombre: document.getElementById("nombre").value,
        Apellidos: document.getElementById("apellidos").value,
        Edad: parseInt(document.getElementById("edad").value),
        Carrera: document.getElementById("carrera").value,
        Carnet: document.getElementById("carnet").value,
        Universidad: document.getElementById("universidad").value
    };

    const existe = await fetch(`${API_URL}/${id}`);
    if (existe.ok) {
        await fetch(`${API_URL}/${id}`, { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify(est) });
    } else {
        await fetch(API_URL, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(est) });
    }
    listarEstudiantes();
    e.target.reset();
});

async function editarEstudiante(id) {
    const res = await fetch(`${API_URL}/${id}`);
    const est = await res.json();
    document.getElementById("id").value = est.ID;
    document.getElementById("nombre").value = est.Nombre;
    document.getElementById("apellidos").value = est.Apellidos;
    document.getElementById("edad").value = est.Edad;
    document.getElementById("carrera").value = est.Carrera;
    document.getElementById("carnet").value = est.Carnet;
    document.getElementById("universidad").value = est.Universidad;
}

async function eliminarEstudiante(id) {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    listarEstudiantes();
}

listarEstudiantes();