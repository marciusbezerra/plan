// Estado da aplicação
let tasks = [];
let scheduledTasks = [];
let taskIdCounter = 1;
let editingTaskId = null;
let draggedElement = null;
let dragSource = null;

// Elementos do DOM
const taskList = document.getElementById('taskList');
const timeline = document.getElementById('timeline');
const modal = document.getElementById('taskModal');
const taskForm = document.getElementById('taskForm');
const addTaskBtn = document.getElementById('addTaskBtn');
const pasteFromClipboardBtn = document.getElementById('pasteFromClipboard');
const startTimeInput = document.getElementById('startTime');
const breakTimeInput = document.getElementById('breakTime');
const clearDayBtn = document.getElementById('clearDay');

// Inicialização
document.addEventListener('DOMContentLoaded', () => {
    restoreState();
    renderTasks();
    setupEventListeners();
    updateDaySummary();
});

// Configurar event listeners
function setupEventListeners() {
    addTaskBtn.addEventListener('click', () => openModal(0));
    pasteFromClipboardBtn.addEventListener('click', pasteTaskListFromClipboard);
    document.querySelector('.close').addEventListener('click', closeModal);
    document.getElementById('cancelBtn').addEventListener('click', closeModal);
    taskForm.addEventListener('submit', saveTask);
    clearDayBtn.addEventListener('click', clearDay);
    // Atualizar a timeline ao alterar hora inicial ou tempo de descanso (input para resposta imediata)
    startTimeInput.addEventListener('input', () => { 
        saveState();
        renderScheduledTasks(); 
        updateDaySummary(); 
    });
    breakTimeInput.addEventListener('input', () => { 
        saveState();
        renderScheduledTasks(); 
        updateDaySummary(); 
    });

    // Fechar modal ao clicar fora
    window.addEventListener('click', (e) => {
        if (e.target === modal) closeModal();
    });

    // Timeline drop zone
    timeline.addEventListener('dragover', handleDragOver);
    timeline.addEventListener('drop', handleDrop);
    timeline.addEventListener('dragleave', handleDragLeave);
}

// Renderizar lista de tarefas disponíveis
function renderTasks() {
    taskList.innerHTML = '';
    tasks.forEach(task => {
        const taskElement = createTaskElement(task);
        taskList.appendChild(taskElement);
    });
}

// Criar elemento de tarefa
function createTaskElement(task) {
    const div = document.createElement('div');
    div.className = 'task-item';
    div.draggable = true;
    div.dataset.taskId = task.id;
    div.style.backgroundColor = task.color;

    const contrastColor = (parseInt(task.color.replace('#', ''), 16) > 0xffffff / 2) ? '#000' : '#fff';
    div.style.color = contrastColor;

    if (scheduledTasks.find(t => t.id === task.id)) {
        div.style.opacity = '0.6';
    }

    div.innerHTML = `
        <h3 style="color: ${contrastColor}">${task.description}</h3>
        <p style="color: ${contrastColor}">Duração: ${task.duration} minutos</p>
        <div class="task-actions">
            <button class="edit-btn" onclick="editTask(${task.id})">Editar</button>
            <button class="delete-btn" onclick="deleteTask(${task.id})">Excluir</button>
        </div>
    `;

    div.addEventListener('dragstart', (e) => {
        draggedElement = div;
        dragSource = 'taskList';
        div.classList.add('dragging');
        e.dataTransfer.effectAllowed = 'move';
        e.dataTransfer.setData('text/html', div.innerHTML);
    });

    div.addEventListener('dragend', () => {
        div.classList.remove('dragging');
        draggedElement = null;
        dragSource = null;
    });

    return div;
}

// Renderizar tarefas agendadas
function renderScheduledTasks() {
    timeline.innerHTML = '';

    if (scheduledTasks.length === 0) {
        timeline.classList.add('empty');
        updateDaySummary();
        return;
    }

    timeline.classList.remove('empty');

    const startTime = parseTime(startTimeInput.value);
    const breakMinutes = parseInt(breakTimeInput.value) || 0;
    let currentTime = startTime;

    scheduledTasks.forEach((task, index) => {
        // Criar elemento de tarefa agendada
        const taskElement = createScheduledTaskElement(task, currentTime, index);
        timeline.appendChild(taskElement);

        // Avançar o relógio pela duração da tarefa
        currentTime += task.duration;

        // Se houver pausa configurada e não for a última tarefa, adicionar um bloco de descanso
        if (index < scheduledTasks.length - 1 && breakMinutes > 0) {
            const breakElement = document.createElement('div');
            breakElement.className = 'break-time';
            breakElement.textContent = `⏸️ Descanso (${breakMinutes} min)`;
            timeline.appendChild(breakElement);
            currentTime += breakMinutes;
        }
    });

    // Garantir que os dataset.index de cada .scheduled-task reflitam a ordem atual
    Array.from(timeline.querySelectorAll('.scheduled-task')).forEach((node, i) => {
        const elNode = /** @type {HTMLElement} */ (node);
        elNode.dataset.index = String(i);
    });

    updateDaySummary();
}

// Criar elemento de tarefa agendada
function createScheduledTaskElement(task, startMinutes, index) {
    const div = document.createElement('div');
    div.className = 'scheduled-task';
    div.draggable = true;
    div.dataset.index = index;
    div.style.borderLeftColor = task.color;
    div.style.backgroundColor = task.color;

    const contrastColor = (parseInt(task.color.replace('#', ''), 16) > 0xffffff / 2) ? '#000' : '#fff';
    div.style.color = contrastColor;

    const startTime = formatTime(startMinutes);
    const endTime = formatTime(startMinutes + task.duration);

    // Estado 'done' da tarefa (falso por padrão)
    const done = !!task.done;

    div.innerHTML = `
        <div class="time">${startTime} - ${endTime}</div>
        <label class="scheduled-check"><input type="checkbox" ${done ? 'checked' : ''} /> <span class="description">${task.description}</span></label>
        <div class="duration">${task.duration} minutos</div>
        <button class="remove-btn" onclick="removeScheduledTask(${index})">×</button>
    `;

    // Checkbox handler: alternar estado 'done' e persistir
    const checkbox = div.querySelector('input[type="checkbox"]');
    if (checkbox) {
        checkbox.addEventListener('change', (e) => {
            const isChecked = /** @type {HTMLInputElement} */ (e.target).checked;
            // Atualiza o scheduledTasks baseado no index atual
            scheduledTasks[index].done = isChecked;
            saveState();
            // Opcional: adicionar estilo visual para concluída
            if (isChecked) div.classList.add('done'); else div.classList.remove('done');
        });
    }

    // Aplica estilo inicial se já estiver marcada
    if (done) div.classList.add('done');

    div.addEventListener('dragstart', (e) => {
        draggedElement = div;
        dragSource = 'timeline';
        div.classList.add('dragging');
        e.dataTransfer.effectAllowed = 'move';
    });

    div.addEventListener('dragend', () => {
        div.classList.remove('dragging');
        draggedElement = null;
        dragSource = null;
    });

    div.addEventListener('dragover', handleScheduledTaskDragOver);
    div.addEventListener('drop', handleScheduledTaskDrop);

    return div;
}

// Handlers de drag and drop
function handleDragOver(e) {
    e.preventDefault();
    e.dataTransfer.dropEffect = 'move';

    if (dragSource === 'taskList') {
        timeline.classList.add('drag-over');
    }
}

function handleDragLeave(e) {
    if (e.target === timeline) {
        timeline.classList.remove('drag-over');
    }
}

function handleDrop(e) {
    e.preventDefault();
    timeline.classList.remove('drag-over');

    if (dragSource === 'taskList' && draggedElement) {
        const taskId = parseInt(draggedElement.dataset.taskId);
        const task = tasks.find(t => t.id === taskId);
        if (task) {
            scheduledTasks.push({ ...task, done: false });
            saveState();
            renderScheduledTasks();
        }
    }
}

function handleScheduledTaskDragOver(e) {
    if (dragSource === 'timeline' && draggedElement && e.currentTarget !== draggedElement) {
        e.preventDefault();
        e.dataTransfer.dropEffect = 'move';
    }
}

function handleScheduledTaskDrop(e) {
    e.preventDefault();
    e.stopPropagation();

    if (dragSource === 'timeline' && draggedElement) {
        const fromIndex = parseInt(draggedElement.dataset.index);
        const toIndex = parseInt(e.currentTarget.dataset.index);

        if (fromIndex !== toIndex) {
            const task = scheduledTasks.splice(fromIndex, 1)[0];
            scheduledTasks.splice(toIndex, 0, task);
            saveState();
            renderScheduledTasks();
        }
    }
}

// Modal functions
function openModal(taskId = null) {
    modal.classList.add('show');

    if (taskId) {
        editingTaskId = taskId;
        const task = tasks.find(t => t.id === taskId);
        document.getElementById('modalTitle').textContent = 'Editar Tarefa';
        document.getElementById('taskDescription').value = task.description;
        document.getElementById('taskDuration').value = task.duration;
        document.getElementById('taskColor').value = task.color;
    } else {
        editingTaskId = null;
        document.getElementById('modalTitle').textContent = 'Nova Tarefa';
        taskForm.reset();
        document.getElementById('taskColor').value = '#4A90E2';
    }
}

function closeModal() {
    modal.classList.remove('show');
    taskForm.reset();
    editingTaskId = null;
}

function saveTask(e) {
    e.preventDefault();

    const description = document.getElementById('taskDescription').value;
    const duration = parseInt(document.getElementById('taskDuration').value);
    const color = document.getElementById('taskColor').value;

    if (editingTaskId) {
        const task = tasks.find(t => t.id === editingTaskId);
        task.description = description;
        task.duration = duration;
        task.color = color;

        // Atualizar tarefas agendadas também
        scheduledTasks.forEach(st => {
            if (st.id === editingTaskId) {
                st.description = description;
                st.duration = duration;
                st.color = color;
            }
        });
    } else {
        tasks.push({
            id: taskIdCounter++,
            description,
            duration,
            color
        });
    }

    saveState();
    renderTasks();
    renderScheduledTasks();
    closeModal();
}

// eslint-disable-next-line no-unused-vars
function editTask(taskId) {
    openModal(taskId);
}


// eslint-disable-next-line no-unused-vars
function deleteTask(taskId) {
    if (window.confirm('Tem certeza que deseja excluir esta tarefa?')) {
        tasks = tasks.filter(t => t.id !== taskId);
        scheduledTasks = scheduledTasks.filter(t => t.id !== taskId);
        saveState();
        renderTasks();
        renderScheduledTasks();
    }
}

// eslint-disable-next-line no-unused-vars
function removeScheduledTask(index) {
    scheduledTasks.splice(index, 1);
    saveState();
    renderScheduledTasks();
}

function clearDay() {
    if (scheduledTasks.length > 0 && window.confirm('Tem certeza que deseja limpar todo o dia?')) {
        scheduledTasks = [];
        saveState();
        renderScheduledTasks();
    }
}

// Funções auxiliares
function parseTime(timeStr) {
    const [hours, minutes] = timeStr.split(':').map(Number);
    return hours * 60 + minutes;
}

function formatTime(minutes) {
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return `${String(hours).padStart(2, '0')}:${String(mins).padStart(2, '0')}`;
}

function updateDaySummary() {
    const dayStartElem = document.getElementById('dayStart');
    const dayEndElem = document.getElementById('dayEnd');
    const taskCountElem = document.getElementById('taskCount');
    const totalTimeElem = document.getElementById('totalTime');

    if (scheduledTasks.length === 0) {
        dayStartElem.textContent = '--:--';
        dayEndElem.textContent = '--:--';
        taskCountElem.textContent = '0';
        totalTimeElem.textContent = '0h 0min';
        return;
    }

    const startTime = parseTime(startTimeInput.value);
    const breakMinutes = parseInt(breakTimeInput.value);

    let totalDuration = scheduledTasks.reduce((sum, task) => sum + task.duration, 0);
    let totalBreaks = (scheduledTasks.length - 1) * breakMinutes;
    let endTime = startTime + totalDuration + totalBreaks;

    dayStartElem.textContent = formatTime(startTime);
    dayEndElem.textContent = formatTime(endTime);
    taskCountElem.textContent = String(scheduledTasks.length);

    const hours = Math.floor(totalDuration / 60);
    const mins = totalDuration % 60;
    totalTimeElem.textContent = `${hours}h ${mins}min`;
}

function pasteTaskListFromClipboard() {
    navigator.clipboard.readText().then(text => {
        const lines = text.split('\n').map(line => line.trim()).filter(line => line);
       lines.forEach(line => {
           const duration = 30;
           if (line.length > 0) {
                const color = '#'+Math.floor(Math.random()*16777215).toString(16).padStart(6, '0');
               tasks.push({ id: taskIdCounter++, description: line, duration, color });
           }
       });
       saveState();
       renderTasks();
   });
}

function saveState() {
    const state = {
        tasks,
        scheduledTasks,
        taskIdCounter,
        startTime: startTimeInput.value,
        breakTime: breakTimeInput.value
    };
    localStorage.setItem('dayPlannerState', JSON.stringify(state));
}

function restoreState() {
    const state = JSON.parse(localStorage.getItem('dayPlannerState'));
    if (state) {
        tasks = state.tasks || [];
        scheduledTasks = state.scheduledTasks || [];
        taskIdCounter = state.taskIdCounter || 1;
        startTimeInput.value = state.startTime || '08:00';
        breakTimeInput.value = state.breakTime || 5;
        renderTasks();
        renderScheduledTasks();
    }
}