// ***********************************************
// This example commands.js shows you how to
// create various custom commands and overwrite
// existing commands.
//
// For more comprehensive examples of custom
// commands please read more here:
// https://on.cypress.io/custom-commands
// ***********************************************

/**
 * Custom command to create a task via API
 * @param {string} title - The title of the task to create
 * @returns {Cypress.Chainable} The created task object
 * 
 * @example
 * cy.createTask('Buy groceries').then((task) => {
 *   expect(task).to.have.property('id')
 * })
 */
Cypress.Commands.add('createTask', (title) => {
  cy.request('POST', '/tasks', { title }).then((response) => {
    expect(response.status).to.eq(201)
    return cy.wrap(response.body)
  })
})

/**
 * Custom command to reset backend state (for testing)
 * Clears all tasks from the system
 * 
 * @example
 * beforeEach(() => {
 *   cy.resetBackend()
 * })
 */
Cypress.Commands.add('resetBackend', () => {
  cy.request('DELETE', '/reset-for-testing')
})

/**
 * Custom command to verify message display
 * @param {string} expectedText - The text that should appear in the message
 * @param {string} type - The message type: 'success' or 'error'
 * 
 * @example
 * cy.checkMessage('Tarefa criada com sucesso!', 'success')
 */
Cypress.Commands.add('checkMessage', (expectedText, type = 'success') => {
  cy.get('#message')
    .should('be.visible')
    .and('have.class', type)
    .and('contain', expectedText)
})
