---
title: "@performance/hp-arkui-set-cache-count-for-lazyforeach-grid"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-arkui-set-cache-count-for-lazyforeach-grid
fileName: ide_hp-arkui-set-cache-count-for-lazyforeach-grid
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/hp-arkui-set-cache-count-for-lazyforeach-grid

Set **cacheCount** to a proper value when using **LazyForEach** in the **Grid** component.

In scenarios where frame loss occurs during scrolling, modify the code according to this rule whenever possible.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-set-cache-count-for-lazyforeach-grid": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// Source file, which is subject to the actual project.
import { MyDataSource } from './MyDataSource';

@Entry
@Component
struct MyComponent {
  // Data Source
  private data: MyDataSource = new MyDataSource();

  aboutToAppear() {
    for (let i = 1; i < 1000; i++) {
      this.data.pushData(i);
    }
  }

  build() {
    Column({ space: 5 }) {
      Grid() {
        LazyForEach(this.data, (item: number) => {
          GridItem() {
            // Use reusable custom components.
            // Service logic
          }
        }, (item: string) => item.toString())
      }
      // Set the number of cached grid items.
      .cachedCount(2)
      .columnsTemplate('1fr 1fr 1fr')
      .columnsGap(10)
      .rowsGap(10)
      .margin(10)
      .height(500)
      .backgroundColor(0xFAEEE0)
    }
  }
}
```

#### Example of Incorrect Code

```
// Source file, which is subject to the actual project.
import { MyDataSource } from './MyDataSource';

@Entry
@Component
struct MyComponent {
  // Data Source
  private data: MyDataSource = new MyDataSource();

  aboutToAppear() {
    for (let i = 1; i < 1000; i++) {
      this.data.pushData(i);
    }
  }

  build() {
    Column({ space: 5 }) {
      Grid() {
        LazyForEach(this.data, (item: number) => {
          GridItem() {
            // Use reusable custom components.
            // Service logic
          }
        }, (item: string) => item.toString())
      }
      // The number of cached grid items is not set.
      .columnsTemplate('1fr 1fr 1fr')
      .columnsGap(10)
      .rowsGap(10)
      .margin(10)
      .height(500)
      .backgroundColor(0xFAEEE0)
    }
  }
}
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
