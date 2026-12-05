export const config: WebdriverIO.Config = {
  runner: 'local',
  specs: ['./tests/specs/**/*.ts'],
  maxInstances: 1,
  capabilities: [{
    platformName: 'Android',
    'appium:automationName': 'UiAutomator2',
    'appium:deviceName': process.env.ANDROID_DEVICE_NAME || 'Android Emulator',
    'appium:app': process.env.ANDROID_APP_PATH || '',
    'appium:autoGrantPermissions': true
  }],
  services: [['appium', { command: 'appium' }]],
  framework: 'mocha',
  reporters: ['spec'],
  mochaOpts: { timeout: 90000 }
};
