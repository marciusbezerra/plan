// Declarações globais para mapear IDs conhecidos do projeto a tipos DOM específicos.
// Isso permite que document.getElementById('someId') retorne o tipo correto
// e evita a necessidade de muitos casts inline em arquivos .js com // @ts-check.

interface Document {
  getElementById(elementId: 'taskList'): HTMLElement | null;
  getElementById(elementId: 'timeline'): HTMLElement | null;
  getElementById(elementId: 'taskModal'): HTMLElement | null;
  getElementById(elementId: 'taskForm'): HTMLFormElement | null;
  getElementById(elementId: 'addTaskBtn'): HTMLButtonElement | null;
  getElementById(elementId: 'startTime'): HTMLInputElement | null;
  getElementById(elementId: 'breakTime'): HTMLInputElement | null;
  getElementById(elementId: 'clearDay'): HTMLButtonElement | null;
  getElementById(elementId: 'cancelBtn'): HTMLElement | null;
  getElementById(elementId: 'modalTitle'): HTMLElement | null;
  getElementById(elementId: 'taskDescription'): HTMLInputElement | null;
  getElementById(elementId: 'taskDuration'): HTMLInputElement | null;
  getElementById(elementId: 'taskColor'): HTMLInputElement | null;
  getElementById(elementId: 'dayStart'): HTMLElement | null;
  getElementById(elementId: 'dayEnd'): HTMLElement | null;
  getElementById(elementId: 'taskCount'): HTMLElement | null;
  getElementById(elementId: 'totalTime'): HTMLElement | null;
}

// Property 'value' does not exist on type 'HTMLElement'
declare global {
  interface HTMLElement {
    value: string;
    reset(): void;
  }
}

export {};
