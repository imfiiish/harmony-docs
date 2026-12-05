---
title: "System Resources"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reasonable-system-use
fileName: bpta-reasonable-system-use
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks > Proper Use of Background Software Resources"
updated: "2026-11-23 13:53:27"
---
# System Resources

After an application without a continuous task is switched to the background, it should release the corresponding resources to facilitate system hibernation.

#### Constraints

The **BACKGROUND** type of the **runningLock.create** API has been deprecated. If this type is required, the lock must be released when the application runs in the background.

#### Example

#### Direct App Lock

```
import { runningLock } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Return to the background to release the lock
runningLock.create('running_lock_test', runningLock.RunningLockType.BACKGROUND)
  .then((lock: runningLock.RunningLock) => {
    try {
      lock.unhold();
    } catch (error) {
      let err = error as BusinessError;
      hilog.warn(0x000, 'testTag', `setColorMode failed, code=${err.code}, message=${err.message}`);
    }
  })
  .catch((err: Error) => {
    console.error('create running lock failed, err: ' + err);
  });
```

For details about how to use the APIs related to RunningLock development, see [RunningLock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-runninglock).

#### System-Assisted App Lock

When audio resources are used, the system locks the audio resources for the application. If the audio resources are not released, the lock stays held. Therefore, the application should release the audio resources proactively in the background.

For details, see [Proper Use of Audio Resources](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reasonable-audio-use).

```
import { UIAbility } from '@kit.AbilityKit';
import { audio } from '@kit.AudioKit';
import { BusinessError } from '@kit.BasicServicesKit';
// ...
export default class EntryAbility extends UIAbility {
  // ...

  onForeground(): void {
    //Apply for the resources required by the system, or reapply for the resources released in onBackground ()
    audio.createAudioRenderer(audioRendererOptions,(err: BusinessError) => {});
  }

  onBackground(): void {
    //Release resources when the UI is invisible
    audioRenderer.stop((err: BusinessError) => {});
  }
}
```
