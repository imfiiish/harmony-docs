---
title: "ComponentContentNotRelease"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-componentcontentnotrelease
fileName: ide-componentcontentnotrelease
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:55"
---
# ComponentContentNotRelease

Call **dispose()** in a timely manner after use to release references to the real node for **ComponentContent** objects created via the constructor (which use **BuilderNode** underneath), and prevent memory leaks.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "ComponentContentNotRelease",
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
import { ComponentContent } from '@kit.ArkUI';
@Builder
function buildText() {
  Text('buildText')
}

/**
 * Positive example: Resources are correctly released.
 */
@Component
export struct TestRelease {
  private content: ComponentContent<Object> | null = null;
  aboutToAppear() {
    this.content = new ComponentContent<Object>(this.getUIContext(), wrapBuilder(buildText));
  }
  build() {
    Text('Hello TestRelease')
  }
  aboutToDisappear() {
    this.content?.dispose();
  }
}
```

#### Example of Incorrect Code

```
import { ComponentContent } from '@kit.ArkUI';
@Builder
function buildText() {
  Text('buildText')
}

/**
 * Negative example: Resources are not released.
 */
@Component
export struct TestNotRelease {
  private content: ComponentContent<Object> | null = null;
  aboutToAppear() {
    this.content = new ComponentContent<Object>(this.getUIContext(), wrapBuilder(buildText)); // leak
  }
  build() {
    Text('Hello TestNotRelease')
  }
  aboutToDisappear() {
    console.log('Do nothing');
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
