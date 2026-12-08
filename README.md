# Gerenciador de tarefas em Python + Cypress

Projeto prático focado em *Auomação de testes funcionais E2E* para estudo de cypress sobre uma aplicação web
em python (flask), estruturado coma  metedologia *Spec-driven Development* Desenvo,vimento orintado a especificações
da **IDE Kiro**

# Tecnologias
- **Back-end + front-end**: Python + Flaks, HTML, JavaScript
- **Automação e testes**: Cypress (JavaScript)
- **Padrões de testes estudados**: App Actions (`cy.request`)
- **Fluxo de engenharia com IA:** Kiro IDE (*steering, hooks, spec*)


# Esttrutura do projeto
```
projeto-cypress/
│
├── .kiro/
│   ├── steering/
│   │   ├── stack.md
│   │   └── padroes-cypress.md
│   │
│   ├── specs/
│   │   └── gerenciador-tarefas/
│   │       ├── requirements.md
│   │       ├── design.md
│   │       └── tasks.md
│   │
│   └── hooks/
│       └── rodar-testes.kiro.hook
│
├── app.py
├── package.json
├── cypress.config.js
└── cypress/
    ├── e2e/
    └── support/
        └── pages/
            └── TarefasPage.js

```
