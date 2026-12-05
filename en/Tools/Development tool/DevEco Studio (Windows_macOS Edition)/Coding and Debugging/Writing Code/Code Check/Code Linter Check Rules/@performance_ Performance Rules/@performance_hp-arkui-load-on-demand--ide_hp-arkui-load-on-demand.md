---
title: "@performance/hp-arkui-load-on-demand"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-arkui-load-on-demand
fileName: ide_hp-arkui-load-on-demand
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:58"
---
# @performance/hp-arkui-load-on-demand

Implement on-demand loading.

In scenarios where frame loss occurs during scrolling, modify the code according to this rule whenever possible.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-load-on-demand": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// Source file, which is subject to the actual project.
import { MyDataSource } from './MyDataSource';

@Reusable
@Component
struct ItemComponent {
  @State introduce: string = ''

  aboutToReuse(params: Record<string, ESObject>) {
    this.introduce = params.introduce
  }

  build() {
    Text(this.introduce)
      .fontSize(14)
      .padding({ left: 5, right: 5 })
      .margin({ top: 5 })
  }
}

@Entry
@Component
struct MyComponent {
  private data: MyDataSource = new MyDataSource()

  build() {
    List() {
      LazyForEach(this.data, (item: string) => {
        ListItem() {
          // Use reuseId to label reuse groups for different custom component instances to achieve the optimal reuse effect.
          ItemComponent({ introduce: item }).reuseId(item)
        }
      }, (item: string) => item)
    }
    .width('100%')
    .height('100%')
  }
}
```

#### Example of Incorrect Code

```
@Entry
@Component
struct MyComponent {
  @State arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]

  build() {
    List() {
      // You are advised to use LazyForEach in the list.
      ForEach(this.arr, (item: number) => {
        ListItem() {
          Text(`item value: ${item}`)
        }
      }, (item: number) => item.toString())
    }
    .width('100%')
    .height('100%')
  }
}
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
