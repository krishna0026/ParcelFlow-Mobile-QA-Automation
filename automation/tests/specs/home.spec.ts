describe('ParcelFlow mobile app – smoke', () => {
  it('shows the ParcelFlow home screen', async () => {
    const brand = await $('//*[contains(@text, "ParcelFlow")]');
    await brand.waitForDisplayed({ timeout: 30000 });
    await expect(brand).toBeDisplayed();
  });

  it('shows the tracking guidance', async () => {
    const guidance = await $('~tracking-placeholder');
    await expect(guidance).toBeDisplayed();
  });
});
