---
title: "@performance/hp-arkui-wrap-waterflow-if-else-footer (Deprecated)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hp-arkui-wrap-waterflow-if-else-footer
fileName: ide-hp-arkui-wrap-waterflow-if-else-footer
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/hp-arkui-wrap-waterflow-if-else-footer (Deprecated)

Wrap the **if-else** logic of the **WaterFlow** footer within a container.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-wrap-waterflow-if-else-footer": "suggestion",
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
struct MyComponent{
  private datasource: MyDataSource = new MyDataSource();
  private showFooterStatus = 2;

  aboutToAppear() {
    for (let i = 0; i <= 20; i++) {
      this.datasource.pushData(i)
    }
  }

  build() {
    Column({ space: 2 }) {
      WaterFlow({ footer: (): void => this.itemFoot() }) {
        LazyForEach(this.datasource, (item: number) => {
          FlowItem() {
            ReusableFlowItem({ item: item })

          }.onAppear(() => {
            if (item + 20 == this.datasource.totalCount()) {
              for (let i = 0; i < 100; i++) {
                this.datasource.addLastItem()
              }
            }
          })

          .width('100%')
        }, (item: string) => item)
      }
      .columnsTemplate('1fr 1fr 1fr 1fr')
      .columnsGap(10)
      .rowsGap(5)
      .width('100%')
      .height('50%')
    }
  }

  @Builder
  itemFoot() {
    //  A column container is added here.
    Column() {
      if (this.showFooterStatus == 1) {
        // Code to show try again
      } else if (this.showFooterStatus == 2) {
        // Code to show end
      } else {
        // Code to show footer loading
      }
    }
  }
}

@Component
@Reusable
struct ReusableFlowItem {
  @State item: number = 0

  aboutToReuse(params: Record<string, ESObject>) {
    this.item = params.item;
  }

  build() {
    Column() {
      Text('N' + this.item)
        .fontSize(12)
        .height('16')
      Image('res/waterFlowTest (' + this.item % 5 + ').jpg')
        .objectFit(ImageFit.Fill)
        .width('100%')
        .layoutWeight(1)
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
struct MyComponent{
  private datasource: MyDataSource = new MyDataSource();
  private showFooterStatus = 2;

  aboutToAppear() {
    for (let i = 0; i <= 20; i++) {
      this.datasource.pushData(i)
    }
  }

  build() {
    Column({ space: 2 }) {
      WaterFlow({ footer: (): void => this.itemFoot() }) {
        LazyForEach(this.datasource, (item: number) => {
          FlowItem() {
            ReusableFlowItem({ item: item })

          }.onAppear(() => {
            if (item + 20 == this.datasource.totalCount()) {
              for (let i = 0; i < 100; i++) {
                this.datasource.addLastItem()
              }
            }
          })

          .width('100%')
        }, (item: string) => item)
      }
      .columnsTemplate('1fr 1fr 1fr 1fr')
      .columnsGap(10)
      .rowsGap(5)
      .width('100%')
      .height('50%')
    }
  }

  @Builder
  itemFoot() {
    //  As the footer builder contains if-else statements, an upper-level container is recommended.
    if (this.showFooterStatus == 1) {
      // Code to show try again
    } else if (this.showFooterStatus == 2) {
      // Code to show end
    } else {
      // Code to show footer loading
    }
  }
}

@Component
@Reusable
struct ReusableFlowItem {
  @State item: number = 0

  aboutToReuse(params: Record<string, ESObject>) {
    this.item = params.item;
  }

  build() {
    Column() {
      Text('N' + this.item)
        .fontSize(12)
        .height('16')
      Image('res/waterFlowTest (' + this.item % 5 + ').jpg')
        .objectFit(ImageFit.Fill)
        .width('100%')
        .layoutWeight(1)
    }
  }
}
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
