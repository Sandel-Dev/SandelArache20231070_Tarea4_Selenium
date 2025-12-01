const STORAGE_KEYS = {
  USERS: "users",
  LOGGED_USER: "loggedUser",
};

function getUsersFromStorage() {
  const raw = localStorage.getItem(STORAGE_KEYS.USERS);
  if (!raw) return [];
  try {
    return JSON.parse(raw);
  } catch {
    return [];
  }
}

function saveUsersToStorage(users) {
  localStorage.setItem(STORAGE_KEYS.USERS, JSON.stringify(users));
}

function findUser(username) {
  const users = getUsersFromStorage();
  return users.find((u) => u.username === username);
}

function setLoggedUser(username) {
  if (username) {
    localStorage.setItem(STORAGE_KEYS.LOGGED_USER, username);
  } else {
    localStorage.removeItem(STORAGE_KEYS.LOGGED_USER);
  }
}

function getLoggedUser() {
  return localStorage.getItem(STORAGE_KEYS.LOGGED_USER);
}

function getTasksKey(username) {
  return `tasks_${username}`;
}

function getNextIdKey(username) {
  return `nextTaskId_${username}`;
}

function getTasksForUser(username) {
  const key = getTasksKey(username);
  const raw = localStorage.getItem(key);
  if (!raw) return [];
  try {
    return JSON.parse(raw);
  } catch {
    return [];
  }
}

function saveTasksForUser(username, tasks) {
  const key = getTasksKey(username);
  localStorage.setItem(key, JSON.stringify(tasks));
}

function getNextIdForUser(username) {
  const key = getNextIdKey(username);
  const current = Number(localStorage.getItem(key) || "1");
  localStorage.setItem(key, String(current + 1));
  return current;
}

function initLoginPage() {
  const loginForm = document.getElementById("loginForm");
  const registerForm = document.getElementById("registerForm");
  const loginError = document.getElementById("loginError");
  const registerError = document.getElementById("registerError");

  const registerModal = document.getElementById("registerModal");
  const btnOpenRegister = document.getElementById("openRegister");
  const btnCloseRegister = document.getElementById("closeRegister");
  const btnCancelRegister = document.getElementById("cancelRegister");

  if (btnOpenRegister && registerModal) {
    btnOpenRegister.addEventListener("click", () => {
      registerModal.classList.remove("hidden");
    });
  }

  if (btnCloseRegister && registerModal) {
    btnCloseRegister.addEventListener("click", () => {
      registerModal.classList.add("hidden");
    });
  }

  if (btnCancelRegister && registerModal) {
    btnCancelRegister.addEventListener("click", () => {
      registerModal.classList.add("hidden");
    });
  }

  // Cerrar modal haciendo clic fuera del contenido
  if (registerModal) {
    registerModal.addEventListener("click", (e) => {
      if (e.target === registerModal) {
        registerModal.classList.add("hidden");
      }
    })
  }
  // ====

  if (loginForm) {
    loginForm.addEventListener("submit", (event) => {
      event.preventDefault();
      loginError.textContent = "";

      const username = document.getElementById("username").value.trim();
      const password = document.getElementById("password").value.trim();

      if (!username || !password) {
        loginError.textContent = "Debe ingresar usuario y contraseña.";
        return;
      }

      const user = findUser(username);
      if (!user || user.password !== password) {
        loginError.textContent = "Usuario o contraseña incorrectos.";
        return;
      }

      setLoggedUser(username);
      window.location.href = "tasks.html";
    });
  }

  if (registerForm) {
    registerForm.addEventListener("submit", (event) => {
      event.preventDefault();
      registerError.textContent = "";

      const newUsername = document.getElementById("newUsername").value.trim();
      const newPassword = document.getElementById("newPassword").value.trim();
      const newPasswordConfirm = document
        .getElementById("newPasswordConfirm")
        .value.trim();

      if (!newUsername || !newPassword || !newPasswordConfirm) {
        registerError.textContent = "Todos los campos son obligatorios.";
        return;
      }

      if (newPassword.length < 4) {
        registerError.textContent =
          "La contraseña debe tener al menos 4 caracteres.";
        return;
      }

      if (newPassword !== newPasswordConfirm) {
        registerError.textContent = "Las contraseñas no coinciden.";
        return;
      }

      if (findUser(newUsername)) {
        registerError.textContent = "Ese usuario ya existe.";
        return;
      }

      const users = getUsersFromStorage();
      users.push({ username: newUsername, password: newPassword });
      saveUsersToStorage(users);

      setLoggedUser(newUsername);
      window.location.href = "tasks.html";
    });
  }
}

function initTasksPage() {
  const tasksPage = document.getElementById("tasksPage");
  if (!tasksPage) return;

  const currentUser = getLoggedUser();
  if (!currentUser) {
    window.location.href = "login.html";
    return;
  }

  const btnLogout = document.getElementById("btnLogout");
  const btnAddTask = document.getElementById("btnAddTask");
  const btnCancelEdit = document.getElementById("btnCancelEdit");
  const taskFormSection = document.getElementById("taskFormSection");
  const taskForm = document.getElementById("taskForm");
  const formError = document.getElementById("formError");
  const taskTableBody = document.getElementById("taskTableBody");
  const emptyMessage = document.getElementById("emptyMessage");
  const taskFilter = document.getElementById("taskFilter");
  const btnFilter = document.getElementById("btnFilter");
  const btnClearFilter = document.getElementById("btnClearFilter");

  function getTasks(filterText) {
    const tasks = getTasksForUser(currentUser);
    if (!filterText) return tasks;
    const text = filterText.toLowerCase();
    return tasks.filter((t) => t.name.toLowerCase().includes(text));
  }

  function renderTasks(filterText) {
    const tasks = getTasks(filterText);
    taskTableBody.innerHTML = "";

    if (tasks.length === 0) {
      emptyMessage.classList.remove("hidden");
      return;
    }

    emptyMessage.classList.add("hidden");

    for (const task of tasks) {
      const tr = document.createElement("tr");

      const tdId = document.createElement("td");
      tdId.textContent = task.id;

      const tdName = document.createElement("td");
      tdName.textContent = task.name;

      const tdDesc = document.createElement("td");
      tdDesc.textContent = task.description;

      const tdActions = document.createElement("td");

      const btnEdit = document.createElement("button");
      btnEdit.textContent = "Editar";
      btnEdit.classList.add("btn-secondary", "btn-edit");
      btnEdit.dataset.id = task.id;

      const btnDelete = document.createElement("button");
      btnDelete.textContent = "Eliminar";
      btnDelete.classList.add("btn-delete");
      btnDelete.dataset.id = task.id;

      tdActions.appendChild(btnEdit);
      tdActions.appendChild(btnDelete);

      tr.appendChild(tdId);
      tr.appendChild(tdName);
      tr.appendChild(tdDesc);
      tr.appendChild(tdActions);

      taskTableBody.appendChild(tr);
    }
  }

  function clearTaskForm() {
    document.getElementById("taskId").value = "";
    document.getElementById("taskName").value = "";
    document.getElementById("taskDescription").value = "";
    formError.textContent = "";
    const title = document.getElementById("taskFormTitle");
    if (title) title.textContent = "Crear tarea";
  }

  function startEditTask(id) {
    const tasks = getTasksForUser(currentUser);
    const task = tasks.find((t) => t.id === id);
    if (!task) return;

    document.getElementById("taskId").value = task.id;
    document.getElementById("taskName").value = task.name;
    document.getElementById("taskDescription").value = task.description;

    const title = document.getElementById("taskFormTitle");
    if (title) title.textContent = "Editar tarea";

    formError.textContent = "";
    taskFormSection.classList.remove("hidden");
  }

  function deleteTask(id, filterText) {
    const confirmDelete = window.confirm(
      "¿Seguro que deseas eliminar esta tarea?"
    );
    if (!confirmDelete) return;

    let tasks = getTasksForUser(currentUser);
    tasks = tasks.filter((t) => t.id !== id);
    saveTasksForUser(currentUser, tasks);
    renderTasks(filterText);
  }

  btnLogout.addEventListener("click", () => {
    setLoggedUser(null);
    window.location.href = "login.html";
  });

  btnAddTask.addEventListener("click", () => {
    clearTaskForm();
    taskFormSection.classList.remove("hidden");
    document.getElementById("taskName").focus();
  });

  btnCancelEdit.addEventListener("click", () => {
    clearTaskForm();
    taskFormSection.classList.add("hidden");
  });

  btnFilter.addEventListener("click", () => {
    renderTasks(taskFilter.value.trim());
  });

  btnClearFilter.addEventListener("click", () => {
    taskFilter.value = "";
    renderTasks("");
  });

  taskForm.addEventListener("submit", (event) => {
    event.preventDefault();
    formError.textContent = "";

    const id = document.getElementById("taskId").value;
    const name = document.getElementById("taskName").value.trim();
    const description = document
      .getElementById("taskDescription")
      .value.trim();

    if (!name) {
      formError.textContent = "El nombre es obligatorio.";
      return;
    }

    let tasks = getTasksForUser(currentUser);

    if (id) {
      const numericId = Number(id);
      tasks = tasks.map((t) =>
        t.id === numericId ? { ...t, name, description } : t
      );
    } else {
      const newTask = {
        id: getNextIdForUser(currentUser),
        name,
        description,
      };
      tasks.push(newTask);
    }

    saveTasksForUser(currentUser, tasks);
    renderTasks(taskFilter.value.trim());
    clearTaskForm();
    taskFormSection.classList.add("hidden");
  });

  taskTableBody.addEventListener("click", (event) => {
    const target = event.target;

    if (target.classList.contains("btn-edit")) {
      const id = Number(target.dataset.id);
      startEditTask(id);
    }

    if (target.classList.contains("btn-delete")) {
      const id = Number(target.dataset.id);
      deleteTask(id, taskFilter.value.trim());
    }
  });

  renderTasks("");
}

document.addEventListener("DOMContentLoaded", () => {

  const defaultUser = findUser("selenium");
  if (!defaultUser) {
    const users = getUsersFromStorage();
    users.push({ username: "selenium", password: "1234" });
    saveUsersToStorage(users);

    console.log("Usuario predeterminado creado: selenium / 1234");
  }

  initLoginPage();
  initTasksPage();
});
