---
inclusion: fileMatch
fileMatchPattern: "cypress/**/*.js"
---
# Padrões de Automação Cypress
- **Seletores:** Nunca use classes CSS ou tags genéricas (`button`, `input`). Use exclusivamente atributos `data-cy="..."`.
- **Arquitetura:** Utilize **Page Object Model** em `cypress/support/pages/` para interações de tela e **App Actions** (`cy.request` em `cypress/support/commands.js`) para preparar massa de dados via API.
- **Esperas:** Nunca utilize `cy.wait(tempo_fixo)`. Sempre intercepte requisições com `cy.intercept().as()` e aguarde pelo alias.