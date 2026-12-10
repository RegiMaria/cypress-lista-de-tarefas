# Design Document: Gerenciador de Tarefas

## Overview

O Gerenciador de Tarefas é uma aplicação web educacional que demonstra conceitos fundamentais de desenvolvimento full-stack moderno. A arquitetura segue o padrão cliente-servidor, onde o frontend JavaScript consome uma API REST fornecida pelo backend Flask.

**Objetivos do Design:**
- Separação clara entre camadas (apresentação, lógica de negócio, dados)
- Código didático e fácil de entender para fins educacionais
- Implementação profissional de padrões REST
- Base sólida para testes end-to-end com Cypress

**Decisões Arquiteturais Principais:**

1. **Backend como API REST**: O Flask expõe endpoints RESTful que retornam JSON, permitindo total separação entre frontend e backend
2. **Frontend desacoplado**: HTML/JavaScript puro consome a API via Fetch, facilitando o entendimento sem complexidade de frameworks
3. **Armazenamento em memória**: Para simplicidade educacional, dados são mantidos em estrutura Python durante execução (trade-off: dados não persistem entre reinicializações)
4. **CORS habilitado**: Permite desenvolvimento local com frontend e backend em portas diferentes

## Architecture

### Visão Geral da Arquitetura

```
┌─────────────────────────────────────────────────────────────┐
│                      Browser (Cliente)                       │
│  ┌────────────────────────────────────────────────────────┐ │
│  │            Frontend (HTML + JavaScript)                 │ │
│  │  - Interface do Usuário (index.html)                   │ │
│  │  - Lógica de UI (app.js)                               │ │
│  │  - Estilos (styles.css)                                │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────────────┬──────────────────────────────────┘
                           │ HTTP/JSON
                           │ (Fetch API)
                           ▼
┌─────────────────────────────────────────────────────────────┐
│               Servidor Flask (Backend)                       │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                   API REST Layer                        │ │
│  │  - POST   /tasks      (criar tarefa)                   │ │
│  │  - GET    /tasks      (listar tarefas)                 │ │
│  │  - DELETE /tasks/{id} (excluir tarefa)                 │ │
│  └───────────────────────┬────────────────────────────────┘ │
│                          │                                   │
│  ┌───────────────────────▼────────────────────────────────┐ │
│  │              Business Logic Layer                       │ │
│  │  - Validação de entrada                                │ │
│  │  - Geração de IDs únicos                               │ │
│  │  - Regras de negócio                                   │ │
│  └───────────────────────┬────────────────────────────────┘ │
│                          │                                   │
│  ┌───────────────────────▼────────────────────────────────┐ │
│  │                 Data Layer                              │ │
│  │  - Estrutura em memória (lista de dicionários)         │ │
│  │  - Operações CRUD                                      │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### Fluxo de Comunicação

**1. Criar Tarefa:**
```
Usuário → [Digite título] → [Clique em Adicionar]
  ↓
JavaScript (app.js) valida entrada localmente
  ↓
Fetch POST /tasks com JSON {title: "..."}
  ↓
Flask recebe, valida, gera ID, armazena
  ↓
Retorna 201 Created com JSON {id: "...", title: "..."}
  ↓
JavaScript adiciona item na DOM e limpa formulário
```

**2. Listar Tarefas:**
```
Página carrega → JavaScript executa
  ↓
Fetch GET /tasks
  ↓
Flask retorna 200 OK com JSON [{"id": "...", "title": "..."}, ...]
  ↓
JavaScript renderiza cada tarefa na interface
```

**3. Excluir Tarefa:**
```
Usuário → [Clique em botão Excluir]
  ↓
JavaScript captura ID da tarefa
  ↓
Fetch DELETE /tasks/{id}
  ↓
Flask remove tarefa, retorna 200 OK
  ↓
JavaScript remove elemento da DOM
```

### Estrutura de Pastas do Projeto

```
projeto-cypress/
├── app.py                      # Backend Flask (API REST)
├── requirements.txt            # Dependências Python
├── .venv/                      # Ambiente virtual Python
├── static/                     # Arquivos estáticos do frontend
│   ├── index.html             # Interface do usuário
│   ├── js/
│   │   └── app.js             # Lógica frontend
│   └── css/
│       └── styles.css         # Estilos da aplicação
├── cypress/                    # Testes E2E
│   ├── e2e/
│   │   ├── criar-tarefa.cy.js
│   │   ├── listar-tarefas.cy.js
│   │   └── excluir-tarefa.cy.js
│   ├── fixtures/              # Dados de teste
│   └── support/               # Comandos customizados
├── cypress.config.js          # Configuração Cypress
├── package.json               # Dependências Node/Cypress
└── README.md                  # Documentação
```

**Justificativa da Estrutura:**
- **Backend centralizado**: `app.py` único facilita entendimento do fluxo completo
- **Frontend em static/**: Padrão Flask para servir arquivos estáticos
- **Separação JS/CSS**: Organização modular mesmo em projeto pequeno
- **Cypress isolado**: Testes separados do código de produção

## Components and Interfaces

### Backend Components

#### 1. API REST Endpoints (app.py)

**Responsabilidade**: Receber requisições HTTP, coordenar validação e operações de dados, retornar respostas JSON

**Endpoint: POST /tasks**
```python
# Request
{
  "title": "Comprar leite"
}

# Response (201 Created)
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Comprar leite"
}

# Response (400 Bad Request) - título vazio
{
  "error": "O título da tarefa não pode estar vazio"
}
```

**Endpoint: GET /tasks**
```python
# Request
# (sem corpo)

# Response (200 OK)
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Comprar leite"
  },
  {
    "id": "660e8400-e29b-41d4-a716-446655440001",
    "title": "Estudar Flask"
  }
]

# Response (200 OK) - lista vazia
[]
```

**Endpoint: DELETE /tasks/{id}**
```python
# Request
# DELETE /tasks/550e8400-e29b-41d4-a716-446655440000

# Response (200 OK)
{
  "message": "Tarefa excluída com sucesso"
}

# Response (404 Not Found)
{
  "error": "Tarefa não encontrada"
}
```

#### 2. Validação de Entrada

**Função**: `validate_title(title: str) -> tuple[bool, str]`

**Propósito**: Garantir que títulos de tarefas atendem aos critérios de qualidade

**Regras**:
- Título não pode ser None
- Título não pode ser string vazia
- Título não pode conter apenas espaços em branco
- Retorna tupla (válido: bool, mensagem_erro: str)

**Exemplo**:
```python
validate_title("Estudar Python")  # (True, "")
validate_title("")               # (False, "O título da tarefa não pode estar vazio")
validate_title("   ")            # (False, "O título da tarefa não pode estar vazio")
```

#### 3. Gerenciamento de Dados

**Estrutura de Dados**: Lista de dicionários em memória

```python
tasks = [
  {"id": "uuid-1", "title": "Tarefa 1"},
  {"id": "uuid-2", "title": "Tarefa 2"}
]
```

**Operações**:
- `create_task(title: str) -> dict`: Cria nova tarefa com UUID único
- `get_all_tasks() -> list`: Retorna cópia da lista de tarefas
- `delete_task(task_id: str) -> bool`: Remove tarefa, retorna sucesso
- `find_task_by_id(task_id: str) -> dict | None`: Busca tarefa pelo ID

**Geração de IDs**: Utiliza `uuid.uuid4()` para garantir identificadores únicos

### Frontend Components

#### 1. Interface HTML (index.html)

**Estrutura Semântica**:
```html
<body>
  <main class="container">
    <h1>Gerenciador de Tarefas</h1>
    
    <!-- Formulário de criação -->
    <form id="task-form">
      <input type="text" id="task-input" placeholder="Digite uma tarefa...">
      <button type="submit">Adicionar</button>
    </form>
    
    <!-- Área de feedback -->
    <div id="message" class="hidden"></div>
    
    <!-- Lista de tarefas -->
    <ul id="task-list">
      <!-- Itens gerados dinamicamente -->
    </ul>
  </main>
</body>
```

#### 2. Lógica JavaScript (app.js)

**Módulos Funcionais**:

**a) Inicialização**
```javascript
document.addEventListener('DOMContentLoaded', () => {
  loadTasks();
  setupEventListeners();
});
```

**b) Comunicação com API**
```javascript
const API_BASE_URL = 'http://localhost:5000';

async function fetchTasks() {
  const response = await fetch(`${API_BASE_URL}/tasks`);
  return await response.json();
}

async function createTask(title) {
  const response = await fetch(`${API_BASE_URL}/tasks`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({ title })
  });
  return await response.json();
}

async function deleteTask(id) {
  const response = await fetch(`${API_BASE_URL}/tasks/${id}`, {
    method: 'DELETE'
  });
  return response.ok;
}
```

**c) Manipulação da DOM**
```javascript
function renderTask(task) {
  const li = document.createElement('li');
  li.dataset.id = task.id;
  li.innerHTML = `
    <span>${task.title}</span>
    <button class="delete-btn" onclick="handleDelete('${task.id}')">
      Excluir
    </button>
  `;
  document.getElementById('task-list').appendChild(li);
}

function removeTaskFromDOM(id) {
  const element = document.querySelector(`li[data-id="${id}"]`);
  element.remove();
}
```

**d) Validação Local**
```javascript
function validateInput(title) {
  return title.trim().length > 0;
}
```

**e) Feedback ao Usuário**
```javascript
function showMessage(text, type = 'success') {
  const messageDiv = document.getElementById('message');
  messageDiv.textContent = text;
  messageDiv.className = type; // 'success' ou 'error'
  setTimeout(() => messageDiv.className = 'hidden', 3000);
}
```

#### 3. Estilos (styles.css)

**Princípios de Design**:
- Interface limpa e minimalista
- Feedback visual claro (estados hover, foco, erro)
- Responsiva para dispositivos móveis
- Cores suaves e acessibilidade (contraste adequado)

## Data Models

### Task Model

**Representação em JSON/Dicionário Python**:

```python
{
  "id": str,      # UUID v4 gerado pelo backend
  "title": str    # Texto fornecido pelo usuário
}
```

**Atributos**:

| Campo   | Tipo   | Obrigatório | Validação                        | Descrição                     |
|---------|--------|-------------|----------------------------------|-------------------------------|
| `id`    | string | Sim         | UUID v4 válido                   | Identificador único da tarefa |
| `title` | string | Sim         | Não vazio, não apenas espaços    | Descrição da tarefa           |

**Exemplo de Instância**:
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Implementar endpoint de exclusão"
}
```

**Regras de Domínio**:
1. O `id` é gerado automaticamente pelo backend no momento da criação
2. O `id` nunca muda após criação (imutável)
3. O `title` pode conter qualquer caractere Unicode
4. O `title` deve ter pelo menos um caractere não-espaço
5. Não há limite superior de tamanho para `title` (prática educacional; produção teria limite)

### Estado da Aplicação

**Backend State**:
```python
# Variável global no módulo app.py
tasks: list[dict] = []

# Exemplo em tempo de execução:
tasks = [
  {"id": "uuid-1", "title": "Tarefa A"},
  {"id": "uuid-2", "title": "Tarefa B"}
]
```

**Características**:
- Estado volátil (perdido ao reiniciar o servidor)
- Thread-safe para ambiente de desenvolvimento (Flask development server single-threaded)
- Para produção, seria necessário lock ou banco de dados

**Frontend State**:
- Estado é derivado da API (source of truth é o backend)
- DOM representa o estado atual
- Sem gerenciamento de estado complexo (re-renderização completa da lista quando necessário)

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Acceptance Criteria Testing Prework

#### Requirement 1: Cadastrar Tarefa

1.1. WHEN o usuário submete uma tarefa com um título válido, THE API SHALL criar a tarefa com um identificador único
  Thoughts: Este critério estabelece que para qualquer título válido submetido, o sistema deve criar uma tarefa com ID único. Podemos gerar títulos aleatórios válidos, criar tarefas, e verificar que cada uma recebe um ID diferente.
  Classification: PROPERTY
  Test Strategy: Gerar múltiplos títulos válidos aleatórios, criar tarefas, verificar que todos os IDs são únicos e seguem formato UUID

1.2. WHEN a tarefa é criada com sucesso, THE API SHALL retornar status HTTP 201 e os dados da tarefa criada
  Thoughts: Para qualquer criação bem-sucedida, o status deve ser 201 e os dados devem estar presentes. Podemos gerar tarefas aleatórias válidas e verificar que a resposta sempre contém status 201 e dados completos.
  Classification: PROPERTY
  Test Strategy: Gerar tarefas válidas aleatórias, verificar que resposta sempre contém status 201 e objeto task com id e title

1.3. WHEN a tarefa é criada, THE Web_Interface SHALL exibir a nova tarefa na lista de tarefas
  Thoughts: Este é um comportamento de UI que deve ocorrer para qualquer tarefa criada. Podemos usar Cypress para gerar tarefas aleatórias e verificar que aparecem na lista.
  Classification: PROPERTY
  Test Strategy: Criar tarefas com títulos aleatórios via UI, verificar que cada uma aparece na lista renderizada

1.4. THE Task SHALL conter um identificador único e o título fornecido pelo usuário
  Thoughts: Para qualquer tarefa no sistema, ela deve ter as duas propriedades obrigatórias. Podemos gerar tarefas aleatórias e verificar a estrutura.
  Classification: PROPERTY
  Test Strategy: Criar tarefas aleatórias, verificar que cada uma possui campos id (UUID) e title (match do input)

#### Requirement 2: Validar Título da Tarefa

2.1. IF o usuário submete uma tarefa com Empty_Title, THEN THE API SHALL rejeitar a requisição com status HTTP 400
  Thoughts: Este é um critério sobre entrada inválida. "Empty_Title" inclui strings vazias e strings com apenas espaços. Podemos gerar variações de strings inválidas (vazio, espaços, tabs) e verificar rejeição.
  Classification: PROPERTY
  Test Strategy: Gerar strings compostas apenas de whitespace (espaços, tabs, newlines), verificar que todas retornam 400

2.2. WHEN a validação falha, THE API SHALL retornar uma mensagem de erro descritiva
  Thoughts: Para qualquer falha de validação, deve haver uma mensagem de erro. Podemos gerar vários tipos de entrada inválida e verificar que todas retornam mensagem.
  Classification: PROPERTY
  Test Strategy: Gerar entradas inválidas variadas, verificar que resposta sempre contém campo "error" com string não-vazia

2.3. WHEN a validação falha, THE Web_Interface SHALL exibir a mensagem de erro ao usuário
  Thoughts: Comportamento de UI para qualquer erro de validação. Podemos testar com várias entradas inválidas e verificar que mensagem aparece.
  Classification: PROPERTY
  Test Strategy: Submeter entradas inválidas variadas via UI, verificar que elemento de mensagem de erro é exibido

2.4. THE API SHALL considerar títulos contendo apenas espaços em branco como Empty_Title
  Thoughts: Este é um caso específico de validação, mas se aplica a qualquer string de whitespace. É coberto por 2.1.
  Classification: EDGE_CASE (covered by 2.1 generator)
  Test Strategy: Incluir no gerador de 2.1 strings com vários tipos e quantidades de whitespace

#### Requirement 3: Listar Tarefas

3.1. WHEN o usuário acessa a interface, THE Web_Interface SHALL solicitar a lista de tarefas da API
  Thoughts: Este é um comportamento específico do carregamento da página, não varia com input.
  Classification: EXAMPLE
  Test Strategy: Teste único verificando que ao carregar a página, uma requisição GET /tasks é feita

3.2. WHEN a API recebe requisição de listagem, THE API SHALL retornar todas as tarefas cadastradas com status HTTP 200
  Thoughts: Para qualquer estado do sistema (vazio ou com N tarefas), a resposta deve ser 200 com lista completa. Podemos criar quantidades aleatórias de tarefas e verificar que todas são retornadas.
  Classification: PROPERTY
  Test Strategy: Criar quantidade aleatória de tarefas (0 a 100), listar, verificar que resposta é 200 e contém exatamente todas as tarefas criadas

3.3. THE Web_Interface SHALL exibir cada tarefa com seu título e identificador
  Thoughts: Para qualquer tarefa na lista, ela deve ser renderizada com id e title. Podemos criar tarefas aleatórias e verificar renderização.
  Classification: PROPERTY
  Test Strategy: Criar tarefas aleatórias, verificar que cada elemento da lista contém o title visível e id no data-attribute

3.4. WHEN não existem tarefas cadastradas, THE API SHALL retornar uma lista vazia com status HTTP 200
  Thoughts: Este é um caso específico (lista vazia), não uma propriedade universal.
  Classification: EXAMPLE
  Test Strategy: Teste único com sistema vazio, verificar resposta 200 com array vazio

#### Requirement 4: Excluir Tarefa

4.1. WHEN o usuário solicita exclusão de uma tarefa existente, THE API SHALL remover a tarefa do sistema
  Thoughts: Para qualquer tarefa existente, excluí-la deve removê-la do sistema. Podemos criar tarefas aleatórias, excluir, e verificar que não aparecem mais na listagem.
  Classification: PROPERTY
  Test Strategy: Criar tarefas aleatórias, excluir cada uma, verificar que GET /tasks não as retorna mais

4.2. WHEN a tarefa é excluída com sucesso, THE API SHALL retornar status HTTP 200 ou 204
  Thoughts: Para qualquer exclusão bem-sucedida, o status deve ser 200 ou 204. Podemos criar e excluir tarefas aleatórias e verificar status.
  Classification: PROPERTY
  Test Strategy: Criar tarefas aleatórias, excluir, verificar que status está em [200, 204]

4.3. WHEN a exclusão é bem-sucedida, THE Web_Interface SHALL remover a tarefa da lista exibida
  Thoughts: Para qualquer tarefa excluída via UI, ela deve desaparecer da lista. Podemos criar tarefas aleatórias e excluir via UI.
  Classification: PROPERTY
  Test Strategy: Criar tarefas aleatórias via UI, excluir cada uma, verificar que elemento é removido da DOM

4.4. IF o usuário tenta excluir uma tarefa inexistente, THEN THE API SHALL retornar status HTTP 404
  Thoughts: Para qualquer ID que não existe no sistema, DELETE deve retornar 404. Podemos gerar UUIDs aleatórios não criados e tentar excluir.
  Classification: PROPERTY
  Test Strategy: Gerar UUIDs aleatórios válidos que não foram criados, tentar excluir, verificar resposta 404

4.5. WHEN ocorre erro ao excluir, THE Web_Interface SHALL exibir mensagem de erro ao usuário
  Thoughts: Para qualquer erro de exclusão (ex: 404), UI deve mostrar mensagem. Podemos forçar erros e verificar exibição.
  Classification: PROPERTY
  Test Strategy: Provocar erros de exclusão (ex: ID inválido), verificar que mensagem de erro aparece na UI

#### Requirement 5: Interface Web Responsiva

5.1. THE Web_Interface SHALL fornecer um formulário para entrada do título da tarefa
  Thoughts: Verificação estrutural da UI, não varia com input.
  Classification: EXAMPLE
  Test Strategy: Teste único verificando presença de form com input de texto

5.2. THE Web_Interface SHALL fornecer um botão para submeter novas tarefas
  Thoughts: Verificação estrutural da UI, não varia com input.
  Classification: EXAMPLE
  Test Strategy: Teste único verificando presença de botão submit no form

5.3. THE Web_Interface SHALL exibir um botão de exclusão para cada tarefa na lista
  Thoughts: Para qualquer tarefa exibida, deve haver botão de exclusão. Podemos criar tarefas aleatórias e verificar presença dos botões.
  Classification: PROPERTY
  Test Strategy: Criar quantidade aleatória de tarefas, verificar que cada item da lista tem botão de exclusão

5.4. WHEN uma operação está em andamento, THE Web_Interface SHALL fornecer feedback visual ao usuário
  Thoughts: Comportamento de UI durante operações assíncronas. Complexo de testar universalmente com PBT; melhor como exemplo.
  Classification: EXAMPLE
  Test Strategy: Testes específicos verificando estados de loading durante criação e exclusão

5.5. THE Web_Interface SHALL atualizar a lista de tarefas após cada operação de criação ou exclusão
  Thoughts: Para qualquer operação de criação ou exclusão, a lista deve refletir o novo estado. Coberto por propriedades 1.3 e 4.3.
  Classification: PROPERTY (covered by 1.3 and 4.3)
  Test Strategy: Já coberto pelas propriedades de criação e exclusão

#### Requirement 6: Comunicação API REST

6.1. THE API SHALL aceitar requisições POST em /tasks para criar tarefas
  Thoughts: Verificação de endpoint disponível, não varia com input.
  Classification: EXAMPLE
  Test Strategy: Teste único fazendo POST válido e verificando que não retorna 404/405

6.2. THE API SHALL aceitar requisições GET em /tasks para listar tarefas
  Thoughts: Verificação de endpoint disponível, não varia com input.
  Classification: EXAMPLE
  Test Strategy: Teste único fazendo GET e verificando que não retorna 404/405

6.3. THE API SHALL aceitar requisições DELETE em /tasks/{id} para excluir tarefas
  Thoughts: Verificação de endpoint disponível, não varia com input.
  Classification: EXAMPLE
  Test Strategy: Teste único fazendo DELETE e verificando que não retorna 405

6.4. THE API SHALL processar e retornar dados no formato JSON
  Thoughts: Para qualquer resposta da API, o Content-Type deve ser JSON e corpo deve ser JSON válido. Podemos fazer requisições variadas e verificar.
  Classification: PROPERTY
  Test Strategy: Fazer requisições variadas (GET, POST, DELETE), verificar header Content-Type e que corpo é JSON válido

6.5. THE API SHALL incluir cabeçalhos CORS apropriados para permitir requisições do frontend
  Thoughts: Para qualquer requisição, headers CORS devem estar presentes. Podemos fazer requisições variadas e verificar headers.
  Classification: PROPERTY
  Test Strategy: Fazer requisições variadas, verificar presença de headers Access-Control-Allow-Origin

### Reflection on Properties

Analisando as propriedades identificadas:

**Redundâncias Identificadas**:
1. **Propriedades 1.3 e 5.5**: "UI atualiza lista após criação" é coberta por 1.3
2. **Propriedades 2.1 e 2.4**: "Rejeitar whitespace" é coberto pelo gerador de 2.1
3. **Propriedades sobre resposta de criação**: 1.1, 1.2, e 1.4 testam aspectos da mesma operação - podem ser consolidadas

**Consolidações Propostas**:
- Combinar 1.1, 1.2, e 1.4 em uma propriedade abrangente: "Criação de tarefa válida"
- Combinar 2.1 e 2.2 em: "Rejeição de entrada inválida"
- Combinar 4.1 e 4.2 em: "Exclusão bem-sucedida de tarefa existente"
- Combinar 6.4 e 6.5 em: "Comunicação via JSON com CORS"

**Propriedades Finais Únicas**:
1. Criação de tarefa válida (consolida 1.1, 1.2, 1.4)
2. UI exibe tarefa criada (1.3)
3. Rejeição de entrada inválida (consolida 2.1, 2.2)
4. UI exibe erro de validação (2.3)
5. Listagem retorna todas as tarefas (3.2)
6. UI renderiza tarefas com dados completos (3.3)
7. Exclusão remove tarefa do sistema (consolida 4.1, 4.2)
8. UI remove tarefa excluída (4.3)
9. Exclusão de ID inexistente retorna 404 (4.4)
10. UI exibe erro de exclusão (4.5)
11. UI tem botão de exclusão para cada tarefa (5.3)
12. API responde com JSON e CORS (consolida 6.4, 6.5)

### Property 1: Criação de tarefa válida

*For any* valid task title (non-empty, containing at least one non-whitespace character), when a POST request is made to /tasks, the API SHALL return status 201, generate a unique UUID v4 identifier, and return a task object containing both the generated id and the provided title.

**Validates: Requirements 1.1, 1.2, 1.4**

### Property 2: UI exibe tarefa criada

*For any* task created through the web interface with a valid title, the task SHALL appear in the displayed task list with its title visible.

**Validates: Requirements 1.3**

### Property 3: Rejeição de entrada inválida

*For any* input string consisting only of whitespace characters (spaces, tabs, newlines) or empty string, when a POST request is made to /tasks, the API SHALL return status 400 with a JSON response containing an "error" field with a descriptive message.

**Validates: Requirements 2.1, 2.2, 2.4**

### Property 4: UI exibe erro de validação

*For any* validation failure when creating a task through the web interface, an error message SHALL be displayed to the user in the message area.

**Validates: Requirements 2.3**

### Property 5: Listagem retorna todas as tarefas

*For any* system state containing N tasks (where N ≥ 0), when a GET request is made to /tasks, the API SHALL return status 200 with a JSON array containing exactly N task objects, each with id and title fields.

**Validates: Requirements 3.2, 3.4**

### Property 6: UI renderiza tarefas com dados completos

*For any* task returned by the API, the web interface SHALL render it with the title text visible and the id stored in a data attribute.

**Validates: Requirements 3.3**

### Property 7: Exclusão remove tarefa do sistema

*For any* existing task with id X, when a DELETE request is made to /tasks/X, the API SHALL return status 200 or 204, and subsequent GET requests to /tasks SHALL NOT include a task with id X.

**Validates: Requirements 4.1, 4.2**

### Property 8: UI remove tarefa excluída

*For any* task displayed in the web interface, when the user clicks the delete button for that task, the task element SHALL be removed from the DOM.

**Validates: Requirements 4.3**

### Property 9: Exclusão de ID inexistente retorna 404

*For any* valid UUID that does not correspond to an existing task, when a DELETE request is made to /tasks/{id}, the API SHALL return status 404.

**Validates: Requirements 4.4**

### Property 10: UI exibe erro de exclusão

*For any* failed delete operation through the web interface (such as attempting to delete a non-existent task), an error message SHALL be displayed to the user.

**Validates: Requirements 4.5**

### Property 11: Cada tarefa tem botão de exclusão

*For any* task rendered in the web interface task list, the task element SHALL contain a delete button.

**Validates: Requirements 5.3**

### Property 12: API responde com JSON e CORS

*For any* valid API request (GET, POST, or DELETE to /tasks endpoints), the response SHALL include Content-Type header set to application/json, a valid JSON body, and Access-Control-Allow-Origin header.

**Validates: Requirements 6.4, 6.5**

## Error Handling

### Backend Error Scenarios

#### 1. Validação de Entrada Inválida

**Cenário**: Título vazio ou apenas espaços
**Response**:
```json
HTTP 400 Bad Request
{
  "error": "O título da tarefa não pode estar vazio"
}
```

**Tratamento no Código**:
```python
@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    title = data.get('title', '')
    
    is_valid, error_message = validate_title(title)
    if not is_valid:
        return jsonify({"error": error_message}), 400
    
    # Criar tarefa...
```

#### 2. Tarefa Não Encontrada

**Cenário**: DELETE com ID inexistente
**Response**:
```json
HTTP 404 Not Found
{
  "error": "Tarefa não encontrada"
}
```

**Tratamento no Código**:
```python
@app.route('/tasks/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    success = remove_task(task_id)
    if not success:
        return jsonify({"error": "Tarefa não encontrada"}), 404
    
    return jsonify({"message": "Tarefa excluída com sucesso"}), 200
```

#### 3. JSON Malformado

**Cenário**: POST com corpo não-JSON ou JSON inválido
**Response**:
```json
HTTP 400 Bad Request
{
  "error": "Formato de dados inválido"
}
```

**Tratamento no Código**:
```python
@app.route('/tasks', methods=['POST'])
def create_task():
    try:
        data = request.get_json()
        if data is None:
            raise ValueError("No JSON data")
    except (ValueError, TypeError):
        return jsonify({"error": "Formato de dados inválido"}), 400
```

#### 4. Erros Não Tratados (500)

**Cenário**: Exceções inesperadas no código
**Response**:
```json
HTTP 500 Internal Server Error
{
  "error": "Erro interno do servidor"
}
```

**Tratamento Global**:
```python
@app.errorhandler(500)
def handle_server_error(error):
    app.logger.error(f'Erro interno: {error}')
    return jsonify({"error": "Erro interno do servidor"}), 500
```

### Frontend Error Handling

#### 1. Erro de Rede

**Cenário**: Backend não acessível
**Tratamento**:
```javascript
async function createTask(title) {
  try {
    const response = await fetch(`${API_BASE_URL}/tasks`, {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ title })
    });
    
    if (!response.ok) {
      throw new Error('Erro na comunicação com o servidor');
    }
    
    return await response.json();
  } catch (error) {
    showMessage('Erro ao conectar com o servidor. Verifique sua conexão.', 'error');
    console.error('Network error:', error);
    return null;
  }
}
```

#### 2. Resposta de Erro da API

**Cenário**: API retorna 400/404
**Tratamento**:
```javascript
async function handleSubmit(event) {
  event.preventDefault();
  const title = document.getElementById('task-input').value;
  
  const response = await fetch(`${API_BASE_URL}/tasks`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({ title })
  });
  
  const data = await response.json();
  
  if (!response.ok) {
    // API retornou erro (400, 404, etc)
    showMessage(data.error || 'Erro ao criar tarefa', 'error');
    return;
  }
  
  // Sucesso
  renderTask(data);
  clearForm();
  showMessage('Tarefa criada com sucesso!', 'success');
}
```

#### 3. Validação Local

**Cenário**: Validação antes de enviar ao backend
**Tratamento**:
```javascript
function handleSubmit(event) {
  event.preventDefault();
  const title = document.getElementById('task-input').value;
  
  // Validação local
  if (!validateInput(title)) {
    showMessage('Por favor, digite um título válido', 'error');
    return;
  }
  
  // Continuar com envio ao backend...
}
```

### Estratégia de Logging

**Backend (Flask)**:
```python
import logging

# Configuração
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Uso
@app.route('/tasks', methods=['POST'])
def create_task():
    logger.info('Requisição de criação de tarefa recebida')
    # ...
    logger.info(f'Tarefa criada: {task_id}')
```

**Frontend (Console)**:
```javascript
// Desenvolvimento: logs detalhados
console.log('Carregando tarefas...');
console.error('Erro ao criar tarefa:', error);

// Produção: usar ferramenta de error tracking (ex: Sentry)
```

## Testing Strategy

### 1. Testes End-to-End com Cypress

**Propósito**: Validar fluxos completos de usuário através da interface web

**Framework**: Cypress 13+ ([documentação oficial](https://docs.cypress.io/))

**Configuração** (`cypress.config.js`):
```javascript
const { defineConfig } = require('cypress')

module.exports = defineConfig({
  e2e: {
    baseUrl: 'http://localhost:5000',
    viewportWidth: 1280,
    viewportHeight: 720,
    video: false,
    screenshotOnRunFailure: true,
    setupNodeEvents(on, config) {
      // Eventos customizados
    }
  }
})
```

**Estrutura de Testes**:

```
cypress/
├── e2e/
│   ├── 01-criar-tarefa.cy.js        # Property 1, 2
│   ├── 02-validacao-entrada.cy.js   # Property 3, 4
│   ├── 03-listar-tarefas.cy.js      # Property 5, 6
│   ├── 04-excluir-tarefa.cy.js      # Property 7, 8, 9, 10, 11
│   └── 05-comunicacao-api.cy.js     # Property 12
├── fixtures/
│   └── tasks.json                    # Dados de teste
└── support/
    ├── commands.js                   # Comandos customizados
    └── e2e.js                        # Setup global
```

**Property-Based Testing com Cypress**:

Embora Cypress seja tradicionalmente usado para testes example-based, podemos implementar testes property-based gerando múltiplas entradas aleatórias:

```javascript
// cypress/e2e/01-criar-tarefa.cy.js

/**
 * Feature: gerenciador-tarefas, Property 1: Criação de tarefa válida
 * For any valid task title, API SHALL return 201 with unique UUID and task data
 */
describe('Property 1: Criação de tarefa válida', () => {
  beforeEach(() => {
    cy.visit('/')
    // Limpar estado do backend
    cy.request('DELETE', 'http://localhost:5000/reset-for-testing')
  })

  it('cria tarefas com 100 títulos válidos aleatórios', () => {
    // Mínimo de 100 iterações para property testing
    const iterations = 100
    const createdIds = []

    for (let i = 0; i < iterations; i++) {
      // Gerar título válido aleatório
      const title = generateValidTitle()
      
      cy.request('POST', '/tasks', { title })
        .then((response) => {
          // Verificar status 201
          expect(response.status).to.eq(201)
          
          // Verificar estrutura da resposta
          expect(response.body).to.have.property('id')
          expect(response.body).to.have.property('title', title)
          
          // Verificar formato UUID v4
          expect(response.body.id).to.match(
            /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i
          )
          
          // Verificar unicidade do ID
          expect(createdIds).to.not.include(response.body.id)
          createdIds.push(response.body.id)
        })
    }
  })
})

// Gerador de títulos válidos
function generateValidTitle() {
  const templates = [
    () => `Tarefa ${Math.random().toString(36).substring(7)}`,
    () => `${faker.hacker.verb()} ${faker.hacker.noun()}`,
    () => faker.lorem.sentence(),
    () => `Task with emoji ${getRandomEmoji()}`,
    () => `   ${faker.lorem.words(3)}   `, // Com espaços nas bordas
  ]
  
  const template = templates[Math.floor(Math.random() * templates.length)]
  return template()
}
```

**Teste de Validação com Whitespace Variations**:

```javascript
// cypress/e2e/02-validacao-entrada.cy.js

/**
 * Feature: gerenciador-tarefas, Property 3: Rejeição de entrada inválida
 * For any whitespace-only or empty string, API SHALL return 400 with error message
 */
describe('Property 3: Rejeição de entrada inválida', () => {
  it('rejeita 100 variações de strings inválidas', () => {
    const iterations = 100

    for (let i = 0; i < iterations; i++) {
      const invalidTitle = generateInvalidTitle()
      
      cy.request({
        method: 'POST',
        url: '/tasks',
        body: { title: invalidTitle },
        failOnStatusCode: false
      }).then((response) => {
        // Verificar status 400
        expect(response.status).to.eq(400)
        
        // Verificar presença de mensagem de erro
        expect(response.body).to.have.property('error')
        expect(response.body.error).to.be.a('string')
        expect(response.body.error.length).to.be.greaterThan(0)
      })
    }
  })
})

// Gerador de títulos inválidos (whitespace-only)
function generateInvalidTitle() {
  const whitespaceChars = [' ', '\t', '\n', '\r']
  const length = Math.floor(Math.random() * 20) // 0 a 20 caracteres
  
  if (length === 0) return ''
  
  let result = ''
  for (let i = 0; i < length; i++) {
    result += whitespaceChars[Math.floor(Math.random() * whitespaceChars.length)]
  }
  
  return result
}
```

**Teste de Listagem com Quantidade Variável**:

```javascript
// cypress/e2e/03-listar-tarefas.cy.js

/**
 * Feature: gerenciador-tarefas, Property 5: Listagem retorna todas as tarefas
 * For any system state with N tasks, GET /tasks SHALL return 200 with exactly N tasks
 */
describe('Property 5: Listagem retorna todas as tarefas', () => {
  beforeEach(() => {
    cy.request('DELETE', '/reset-for-testing')
  })

  it('lista corretamente com quantidade aleatória de tarefas', () => {
    // Testar com 0 a 100 tarefas
    const numTasks = Math.floor(Math.random() * 101)
    const createdTasks = []

    // Criar N tarefas
    for (let i = 0; i < numTasks; i++) {
      const title = `Task ${i + 1} - ${Math.random().toString(36).substring(7)}`
      cy.request('POST', '/tasks', { title })
        .then((response) => {
          createdTasks.push(response.body)
        })
    }

    // Listar e verificar
    cy.request('GET', '/tasks')
      .then((response) => {
        expect(response.status).to.eq(200)
        expect(response.body).to.be.an('array')
        expect(response.body.length).to.eq(numTasks)
        
        // Verificar que todas as tarefas criadas estão presentes
        createdTasks.forEach((task) => {
          const found = response.body.find(t => t.id === task.id)
          expect(found).to.exist
          expect(found.title).to.eq(task.title)
        })
      })
  })
})
```

**Comandos Customizados** (`cypress/support/commands.js`):

```javascript
// Comando para criar tarefa com verificação
Cypress.Commands.add('createTask', (title) => {
  cy.request('POST', '/tasks', { title }).then((response) => {
    expect(response.status).to.eq(201)
    return cy.wrap(response.body)
  })
})

// Comando para resetar estado do backend
Cypress.Commands.add('resetBackend', () => {
  cy.request('DELETE', '/reset-for-testing')
})

// Comando para verificar elemento de mensagem
Cypress.Commands.add('checkMessage', (expectedText, type = 'success') => {
  cy.get('#message')
    .should('be.visible')
    .and('have.class', type)
    .and('contain', expectedText)
})
```

### 2. Testes Unitários

**Propósito**: Testar funções isoladas de validação e lógica de negócio

**Framework**: pytest (Python) + Jest (JavaScript)

**Backend Unit Tests** (Python - pytest):

```python
# tests/test_validation.py

"""
Testes unitários para validação de entrada
Complementam property tests com casos específicos
"""

def test_validate_title_with_valid_string():
    """Exemplo: título válido simples"""
    is_valid, error = validate_title("Comprar leite")
    assert is_valid is True
    assert error == ""

def test_validate_title_with_empty_string():
    """Exemplo: string vazia"""
    is_valid, error = validate_title("")
    assert is_valid is False
    assert "vazio" in error.lower()

def test_validate_title_with_only_spaces():
    """Exemplo: apenas espaços"""
    is_valid, error = validate_title("   ")
    assert is_valid is False
    assert "vazio" in error.lower()

def test_validate_title_with_unicode():
    """Exemplo: caracteres Unicode"""
    is_valid, error = validate_title("Tarefa com émojis 🎉")
    assert is_valid is True
```

**Frontend Unit Tests** (JavaScript - Jest):

```javascript
// static/js/app.test.js

/**
 * Testes unitários para funções de validação frontend
 * Exemplo-based tests para lógica isolada
 */

describe('validateInput', () => {
  test('aceita título válido simples', () => {
    expect(validateInput('Comprar pão')).toBe(true)
  })

  test('rejeita string vazia', () => {
    expect(validateInput('')).toBe(false)
  })

  test('rejeita apenas espaços', () => {
    expect(validateInput('   ')).toBe(false)
  })

  test('aceita título com espaços nas bordas', () => {
    expect(validateInput('  Título válido  ')).toBe(true)
  })
})
```

### 3. Estratégia de Execução

**Desenvolvimento Local**:
```bash
# Backend - iniciar servidor
$ python app.py

# Terminal separado - executar testes Cypress
$ npx cypress open          # Modo interativo (desenvolvimento)
$ npx cypress run           # Modo headless (CI)

# Executar testes unitários
$ pytest tests/             # Backend
$ npm test                  # Frontend
```

**Configuração Mínima de Iterações**:
- **Property tests**: 100 iterações mínimas por propriedade
- **Example tests**: 1 execução por cenário específico
- Cada teste property-based deve incluir comentário com tag:
  ```javascript
  /**
   * Feature: gerenciador-tarefas, Property N: [descrição]
   */
  ```

**Integração Contínua** (futuro):
```yaml
# .github/workflows/test.yml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          npm install
      - name: Start backend
        run: python app.py &
      - name: Run Cypress
        run: npx cypress run
      - name: Run unit tests
        run: pytest
```

### 4. Cobertura e Qualidade

**Métricas de Qualidade**:
- Todas as 12 propriedades devem ter testes property-based
- Cada property test deve executar mínimo 100 iterações
- Testes example-based para casos de borda específicos
- Cobertura mínima de código: 80% (medida com coverage.py para backend)

**Priorização de Testes**:
1. **Alta prioridade**: Properties 1, 3, 5, 7 (operações CRUD principais)
2. **Média prioridade**: Properties 2, 4, 6, 8, 11 (UI e feedback)
3. **Baixa prioridade**: Properties 9, 10, 12 (casos de erro e infraestrutura)

**Geração de Dados de Teste**:
- Usar biblioteca Faker.js para dados variados em Cypress
- Gerar edge cases: strings vazias, muito longas, Unicode, caracteres especiais
- Testar limites: 0 tarefas, 1 tarefa, 100 tarefas

