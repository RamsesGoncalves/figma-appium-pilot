import { remote } from 'webdriverio';

const server = process.env.APPIUM_SERVER_URL || 'http://127.0.0.1:4723';
const app = process.env.APP_APK;
if (!app) throw new Error('Set APP_APK to the locally built synthetic APK');
const driver = await remote({
  hostname: new URL(server).hostname,
  port: Number(new URL(server).port || 4723),
  path: new URL(server).pathname || '/',
  capabilities: {
    platformName: 'Android',
    'appium:automationName': 'UiAutomator2',
    'appium:app': app,
    'appium:appPackage': 'local.figmaappium',
    'appium:appActivity': 'local.figmaappium.MainActivity',
    'appium:noReset': false
  }
});
const outcomes=[];
try {
  const username=()=>driver.$('android=new UiSelector().text("Username")');
  const password=()=>driver.$('android=new UiSelector().text("Password")');
  const submit=()=>driver.$('android=new UiSelector().text("Sign in")');
  const text=(value)=>driver.$(`android=new UiSelector().text("${value}")`);
  await username().setValue('demo'); await password().setValue('demo123'); await submit().click();
  const valid=await text('Home').isDisplayed(); outcomes.push({scenario:'valid',passed:valid,assert:'Home visible'}); if(!valid) throw new Error('valid scenario failed');
  await driver.reset();
  await username().setValue('demo'); await password().setValue('wrong'); await submit().click();
  const invalid=await text('Invalid credentials').isDisplayed() && !(await text('Home').isExisting()); outcomes.push({scenario:'invalid',passed:invalid,assert:'error visible and Home absent'}); if(!invalid) throw new Error('invalid scenario failed');
  await driver.reset();
  await username().setValue(''); await password().setValue('demo123'); await submit().click();
  const empty=await text('Required field').isDisplayed() && !(await text('Home').isExisting()); outcomes.push({scenario:'required-empty',passed:empty,assert:'validation visible and Home absent'}); if(!empty) throw new Error('required-empty scenario failed');
  console.log(JSON.stringify({provenance:'synthetic app; Appium emulator E2E',outcomes},null,2));
} finally { await driver.deleteSession(); }
