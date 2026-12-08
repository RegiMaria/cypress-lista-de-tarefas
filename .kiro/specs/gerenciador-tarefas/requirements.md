# Requirements Document

## Introduction

Este documento especifica os requisitos para um Gerenciador de Tarefas educacional. O sistema permitirá aos usuários criar, visualizar e excluir tarefas através de uma interface web, com validação de dados de entrada. O projeto tem propósito educacional e demonstra conceitos fundamentais de desenvolvimento web full-stack.

## Glossary

- **Task_Manager**: Sistema completo de gerenciamento de tarefas
- **API**: Interface REST no backend que processa requisições HTTP
- **Web_Interface**: Interface HTML/JavaScript que o usuário interage
- **Task**: Objeto contendo título e identificador único
- **Task_Title**: Texto descritivo da tarefa fornecido pelo usuário
- **Task_List**: Conjunto de todas as tarefas cadastradas no sistema
- **Empty_Title**: String vazia ou contendo apenas espaços em branco

## Requirements

### Requirement 1: Cadastrar Tarefa

**User Story:** Como usuário, eu quero cadastrar uma nova tarefa com um título, para que eu possa rastrear atividades que preciso realizar.

#### Acceptance Criteria

1. WHEN o usuário submete uma tarefa com um título válido, THE API SHALL criar a tarefa com um identificador único
2. WHEN a tarefa é criada com sucesso, THE API SHALL retornar status HTTP 201 e os dados da tarefa criada
3. WHEN a tarefa é criada, THE Web_Interface SHALL exibir a nova tarefa na lista de tarefas
4. THE Task SHALL conter um identificador único e o título fornecido pelo usuário

### Requirement 2: Validar Título da Tarefa

**User Story:** Como usuário, eu quero que o sistema impeça o cadastro de tarefas sem título, para que minha lista contenha apenas tarefas com descrições significativas.

#### Acceptance Criteria

1. IF o usuário submete uma tarefa com Empty_Title, THEN THE API SHALL rejeitar a requisição com status HTTP 400
2. WHEN a validação falha, THE API SHALL retornar uma mensagem de erro descritiva
3. WHEN a validação falha, THE Web_Interface SHALL exibir a mensagem de erro ao usuário
4. THE API SHALL considerar títulos contendo apenas espaços em branco como Empty_Title

### Requirement 3: Listar Tarefas

**User Story:** Como usuário, eu quero visualizar todas as minhas tarefas cadastradas, para que eu possa acompanhar o que preciso fazer.

#### Acceptance Criteria

1. WHEN o usuário acessa a interface, THE Web_Interface SHALL solicitar a lista de tarefas da API
2. WHEN a API recebe requisição de listagem, THE API SHALL retornar todas as tarefas cadastradas com status HTTP 200
3. THE Web_Interface SHALL exibir cada tarefa com seu título e identificador
4. WHEN não existem tarefas cadastradas, THE API SHALL retornar uma lista vazia com status HTTP 200

### Requirement 4: Excluir Tarefa

**User Story:** Como usuário, eu quero excluir tarefas que não são mais necessárias, para que minha lista permaneça organizada.

#### Acceptance Criteria

1. WHEN o usuário solicita exclusão de uma tarefa existente, THE API SHALL remover a tarefa do sistema
2. WHEN a tarefa é excluída com sucesso, THE API SHALL retornar status HTTP 200 ou 204
3. WHEN a exclusão é bem-sucedida, THE Web_Interface SHALL remover a tarefa da lista exibida
4. IF o usuário tenta excluir uma tarefa inexistente, THEN THE API SHALL retornar status HTTP 404
5. WHEN ocorre erro ao excluir, THE Web_Interface SHALL exibir mensagem de erro ao usuário

### Requirement 5: Interface Web Responsiva

**User Story:** Como usuário, eu quero uma interface simples e funcional, para que eu possa gerenciar minhas tarefas facilmente.

#### Acceptance Criteria

1. THE Web_Interface SHALL fornecer um formulário para entrada do título da tarefa
2. THE Web_Interface SHALL fornecer um botão para submeter novas tarefas
3. THE Web_Interface SHALL exibir um botão de exclusão para cada tarefa na lista
4. WHEN uma operação está em andamento, THE Web_Interface SHALL fornecer feedback visual ao usuário
5. THE Web_Interface SHALL atualizar a lista de tarefas após cada operação de criação ou exclusão

### Requirement 6: Comunicação API REST

**User Story:** Como desenvolvedor, eu quero uma API REST bem definida, para que o frontend e backend possam comunicar de forma padronizada.

#### Acceptance Criteria

1. THE API SHALL aceitar requisições POST em /tasks para criar tarefas
2. THE API SHALL aceitar requisições GET em /tasks para listar tarefas
3. THE API SHALL aceitar requisições DELETE em /tasks/{id} para excluir tarefas
4. THE API SHALL processar e retornar dados no formato JSON
5. THE API SHALL incluir cabeçalhos CORS apropriados para permitir requisições do frontend
