# Implementation Plan: Gerenciador de Tarefas

## Overview

Este plano decompõe a implementação do Gerenciador de Tarefas em tarefas incrementais e testáveis. A abordagem segue uma ordem lógica que permite validação progressiva: primeiro estabelece a infraestrutura básica, depois implementa funcionalidades principais (criar, listar, excluir), e finalmente adiciona camadas de validação e testes property-based com Cypress.

**Estratégia de Implementação:**
- **Fase 1**: Setup e estrutura básica (Tasks 1-2)
- **Fase 2**: Funcionalidade core do backend (Tasks 3-4)
- **Fase 3**: Interface frontend (Tasks 5-6)
- **Fase 4**: Integração e testes end-to-end (Tasks 7-8)
- **Fase 5**: Validação e testes property-based (Tasks 9-10)

Cada task é autocontida e pode ser validada individualmente antes de prosseguir para a próxima.

## Tasks

- [x] 1. Setup do ambiente e estrutura inicial do projeto
  - Criar estrutura de diretórios conforme design (static/, static/js/, static/css/, tests/)
  - Criar arquivo `requirements.txt` com Flask e Flask-CORS
  - Criar `package.json` com Cypress como dependência de desenvolvimento
  - Criar arquivo base `app.py` com importações Flask
  - Configurar CORS no Flask para permitir requisições do frontend
  - Criar arquivo `.gitignore` para Python e Node.js
  - _Requirements: 6.5_

- [x] 2. Implementar camada de dados em memória
  - [x] 2.1 Criar estrutura de dados global para armazenar tarefas (lista de dicionários)
    - Implementar variável global `tasks = []` em app.py
    - _Requirements: 1.1_
  
  - [x] 2.2 Implementar função `create_task(title: str) -> dict`
    - Gerar UUID v4 único usando biblioteca uuid
    - Retornar dicionário com campos `id` e `title`
    - Adicionar tarefa à lista global
    - _Requirements: 1.1, 1.4_
  
  - [x] 2.3 Implementar função `get_all_tasks() -> list`
    - Retornar cópia da lista de tarefas
    - _Requirements: 3.2_
  
  - [x] 2.4 Implementar função `delete_task(task_id: str) -> bool`
    - Buscar tarefa por ID na lista
    - Remover tarefa se encontrada
    - Retornar True se removido, False se não encontrado
    - _Requirements: 4.1_
  
  - [x] 2.5 Implementar função `find_task_by_id(task_id: str) -> dict | None`
    - Buscar e retornar tarefa com ID correspondente
    - Retornar None se não encontrada
    - _Requirements: 4.4_

- [x] 3. Implementar endpoint POST /tasks (criar tarefa)
  - [x] 3.1 Criar rota Flask POST /tasks
    - Extrair JSON do request body
    - Chamar `create_task()` com o título fornecido
    - Retornar JSON com status 201 Created
    - Incluir campos `id` e `title` na resposta
    - _Requirements: 1.1, 1.2, 6.1, 6.4_
  
  - [ ]* 3.2 Adicionar tratamento de erro para JSON malformado
    - Capturar exceções de parsing JSON
    - Retornar status 400 com mensagem de erro descritiva
    - _Requirements: 6.4_

- [ ] 4. Implementar endpoints GET e DELETE
  - [-] 4.1 Criar rota Flask GET /tasks
    - Chamar `get_all_tasks()`
    - Retornar JSON array com status 200 OK
    - Retornar array vazio se não houver tarefas
    - _Requirements: 3.1, 3.2, 3.4, 6.2, 6.4_
  
  - [-] 4.2 Criar rota Flask DELETE /tasks/<task_id>
    - Capturar task_id da URL
    - Chamar `delete_task(task_id)`
    - Retornar 200 OK com mensagem de sucesso se removido
    - Retornar 404 Not Found se tarefa não existir
    - _Requirements: 4.1, 4.2, 4.4, 6.3, 6.4_

- [~] 5. Checkpoint - Backend API funcional
  - Testar manualmente os três endpoints usando curl ou Postman
  - Verificar que POST cria tarefas, GET lista, DELETE remove
  - Verificar que IDs gerados são UUIDs válidos
  - Ensure all basic API operations work, ask the user if questions arise.

- [ ] 6. Criar interface HTML estática
  - [~] 6.1 Criar arquivo `static/index.html` com estrutura semântica
    - Adicionar elemento `<main>` com classe container
    - Criar `<h1>` com título "Gerenciador de Tarefas"
    - Criar `<form id="task-form">` com input text e botão submit
    - Adicionar `<div id="message" class="hidden">` para feedback
    - Criar `<ul id="task-list">` vazio para lista de tarefas
    - _Requirements: 5.1, 5.2_
  
  - [~] 6.2 Criar arquivo `static/css/styles.css` com estilos básicos
    - Estilizar container, form, input, buttons
    - Definir classes para mensagens de sucesso e erro
    - Adicionar classe `.hidden` com `display: none`
    - Estilizar lista de tarefas e botões de exclusão
    - Incluir estados hover e focus para acessibilidade
    - _Requirements: 5.1, 5.2, 5.3_
  
  - [~] 6.3 Configurar Flask para servir arquivos estáticos
    - Criar rota raiz `/` que retorna `static/index.html`
    - Configurar pasta static no Flask app
    - _Requirements: 5.1_

- [ ] 7. Implementar lógica JavaScript do frontend
  - [~] 7.1 Criar arquivo `static/js/app.js` com inicialização
    - Adicionar listener `DOMContentLoaded`
    - Definir constante `API_BASE_URL = 'http://localhost:5000'`
    - Chamar função `loadTasks()` na inicialização
    - Configurar event listener para submit do formulário
    - _Requirements: 3.1, 6.4_
  
  - [~] 7.2 Implementar função `fetchTasks()` para listar tarefas
    - Fazer GET request para `/tasks`
    - Retornar array de tarefas parseado do JSON
    - Tratar erros de rede com try/catch
    - _Requirements: 3.1, 3.2_
  
  - [~] 7.3 Implementar função `createTask(title)` para criar tarefa
    - Fazer POST request para `/tasks` com JSON `{title: ...}`
    - Retornar objeto tarefa criada
    - Tratar erros HTTP (status != 2xx)
    - _Requirements: 1.1, 1.2_
  
  - [~] 7.4 Implementar função `deleteTask(id)` para excluir tarefa
    - Fazer DELETE request para `/tasks/{id}`
    - Retornar boolean indicando sucesso
    - Tratar erro 404 (tarefa não encontrada)
    - _Requirements: 4.1, 4.2, 4.4_
  
  - [~] 7.5 Implementar função `renderTask(task)` para exibir tarefa na DOM
    - Criar elemento `<li>` com data-id
    - Adicionar `<span>` com título da tarefa
    - Adicionar botão "Excluir" com event listener
    - Anexar elemento à lista `#task-list`
    - _Requirements: 1.3, 3.3, 5.3_
  
  - [~] 7.6 Implementar função `showMessage(text, type)` para feedback visual
    - Exibir mensagem no elemento `#message`
    - Aplicar classe CSS baseada no tipo (success/error)
    - Auto-ocultar mensagem após 3 segundos
    - _Requirements: 2.3, 4.5, 5.4_
  
  - [~] 7.7 Implementar handler `handleSubmit()` para criação de tarefa
    - Prevenir comportamento padrão do form
    - Capturar valor do input
    - Chamar `createTask()` com título
    - Renderizar tarefa criada na DOM
    - Limpar input e mostrar mensagem de sucesso
    - Tratar erros e exibir mensagem apropriada
    - _Requirements: 1.3, 2.3, 5.5_
  
  - [~] 7.8 Implementar handler `handleDelete(id)` para exclusão de tarefa
    - Chamar `deleteTask(id)`
    - Remover elemento da DOM se sucesso
    - Mostrar mensagem de feedback
    - Tratar erro 404 e exibir mensagem apropriada
    - _Requirements: 4.3, 4.5, 5.5_

- [ ] 8. Implementar validação de entrada
  - [~] 8.1 Criar função `validate_title(title: str) -> tuple[bool, str]` no backend
    - Verificar se título não é None
    - Verificar se título não é string vazia
    - Verificar se título não contém apenas whitespace usando `.strip()`
    - Retornar tupla `(True, "")` se válido
    - Retornar tupla `(False, "mensagem de erro")` se inválido
    - _Requirements: 2.1, 2.4_
  
  - [~] 8.2 Integrar validação no endpoint POST /tasks
    - Chamar `validate_title()` antes de criar tarefa
    - Retornar status 400 Bad Request se inválido
    - Incluir mensagem de erro da validação no JSON de resposta
    - _Requirements: 2.1, 2.2_
  
  - [~] 8.3 Implementar validação local no frontend JavaScript
    - Criar função `validateInput(title)` que checa `.trim().length > 0`
    - Chamar validação antes de fazer POST ao backend
    - Exibir mensagem de erro local se inválido
    - Prevenir envio de requisição se entrada inválida
    - _Requirements: 2.3_

- [~] 9. Checkpoint - Aplicação completa funcionando
  - Testar fluxo completo: criar, listar, excluir tarefas via interface
  - Verificar validação: tentar criar tarefa vazia/apenas espaços
  - Verificar tratamento de erros: tentar excluir tarefa inexistente
  - Verificar feedback visual: mensagens de sucesso e erro
  - Ensure all features work end-to-end, ask the user if questions arise.

- [ ] 10. Setup de testes Cypress
  - [~] 10.1 Configurar Cypress no projeto
    - Criar arquivo `cypress.config.js` com baseUrl e configurações
    - Criar estrutura de pastas cypress/e2e/, cypress/fixtures/, cypress/support/
    - Configurar viewport, video, e screenshot settings
    - _Requirements: testing infrastructure_
  
  - [~] 10.2 Criar comandos customizados Cypress
    - Implementar comando `cy.createTask(title)` para criar tarefa via API
    - Implementar comando `cy.resetBackend()` para limpar estado
    - Implementar comando `cy.checkMessage(text, type)` para verificar mensagens
    - Adicionar comandos em `cypress/support/commands.js`
    - _Requirements: testing utilities_
  
  - [~] 10.3 Implementar endpoint auxiliar DELETE /reset-for-testing no backend
    - Criar rota que limpa a lista de tarefas
    - Usar apenas em ambiente de teste (verificar flag ou env var)
    - Retornar 200 OK após limpar
    - _Requirements: testing infrastructure_

- [ ] 11. Implementar testes property-based com Cypress
  - [ ]* 11.1 Teste Property 1: Criação de tarefa válida
    - **Property 1: For any valid task title, API SHALL return 201 with unique UUID**
    - **Validates: Requirements 1.1, 1.2, 1.4**
    - Criar arquivo `cypress/e2e/01-criar-tarefa.cy.js`
    - Implementar função `generateValidTitle()` com múltiplos templates
    - Executar 100 iterações criando tarefas com títulos aleatórios
    - Verificar status 201, formato UUID v4, unicidade de IDs
  
  - [ ]* 11.2 Teste Property 2: UI exibe tarefa criada
    - **Property 2: For any task created via UI, task SHALL appear in list**
    - **Validates: Requirements 1.3**
    - Adicionar teste em `01-criar-tarefa.cy.js`
    - Gerar 50 tarefas via formulário com títulos aleatórios
    - Verificar que cada uma aparece na lista renderizada
  
  - [ ]* 11.3 Teste Property 3: Rejeição de entrada inválida
    - **Property 3: For any whitespace-only string, API SHALL return 400**
    - **Validates: Requirements 2.1, 2.2, 2.4**
    - Criar arquivo `cypress/e2e/02-validacao-entrada.cy.js`
    - Implementar função `generateInvalidTitle()` gerando whitespace variations
    - Executar 100 iterações com strings inválidas
    - Verificar status 400 e presença de campo `error` na resposta
  
  - [ ]* 11.4 Teste Property 4: UI exibe erro de validação
    - **Property 4: For any validation failure via UI, error message SHALL appear**
    - **Validates: Requirements 2.3**
    - Adicionar teste em `02-validacao-entrada.cy.js`
    - Gerar 30 entradas inválidas e submeter via formulário
    - Verificar que elemento de mensagem de erro é exibido
  
  - [ ]* 11.5 Teste Property 5: Listagem retorna todas as tarefas
    - **Property 5: For any N tasks, GET /tasks SHALL return 200 with exactly N tasks**
    - **Validates: Requirements 3.2, 3.4**
    - Criar arquivo `cypress/e2e/03-listar-tarefas.cy.js`
    - Gerar quantidade aleatória de tarefas (0 a 100)
    - Verificar que GET retorna exatamente N tarefas
    - Verificar que cada tarefa criada está na resposta
  
  - [ ]* 11.6 Teste Property 6: UI renderiza tarefas com dados completos
    - **Property 6: For any task from API, UI SHALL render with title and id**
    - **Validates: Requirements 3.3**
    - Adicionar teste em `03-listar-tarefas.cy.js`
    - Criar 50 tarefas com dados aleatórios
    - Verificar que cada elemento da lista contém título visível e data-id
  
  - [ ]* 11.7 Teste Property 7: Exclusão remove tarefa do sistema
    - **Property 7: For any existing task, DELETE SHALL return 200/204 and remove it**
    - **Validates: Requirements 4.1, 4.2**
    - Criar arquivo `cypress/e2e/04-excluir-tarefa.cy.js`
    - Criar 50 tarefas aleatórias
    - Excluir cada uma e verificar que GET não a retorna mais
    - Verificar status 200 ou 204
  
  - [ ]* 11.8 Teste Property 8: UI remove tarefa excluída
    - **Property 8: For any task in UI, clicking delete SHALL remove from DOM**
    - **Validates: Requirements 4.3**
    - Adicionar teste em `04-excluir-tarefa.cy.js`
    - Criar 30 tarefas via UI
    - Clicar em botão excluir de cada uma
    - Verificar que elemento é removido da DOM
  
  - [ ]* 11.9 Teste Property 9: Exclusão de ID inexistente retorna 404
    - **Property 9: For any non-existent UUID, DELETE SHALL return 404**
    - **Validates: Requirements 4.4**
    - Adicionar teste em `04-excluir-tarefa.cy.js`
    - Gerar 100 UUIDs válidos aleatórios não criados
    - Tentar excluir cada um
    - Verificar resposta 404
  
  - [ ]* 11.10 Teste Property 10: UI exibe erro de exclusão
    - **Property 10: For any failed delete via UI, error message SHALL appear**
    - **Validates: Requirements 4.5**
    - Adicionar teste em `04-excluir-tarefa.cy.js`
    - Criar tarefa, excluir via API, tentar excluir via UI
    - Verificar que mensagem de erro é exibida
  
  - [ ]* 11.11 Teste Property 11: Cada tarefa tem botão de exclusão
    - **Property 11: For any task in UI list, delete button SHALL exist**
    - **Validates: Requirements 5.3**
    - Adicionar teste em `03-listar-tarefas.cy.js`
    - Criar quantidade aleatória de tarefas (1 a 50)
    - Verificar que cada `<li>` contém botão com classe `.delete-btn`
  
  - [ ]* 11.12 Teste Property 12: API responde com JSON e CORS
    - **Property 12: For any API request, response SHALL have JSON and CORS headers**
    - **Validates: Requirements 6.4, 6.5**
    - Criar arquivo `cypress/e2e/05-comunicacao-api.cy.js`
    - Fazer requisições GET, POST, DELETE
    - Verificar header `Content-Type: application/json`
    - Verificar header `Access-Control-Allow-Origin`
    - Verificar que corpo da resposta é JSON válido

- [ ]* 12. Implementar testes example-based para casos específicos
  - [ ]* 12.1 Teste: Listar tarefas com sistema vazio
    - Adicionar em `03-listar-tarefas.cy.js`
    - Verificar que GET /tasks retorna 200 com array vazio
    - _Requirements: 3.4_
  
  - [ ]* 12.2 Teste: Formulário HTML possui elementos necessários
    - Adicionar em `01-criar-tarefa.cy.js`
    - Verificar presença de form, input, botão submit
    - _Requirements: 5.1, 5.2_
  
  - [ ]* 12.3 Teste: Endpoints disponíveis (não retornam 404/405)
    - Adicionar em `05-comunicacao-api.cy.js`
    - Verificar POST /tasks não retorna 404/405
    - Verificar GET /tasks não retorna 404/405
    - Verificar DELETE /tasks/{id} não retorna 405
    - _Requirements: 6.1, 6.2, 6.3_
  
  - [ ]* 12.4 Teste: Validação com casos específicos de whitespace
    - Adicionar em `02-validacao-entrada.cy.js`
    - Testar casos específicos: "", "   ", "\t", "\n", "\t\n  "
    - _Requirements: 2.4_

- [~] 13. Final checkpoint - Sistema completo com testes
  - Executar todos os testes Cypress em modo headless
  - Verificar que todos os 12 property tests passam (100+ iterações cada)
  - Verificar que todos os example tests passam
  - Revisar logs do backend para erros não tratados
  - Ensure all tests pass and application is fully functional, ask the user if questions arise.

- [ ] 14. Documentação e refinamentos finais
  - [~] 14.1 Atualizar README.md com instruções de instalação e uso
    - Adicionar seção de pré-requisitos (Python 3.11+, Node.js)
    - Documentar comandos de setup (pip install, npm install)
    - Documentar como executar o servidor (python app.py)
    - Documentar como executar testes (npx cypress run)
    - Incluir screenshots da interface (opcional)
  
  - [~] 14.2 Adicionar comentários e docstrings no código
    - Adicionar docstrings em funções Python
    - Adicionar JSDoc comments em funções JavaScript principais
    - Documentar formato de dados esperados nas APIs
  
  - [~] 14.3 Revisão de segurança e boas práticas
    - Verificar que endpoint de reset está protegido (apenas em teste)
    - Adicionar validação de tipos no backend
    - Verificar sanitização de entrada (prevenção de XSS)
    - Adicionar rate limiting básico (opcional, para aprendizado)

## Notes

- **Tasks marcadas com `*` são opcionais** e podem ser puladas para MVP mais rápido. Incluem principalmente testes property-based e refinamentos.
- **Checkpoints (Tasks 5, 9, 13)** são pontos de validação manual onde o desenvolvedor deve testar o sistema antes de continuar.
- **Ordem de implementação**: As tasks estão organizadas em ordem lógica de dependência. Recomenda-se seguir a sequência para garantir validação incremental.
- **Testes property-based**: Cada propriedade do design tem sua própria sub-task com mínimo de 100 iterações. Isso garante cobertura robusta de casos de borda.
- **Rastreabilidade**: Cada task referencia os requisitos específicos que implementa (formato `_Requirements: X.Y_`), permitindo auditoria de cobertura.
- **Testing-first mindset**: Embora testes sejam opcionais (*), eles fornecem validação automatizada valiosa e servem como documentação viva do comportamento esperado.
- **Ambiente de desenvolvimento**: O projeto assume Python 3.11+ e Node.js 18+ instalados. Flask development server é suficiente para fins educacionais.
- **Persistência de dados**: A implementação usa armazenamento em memória conforme design. Dados são perdidos ao reiniciar o servidor (trade-off aceitável para projeto educacional).
- **Próximos passos após conclusão**: Após implementar todas as tasks, o sistema estará completo e funcional. Possíveis extensões futuras incluem: persistência em banco de dados, autenticação de usuários, edição de tarefas, priorização de tarefas.

## Task Dependency Graph

```json
{
  "waves": [
    { "id": 0, "tasks": ["1"] },
    { "id": 1, "tasks": ["2.1", "2.2", "2.3", "2.4", "2.5"] },
    { "id": 2, "tasks": ["3.1"] },
    { "id": 3, "tasks": ["3.2", "4.1", "4.2"] },
    { "id": 4, "tasks": ["5"] },
    { "id": 5, "tasks": ["6.1", "6.2"] },
    { "id": 6, "tasks": ["6.3"] },
    { "id": 7, "tasks": ["7.1", "7.2", "7.3", "7.4", "7.5", "7.6"] },
    { "id": 8, "tasks": ["7.7", "7.8"] },
    { "id": 9, "tasks": ["8.1"] },
    { "id": 10, "tasks": ["8.2", "8.3"] },
    { "id": 11, "tasks": ["9"] },
    { "id": 12, "tasks": ["10.1", "10.2"] },
    { "id": 13, "tasks": ["10.3"] },
    { "id": 14, "tasks": ["11.1", "11.2", "11.3", "11.4", "11.5", "11.6"] },
    { "id": 15, "tasks": ["11.7", "11.8", "11.9", "11.10", "11.11", "11.12"] },
    { "id": 16, "tasks": ["12.1", "12.2", "12.3", "12.4"] },
    { "id": 17, "tasks": ["13"] },
    { "id": 18, "tasks": ["14.1", "14.2", "14.3"] }
  ]
}
```
