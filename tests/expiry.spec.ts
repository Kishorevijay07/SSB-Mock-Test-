import { expect, test, type Page } from '@playwright/test';

const duration = 30 * 60 * 1000;

async function startMockAttempt(page: Page) {
  await page.goto('/');
  await page.getByRole('button', { name: 'Explore OIR practice' }).click();
  await page.getByRole('button', { name: /Mock Test Mode/ }).click();
  await page.getByRole('button', { name: 'Start Assessment' }).click();
  await expect(page.getByRole('heading', { name: 'Question 1 of 100' })).toBeVisible();
  await expect(page.locator('.timer')).toHaveText('30:00');
  await page.getByRole('radio', { name: 'A 5', exact: true }).check();
  await page.getByRole('button', { name: 'Next', exact: true }).click();
  await expect(page.getByRole('heading', { name: 'Question 2 of 100' })).toBeVisible();
}

async function expectExpiredResults(page: Page) {
  await expect(page.getByRole('heading', { name: 'Your results.' })).toBeVisible();
  await expect(page.locator('.score strong')).toHaveText('1/ 100');
  await expect(page.locator('.result-metrics')).toContainText('1Correct');
  await expect(page.locator('.result-metrics')).toContainText('99Unanswered');
  await expect(page.locator('.result-metrics')).toContainText('30:00');
  await expect(page.locator('.review-list button')).toHaveCount(100);
  await expect(page.getByRole('button', { name: 'Next', exact: true })).toHaveCount(0);
}

test('auto-submits the real bank while the attempt is open', async ({ page, isMobile }) => {
  const started = new Date('2026-12-01T06:00:00Z');
  await page.clock.install({ time: started });
  await page.clock.pauseAt(new Date(started.getTime() + 1000));
  await startMockAttempt(page);
  await page.clock.fastForward(duration - 1000);
  await expect(page.locator('.timer')).toHaveText('00:01');
  await expect(page.locator('.timer')).toHaveClass(/urgent/);
  if (isMobile) {
    await page.getByRole('button', { name: 'Open question palette' }).click();
  }
  await page.getByRole('button', { name: 'Submit assessment' }).click();
  await expect(page.getByRole('dialog', { name: 'Ready to submit?' })).toBeVisible();
  await page.clock.fastForward(1000);
  await expectExpiredResults(page);
  await expect(page.getByRole('dialog')).toHaveCount(0);
  await expect(page.getByRole('button', { name: 'Close palette' })).toHaveCount(0);
});

test('auto-submits on first open after the saved deadline', async ({ page, context }) => {
  const started = new Date('2026-12-01T06:00:00Z');
  await page.clock.setFixedTime(started);
  await startMockAttempt(page);
  await page.close();

  const reopened = await context.newPage();
  await reopened.clock.setFixedTime(new Date(started.getTime() + duration + 1));
  await reopened.goto('/');
  await expectExpiredResults(reopened);

  await reopened.reload();
  await reopened.getByRole('button', { name: 'Explore OIR practice' }).click();
  await expect(reopened.getByRole('button', { name: 'Resume assessment' })).toHaveCount(0);
  await reopened.getByRole('button', { name: 'View previous results' }).click();
  await expectExpiredResults(reopened);
});
