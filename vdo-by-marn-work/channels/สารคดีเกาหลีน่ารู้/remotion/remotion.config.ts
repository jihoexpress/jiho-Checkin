import {Config} from '@remotion/cli/config';
Config.setVideoImageFormat('jpeg');
Config.setConcurrency(4);
// เครื่องคลาวด์มี Chromium ติดตั้งไว้แล้ว ส่วนบนเครื่องผู้ใช้ Remotion จะดาวน์โหลดเองถ้าไม่มีไฟล์นี้
const shell = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
import fs from 'fs';
if (fs.existsSync(shell)) Config.setBrowserExecutable(shell);
