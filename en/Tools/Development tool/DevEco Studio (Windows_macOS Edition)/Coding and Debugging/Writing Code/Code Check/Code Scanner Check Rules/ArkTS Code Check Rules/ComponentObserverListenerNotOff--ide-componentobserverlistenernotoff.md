---
title: "ComponentObserverListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-componentobserverlistenernotoff
fileName: ide-componentobserverlistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:56"
---
# ComponentObserverListenerNotOff

Call the corresponding **.off()** method in a timely manner after **.on()** finishes to unregister the listener and prevent memory leaks. [inspector.ComponentObserver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-inspector#componentobserver) is the handle for callbacks triggered upon completion of component layout and rendering display. Callbacks are registered to the corresponding query condition through this handle and invoked when component layout completes.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "ComponentObserverListenerNotOff",
          "severity": "error",
          "skip": false
        }
      ]
    }
  }
}
```

#### Example of Correct Code

```
import { inspector } from '@kit.ArkUI';

/**
 * Positive example: Resources are correctly released.
 */
@Component
struct TestRelease {
  private listenerForImage: inspector.ComponentObserver = this.getUIContext().getUIInspector().createComponentObserver('IMAGE_ID')
  private listenerForRow: inspector.ComponentObserver = this.getUIContext().getUIInspector().createComponentObserver('ROW_ID')
  private onLayoutComplete: () => void = (): void => {
    console.log('This is onLayoutComplete callback');
  }
  private onDrawComplete: () => void = (): void => {
    console.log('This is onDrawComplete callback');
  }
  private onDrawChildrenComplete: () => void = (): void => {
    console.log('This is onDrawChildrenComplete callback');
  }
  aboutToAppear() {
    this.listenerForImage.on('layout', this.onLayoutComplete)
    this.listenerForImage.on('draw', this.onDrawComplete)
    this.listenerForRow.on('drawChildren', this.onDrawChildrenComplete)
  }
  aboutToDisappear() {
    this.listenerForImage.off('layout', this.onLayoutComplete)
    this.listenerForImage.off('draw', this.onDrawComplete)
    this.listenerForRow.off('drawChildren', this.onDrawChildrenComplete)
  }
  build() {
    Text('This is build')
  }
}
```

#### Example of Incorrect Code

```
import { inspector } from '@kit.ArkUI';

/**
 * Negative example: Resources are not released.
 */
@Component
struct TestNotRelease {
  private listenerForImage: inspector.ComponentObserver = this.getUIContext().getUIInspector().createComponentObserver('IMAGE_ID')
  private listenerForRow: inspector.ComponentObserver = this.getUIContext().getUIInspector().createComponentObserver('ROW_ID')
  private onLayoutComplete: () => void = (): void => {
    console.log('This is onLayoutComplete callback');
  }
  private onDrawComplete: () => void = (): void => {
    console.log('This is onDrawComplete callback');
  }
  private onDrawChildrenComplete: () => void = (): void => {
    console.log('This is onDrawChildrenComplete callback');
  }
  aboutToAppear() {
    this.listenerForImage.on('layout', this.onLayoutComplete)
    this.listenerForImage.on('draw', this.onDrawComplete) // leak
    this.listenerForRow.on('drawChildren', this.onDrawChildrenComplete)
  }
  aboutToDisappear() {
    this.listenerForImage.off('layout', this.onLayoutComplete)
    this.listenerForRow.off('drawChildren', this.onDrawChildrenComplete)
  }
  build() {
    Text('This is build')
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
