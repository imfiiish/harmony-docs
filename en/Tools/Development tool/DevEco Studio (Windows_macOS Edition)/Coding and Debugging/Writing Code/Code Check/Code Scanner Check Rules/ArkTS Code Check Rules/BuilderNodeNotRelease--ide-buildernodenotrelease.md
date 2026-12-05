---
title: "BuilderNodeNotRelease"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-buildernodenotrelease
fileName: ide-buildernodenotrelease
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:52"
---
# BuilderNodeNotRelease

Call the **dispose()** method in a timely manner after use to release references to the real node for **BuilderNode** objects created via the constructor, and prevent memory leaks.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "BuilderNodeNotRelease",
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
import { BuilderNode } from '@kit.ArkUI';
@Component
struct TestComponent {
  build() {
    Text('TestComponent')
  }
}
@Builder
function buildComponent() {
  TestComponent()
}

/**
 * Positive example: Resources are correctly released.
 */
@Component
export struct TestRelease {
  private builderNode: BuilderNode<[]> | null = null;
  makeNode(uiContext: UIContext): void {
    this.builderNode = new BuilderNode(uiContext, { selfIdealSize: { width: 200, height: 100 } });
    this.builderNode.build(new WrappedBuilder(buildComponent));
  }
  aboutToAppear() {
    this.makeNode(this.getUIContext());
  }
  build() {
    Text('Hello TestRelease')
  }
  aboutToDisappear() {
    if (this.builderNode !== null) {
      this.builderNode.dispose();
    }
  }
}
```

#### Example of Incorrect Code

```
import { BuilderNode } from '@kit.ArkUI';
@Component
struct TestComponent {
  build() {
    Text('TestComponent')
  }
}
@Builder
function buildComponent() {
  TestComponent()
}

/**
 * Negative example: Resources are not released.
 */
@Component
export struct TestNotRelease {
  private builderNode: BuilderNode<[]> | null = null;
  makeNode(uiContext: UIContext): void {
    this.builderNode = new BuilderNode(uiContext, { selfIdealSize: { width: 200, height: 100 } }); // leak
    this.builderNode.build(new WrappedBuilder(buildComponent));
  }
  aboutToAppear() {
    this.makeNode(this.getUIContext());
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
