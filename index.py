
# Vou criar os arquivos HTML, CSS e JavaScript para o planejador diário

html_content = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Planejador Diário - Arrastar e Soltar</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="container">
        <div class="sidebar">
            <h2>Tarefas Disponíveis</h2>
            <button id="addTaskBtn" class="add-task-btn">+ Nova Tarefa</button>
            <div id="taskList" class="task-list"></div>
        </div>
        
        <div class="planner">
            <div class="header">
                <h1>Planejador do Dia</h1>
                <div class="controls">
                    <label>Hora de Início: <input type="time" id="startTime" value="08:00"></label>
                    <label>Descanso entre tarefas: <input type="number" id="breakTime" value="5" min="0" max="30"> min</label>
                    <button id="clearDay" class="clear-btn">Limpar Dia</button>
                </div>
            </div>
            
            <div class="day-summary">
                <div class="summary-item">
                    <span class="label">Início:</span>
                    <span id="dayStart">--:--</span>
                </div>
                <div class="summary-item">
                    <span class="label">Término:</span>
                    <span id="dayEnd">--:--</span>
                </div>
                <div class="summary-item">
                    <span class="label">Total de tarefas:</span>
                    <span id="taskCount">0</span>
                </div>
                <div class="summary-item">
                    <span class="label">Tempo total:</span>
                    <span id="totalTime">0h 0min</span>
                </div>
            </div>
            
            <div id="timeline" class="timeline"></div>
        </div>
    </div>
    
    <!-- Modal para adicionar/editar tarefa -->
    <div id="taskModal" class="modal">
        <div class="modal-content">
            <span class="close">&times;</span>
            <h2 id="modalTitle">Nova Tarefa</h2>
            <form id="taskForm">
                <label>Descrição da Tarefa:</label>
                <input type="text" id="taskDescription" required>
                
                <label>Duração (minutos):</label>
                <input type="number" id="taskDuration" value="30" min="5" max="480" required>
                
                <label>Cor:</label>
                <input type="color" id="taskColor" value="#4A90E2">
                
                <div class="form-buttons">
                    <button type="submit" class="btn-primary">Salvar</button>
                    <button type="button" id="cancelBtn" class="btn-secondary">Cancelar</button>
                </div>
            </form>
        </div>
    </div>
    
    <script src="script.js"></script>
</body>
</html>"""

css_content = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
    padding: 20px;
}

.container {
    display: flex;
    gap: 20px;
    max-width: 1400px;
    margin: 0 auto;
    height: calc(100vh - 40px);
}

.sidebar {
    width: 300px;
    background: white;
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    overflow-y: auto;
}

.sidebar h2 {
    margin-bottom: 15px;
    color: #333;
    font-size: 1.5em;
}

.add-task-btn {
    width: 100%;
    padding: 12px;
    background: #4A90E2;
    color: white;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    font-size: 16px;
    margin-bottom: 15px;
    transition: background 0.3s;
}

.add-task-btn:hover {
    background: #357ABD;
}

.task-list {
    display: flex;
    flex-direction: column;
    gap: 10px;
}

.task-item {
    background: #f8f9fa;
    border-left: 4px solid #4A90E2;
    padding: 12px;
    border-radius: 6px;
    cursor: move;
    transition: all 0.3s;
}

.task-item:hover {
    background: #e9ecef;
    transform: translateX(5px);
}

.task-item.dragging {
    opacity: 0.5;
}

.task-item h3 {
    font-size: 14px;
    color: #333;
    margin-bottom: 5px;
}

.task-item p {
    font-size: 12px;
    color: #666;
}

.task-actions {
    margin-top: 8px;
    display: flex;
    gap: 8px;
}

.task-actions button {
    padding: 4px 8px;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-size: 11px;
    transition: background 0.2s;
}

.edit-btn {
    background: #ffc107;
    color: #333;
}

.edit-btn:hover {
    background: #ffb300;
}

.delete-btn {
    background: #dc3545;
    color: white;
}

.delete-btn:hover {
    background: #c82333;
}

.planner {
    flex: 1;
    background: white;
    border-radius: 12px;
    padding: 25px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    overflow-y: auto;
}

.header {
    margin-bottom: 20px;
}

.header h1 {
    color: #333;
    margin-bottom: 15px;
}

.controls {
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
    align-items: center;
}

.controls label {
    font-size: 14px;
    color: #555;
}

.controls input {
    margin-left: 8px;
    padding: 6px;
    border: 1px solid #ddd;
    border-radius: 4px;
}

.clear-btn {
    padding: 8px 16px;
    background: #dc3545;
    color: white;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    transition: background 0.3s;
}

.clear-btn:hover {
    background: #c82333;
}

.day-summary {
    display: flex;
    gap: 20px;
    padding: 15px;
    background: #f8f9fa;
    border-radius: 8px;
    margin-bottom: 20px;
    flex-wrap: wrap;
}

.summary-item {
    display: flex;
    flex-direction: column;
    gap: 5px;
}

.summary-item .label {
    font-size: 12px;
    color: #666;
    font-weight: 600;
}

.summary-item span:last-child {
    font-size: 18px;
    color: #333;
    font-weight: bold;
}

.timeline {
    min-height: 400px;
    border: 2px dashed #ddd;
    border-radius: 8px;
    padding: 15px;
    transition: all 0.3s;
}

.timeline.drag-over {
    background: #e3f2fd;
    border-color: #4A90E2;
}

.timeline.empty::before {
    content: "Arraste tarefas aqui para montar seu dia";
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100%;
    color: #999;
    font-size: 18px;
}

.scheduled-task {
    background: #4A90E2;
    color: white;
    padding: 15px;
    border-radius: 8px;
    margin-bottom: 10px;
    cursor: move;
    transition: all 0.3s;
    position: relative;
}

.scheduled-task:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
}

.scheduled-task.dragging {
    opacity: 0.5;
}

.scheduled-task .time {
    font-size: 14px;
    font-weight: bold;
    margin-bottom: 5px;
}

.scheduled-task .description {
    font-size: 16px;
    margin-bottom: 3px;
}

.scheduled-task .duration {
    font-size: 12px;
    opacity: 0.9;
}

.scheduled-task .remove-btn {
    position: absolute;
    top: 10px;
    right: 10px;
    background: rgba(255, 255, 255, 0.3);
    border: none;
    color: white;
    width: 24px;
    height: 24px;
    border-radius: 50%;
    cursor: pointer;
    font-size: 16px;
    line-height: 1;
    transition: background 0.2s;
}

.scheduled-task .remove-btn:hover {
    background: rgba(255, 255, 255, 0.5);
}

.break-time {
    background: #fff3cd;
    color: #856404;
    padding: 8px;
    text-align: center;
    border-radius: 4px;
    margin-bottom: 10px;
    font-size: 12px;
}

/* Modal */
.modal {
    display: none;
    position: fixed;
    z-index: 1000;
    left: 0;
    top: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.5);
}

.modal.show {
    display: flex;
    align-items: center;
    justify-content: center;
}

.modal-content {
    background: white;
    padding: 30px;
    border-radius: 12px;
    width: 90%;
    max-width: 500px;
    position: relative;
    animation: slideIn 0.3s;
}

@keyframes slideIn {
    from {
        transform: translateY(-50px);
        opacity: 0;
    }
    to {
        transform: translateY(0);
        opacity: 1;
    }
}

.close {
    position: absolute;
    right: 15px;
    top: 15px;
    font-size: 28px;
    font-weight: bold;
    color: #aaa;
    cursor: pointer;
    transition: color 0.2s;
}

.close:hover {
    color: #333;
}

.modal-content h2 {
    margin-bottom: 20px;
    color: #333;
}

#taskForm {
    display: flex;
    flex-direction: column;
    gap: 15px;
}

#taskForm label {
    font-weight: 600;
    color: #555;
    font-size: 14px;
}

#taskForm input {
    padding: 10px;
    border: 1px solid #ddd;
    border-radius: 6px;
    font-size: 14px;
}

.form-buttons {
    display: flex;
    gap: 10px;
    margin-top: 10px;
}

.btn-primary {
    flex: 1;
    padding: 12px;
    background: #4A90E2;
    color: white;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-size: 16px;
    transition: background 0.3s;
}

.btn-primary:hover {
    background: #357ABD;
}

.btn-secondary {
    flex: 1;
    padding: 12px;
    background: #6c757d;
    color: white;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-size: 16px;
    transition: background 0.3s;
}

.btn-secondary:hover {
    background: #5a6268;
}

@media (max-width: 768px) {
    .container {
        flex-direction: column;
        height: auto;
    }
    
    .sidebar {
        width: 100%;
    }
    
    .controls {
        flex-direction: column;
        align-items: stretch;
    }
}"""

js_content = """// Estado da aplicação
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
const startTimeInput = document.getElementById('startTime');
const breakTimeInput = document.getElementById('breakTime');
const clearDayBtn = document.getElementById('clearDay');

// Inicialização
document.addEventListener('DOMContentLoaded', () => {
    loadSampleTasks();
    renderTasks();
    setupEventListeners();
    updateDaySummary();
});

// Carregar tarefas de exemplo
function loadSampleTasks() {
    tasks = [
        { id: taskIdCounter++, description: 'Exercícios matinais', duration: 30, color: '#28a745' },
        { id: taskIdCounter++, description: 'Revisar emails', duration: 20, color: '#4A90E2' },
        { id: taskIdCounter++, description: 'Reunião de equipe', duration: 60, color: '#dc3545' },
        { id: taskIdCounter++, description: 'Almoço', duration: 45, color: '#ffc107' },
        { id: taskIdCounter++, description: 'Trabalho focado', duration: 90, color: '#6f42c1' },
        { id: taskIdCounter++, description: 'Responder mensagens', duration: 15, color: '#17a2b8' }
    ];
}

// Configurar event listeners
function setupEventListeners() {
    addTaskBtn.addEventListener('click', openModal);
    document.querySelector('.close').addEventListener('click', closeModal);
    document.getElementById('cancelBtn').addEventListener('click', closeModal);
    taskForm.addEventListener('submit', saveTask);
    clearDayBtn.addEventListener('click', clearDay);
    startTimeInput.addEventListener('change', updateDaySummary);
    breakTimeInput.addEventListener('change', updateDaySummary);
    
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
    div.style.borderLeftColor = task.color;
    
    div.innerHTML = `
        <h3>${task.description}</h3>
        <p>${task.duration} minutos</p>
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
    
    div.addEventListener('dragend', (e) => {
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
    const breakMinutes = parseInt(breakTimeInput.value);
    let currentTime = startTime;
    
    scheduledTasks.forEach((task, index) => {
        // Criar elemento de tarefa agendada
        const taskElement = createScheduledTaskElement(task, currentTime, index);
        timeline.appendChild(taskElement);
        
        // Adicionar tempo de descanso
        currentTime += task.duration;
        if (index < scheduledTasks.length - 1 && breakMinutes > 0) {
            const breakElement = document.createElement('div');
            breakElement.className = 'break-time';
            breakElement.textContent = `⏸️ Descanso (${breakMinutes} min)`;
            timeline.appendChild(breakElement);
            currentTime += breakMinutes;
        }
    });
    
    updateDaySummary();
}

// Criar elemento de tarefa agendada
function createScheduledTaskElement(task, startMinutes, index) {
    const div = document.createElement('div');
    div.className = 'scheduled-task';
    div.draggable = true;
    div.dataset.index = index;
    div.style.backgroundColor = task.color;
    
    const startTime = formatTime(startMinutes);
    const endTime = formatTime(startMinutes + task.duration);
    
    div.innerHTML = `
        <div class="time">${startTime} - ${endTime}</div>
        <div class="description">${task.description}</div>
        <div class="duration">${task.duration} minutos</div>
        <button class="remove-btn" onclick="removeScheduledTask(${index})">×</button>
    `;
    
    div.addEventListener('dragstart', (e) => {
        draggedElement = div;
        dragSource = 'timeline';
        div.classList.add('dragging');
        e.dataTransfer.effectAllowed = 'move';
    });
    
    div.addEventListener('dragend', (e) => {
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
            scheduledTasks.push({ ...task });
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
    
    renderTasks();
    renderScheduledTasks();
    closeModal();
}

function editTask(taskId) {
    openModal(taskId);
}

function deleteTask(taskId) {
    if (confirm('Tem certeza que deseja excluir esta tarefa?')) {
        tasks = tasks.filter(t => t.id !== taskId);
        scheduledTasks = scheduledTasks.filter(t => t.id !== taskId);
        renderTasks();
        renderScheduledTasks();
    }
}

function removeScheduledTask(index) {
    scheduledTasks.splice(index, 1);
    renderScheduledTasks();
}

function clearDay() {
    if (scheduledTasks.length > 0 && confirm('Tem certeza que deseja limpar todo o dia?')) {
        scheduledTasks = [];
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
    taskCountElem.textContent = scheduledTasks.length;
    
    const hours = Math.floor(totalDuration / 60);
    const mins = totalDuration % 60;
    totalTimeElem.textContent = `${hours}h ${mins}min`;
}"""

# Salvar os arquivos
with open('planejador_diario.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

with open('styles.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

with open('script.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print("✅ Arquivos criados com sucesso!")
print("\n📁 Arquivos gerados:")
print("   - planejador_diario.html")
print("   - styles.css")
print("   - script.js")
print("\n🚀 Para usar:")
print("   1. Abra o arquivo 'planejador_diario.html' no navegador")
print("   2. Arraste tarefas da lista lateral para a área do planejador")
print("   3. Reordene tarefas no planejador arrastando entre elas")
print("   4. Configure hora de início e tempo de descanso")
print("   5. Adicione, edite ou exclua tarefas conforme necessário")
