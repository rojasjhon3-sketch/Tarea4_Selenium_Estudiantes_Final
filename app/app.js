(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const STORAGE_KEY = "edugestion_students_v1";
  const SESSION_KEY = "edugestion_session_v1";
  const DEMO_EMAIL = "admin@edugestion.test";
  const DEMO_PASSWORD = "Admin123!";
  let students = loadStudents();

  function loadStudents() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved !== null) return JSON.parse(saved);
    } catch (e) { console.error("No se pudieron leer los registros", e); }
    const initial = [
      {id:"s-1001",code:"2025-0001",name:"Ana Martínez",email:"ana.martinez@test.com",career:"Desarrollo de Software",status:"Activo"},
      {id:"s-1002",code:"2025-0002",name:"Carlos Pérez",email:"carlos.perez@test.com",career:"Redes de Información",status:"Activo"},
      {id:"s-1003",code:"2025-0003",name:"Laura Gómez",email:"laura.gomez@test.com",career:"Seguridad Informática",status:"Inactivo"}
    ];
    localStorage.setItem(STORAGE_KEY, JSON.stringify(initial));
    return initial;
  }
  function persist() { localStorage.setItem(STORAGE_KEY, JSON.stringify(students)); }
  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  }
  function showToast(message) {
    const toast = $("toast"); toast.textContent = message; toast.classList.add("show");
    window.setTimeout(() => toast.classList.remove("show"), 2400);
  }
  function showDashboard() {
    $("login-view").hidden = true; $("dashboard-view").hidden = false; $("session-area").hidden = false;
    $("user-label").textContent = DEMO_EMAIL; renderStudents();
  }
  function showLogin() {
    $("login-view").hidden = false; $("dashboard-view").hidden = true; $("session-area").hidden = true;
  }
  function renderStudents() {
    const query = $("search-input").value.trim().toLowerCase();
    const filtered = students.filter(s => [s.code,s.name,s.email,s.career].some(v => v.toLowerCase().includes(query)));
    $("student-table-body").innerHTML = filtered.map(s => `<tr data-student-id="${escapeHtml(s.id)}">
      <td>${escapeHtml(s.code)}</td><td>${escapeHtml(s.name)}</td><td>${escapeHtml(s.email)}</td>
      <td>${escapeHtml(s.career)}</td><td><span class="status ${s.status === "Inactivo" ? "inactive" : ""}">${escapeHtml(s.status)}</span></td>
      <td><button class="action-btn edit-btn" data-action="edit" data-id="${escapeHtml(s.id)}">Editar</button><button class="action-btn delete" data-action="delete" data-id="${escapeHtml(s.id)}">Eliminar</button></td>
    </tr>`).join("");
    $("empty-state").hidden = filtered.length !== 0;
    $("total-count").textContent = String(students.length);
    $("active-count").textContent = String(students.filter(s => s.status === "Activo").length);
    $("career-count").textContent = String(new Set(students.map(s => s.career)).size);
  }
  function openModal(student = null) {
    $("student-form").reset(); $("student-error").textContent = "";
    $("student-id").value = student ? student.id : "";
    $("modal-title").textContent = student ? "Editar estudiante" : "Nuevo estudiante";
    $("student-code").value = student ? student.code : "";
    $("student-name").value = student ? student.name : "";
    $("student-email").value = student ? student.email : "";
    $("student-career").value = student ? student.career : "";
    $("student-status").value = student ? student.status : "Activo";
    $("student-modal").hidden = false; $("student-code").focus();
  }
  function closeModal() { $("student-modal").hidden = true; }
  function validateStudent(data) {
    if (!data.code || !data.name.trim() || !data.email.trim() || !data.career) return "Completa todos los campos obligatorios.";
    if (data.code.length < 4 || data.code.length > 12) return "La matrícula debe tener entre 4 y 12 caracteres.";
    if (!/^[A-Za-z0-9-]+$/.test(data.code)) return "La matrícula solo puede contener letras, números y guiones.";
    if (data.name.trim().length < 3 || data.name.trim().length > 60) return "El nombre debe tener entre 3 y 60 caracteres.";
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) return "Introduce un correo electrónico válido.";
    if (data.email.length > 100) return "El correo no puede superar los 100 caracteres.";
    const duplicateCode = students.some(s => s.code.toLowerCase() === data.code.toLowerCase() && s.id !== data.id);
    if (duplicateCode) return "Ya existe un estudiante con esa matrícula.";
    const duplicateEmail = students.some(s => s.email.toLowerCase() === data.email.toLowerCase() && s.id !== data.id);
    if (duplicateEmail) return "Ya existe un estudiante con ese correo electrónico.";
    return "";
  }

  $("login-form").addEventListener("submit", event => {
    event.preventDefault();
    const email = $("login-email").value.trim().toLowerCase();
    const password = $("login-password").value;
    if (!email || !password) { $("login-error").textContent = "Completa el correo y la contraseña."; return; }
    if (email !== DEMO_EMAIL || password !== DEMO_PASSWORD) { $("login-error").textContent = "Credenciales incorrectas. Verifica tus datos."; return; }
    sessionStorage.setItem(SESSION_KEY, "authenticated"); $("login-error").textContent = ""; showDashboard();
  });
  $("logout-btn").addEventListener("click", () => { sessionStorage.removeItem(SESSION_KEY); showLogin(); });
  $("new-student-btn").addEventListener("click", () => openModal());
  $("close-modal").addEventListener("click", closeModal);
  $("cancel-form").addEventListener("click", closeModal);
  $("search-input").addEventListener("input", renderStudents);
  $("student-form").addEventListener("submit", event => {
    event.preventDefault();
    const id = $("student-id").value;
    const data = {id: id || `s-${Date.now()}`, code:$("student-code").value.trim(), name:$("student-name").value.trim(),
      email:$("student-email").value.trim(), career:$("student-career").value, status:$("student-status").value};
    const error = validateStudent(data);
    if (error) { $("student-error").textContent = error; return; }
    if (id) { students = students.map(s => s.id === id ? data : s); showToast("Estudiante actualizado correctamente."); }
    else { students.push(data); showToast("Estudiante registrado correctamente."); }
    persist(); renderStudents(); closeModal();
  });
  $("student-table-body").addEventListener("click", event => {
    const button = event.target.closest("button[data-action]"); if (!button) return;
    const student = students.find(s => s.id === button.dataset.id); if (!student) return;
    if (button.dataset.action === "edit") openModal(student);
    if (button.dataset.action === "delete" && window.confirm(`¿Seguro que deseas eliminar a ${student.name}?`)) {
      students = students.filter(s => s.id !== student.id); persist(); renderStudents(); showToast("Estudiante eliminado correctamente.");
    }
  });
  if (sessionStorage.getItem(SESSION_KEY) === "authenticated") showDashboard(); else showLogin();
})();