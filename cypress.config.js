const { defineConfig } = require('cypress')

module.exports = defineConfig({
  e2e: {
    // Base URL for the application
    baseUrl: 'http://localhost:5000',
    
    // Viewport configuration
    viewportWidth: 1280,
    viewportHeight: 720,
    
    // Video and screenshot settings
    video: false,
    screenshotOnRunFailure: true,
    
    // Test configuration
    defaultCommandTimeout: 10000,
    requestTimeout: 10000,
    
    setupNodeEvents(on, config) {
      // implement node event listeners here
    },
  },
})
