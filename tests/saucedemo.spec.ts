import {test, expect} from '@playwright/test';

test('Login with valid credentials', async ({ page }) => {
    await page.goto('https://www.saucedemo.com/');

    await page.fill('#user-name','standard_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');

    expect(page.url()).toBe('https://www.saucedemo.com/inventory.html');

});