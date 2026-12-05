---
title: "Audio Playback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reasonable-audio-playback-use
fileName: bpta-reasonable-audio-playback-use
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks > Proper Use of Background Software Resources"
updated: "2026-11-23 13:53:26"
---
# Audio Playback

When an application that applies for a continuous audio playback task is switched to the background, malicious behaviors such as not writing data or writing mute data are prohibited.

#### Constraints

If malicious behaviors of an application in the background are detected, the system suspends or clears the application.

#### Example

```
import { fileIo } from '@kit.CoreFileKit';
// ...

const uiContext: UIContext | undefined = AppStorage.get('uiContext');
let context = uiContext!.getHostContext()!;

async function read() {
  const bufferSize: number = await audioRenderer.getBufferSize();
  let path = context.filesDir; // Path of the file

  const filePath = path + '/voice_call_data.wav'; // Prohibit the file from being played silently
  try {
    let file: fileIo.File = fileIo.openSync(filePath, fileIo.OpenMode.READ_ONLY); // Open the file
    let buf = new ArrayBuffer(bufferSize);
    let readSize: number = await fileIo.read(file.fd, buf); // Read the file content
  } catch (error) {
    let err = error as BusinessError;
    hilog.warn(0x000, 'testTag', `openSync or read failed, code=${err.code}, message=${err.message}`);
  }
}
```

For details about how to use AudioRenderer APIs, see [Using AudioRenderer for Audio Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiorenderer-for-playback).
