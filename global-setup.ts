// global-setup.ts
async function globalSetup() {
  // @ts-ignore
  const fs = require('fs');
  fs.rmSync('./allure-results', { recursive: true, force: true });
}

export default globalSetup;
