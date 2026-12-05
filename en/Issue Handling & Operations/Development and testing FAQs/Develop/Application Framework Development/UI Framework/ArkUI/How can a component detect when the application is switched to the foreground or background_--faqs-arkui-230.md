---
title: "How can a component detect when the application is switched to the foreground or background?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-230
fileName: faqs-arkui-230
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How can a component detect when the application is switched to the foreground or background?

The foreground and background lifecycle is that of the application itself, and pages and components do not have direct awareness of it. Components can only detect **aboutToAppear** and **aboutToDisappear**. If a component is to detect application foreground and background transitions, you can register the listener for the foreground and background status change of the current application using [ApplicationContext.on('applicationStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextonapplicationstatechange10). You can also set a variable of the application's foreground and background state for the component. This variable can be changed within the corresponding lifecycle functions of the UIAbility, and the component can respond to changes in this variable.

The code snippet is as follows:

```
// EntryAbility
export default class EntryAbility extends UIAbility {
  onWindowStageCreate(windowStage: window.WindowStage): void {
    AppStorage.setOrCreate<boolean>('isOnForeground', undefined);
  }

  onForeground(): void {
    AppStorage.set<boolean>('isOnForeground', true);
  }

  onBackground(): void {
    AppStorage.set<boolean>('isOnForeground', false);
  }
}
```

```
@Entry
@Component
struct ComponentListenFrontAndBack {
  @State message: string = 'Hello World';
  @StorageLink('isOnForeground') isOnForeground: boolean = true;

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
        ForegroundAwareComponent({ isOnForeground: this.isOnForeground })
      }
      .width('100%')
    }
    .height('100%')
  }
}

@Component
struct ForegroundAwareComponent {
  @Watch('change') @Link isOnForeground: boolean;
  @State message: string = 'video';

  build() {
    Text('message')
      .fontSize(50)
      .fontWeight(FontWeight.Bold)
      .onClick(() => {
        this.message += this.isOnForeground;
        console.info('' + this.isOnForeground);
      })
  }

  change() {
    if (this.isOnForeground) {
      console.info('The component is on foreground.');
    } else {
      console.info('The component is on background.');
    }
  }
}
```
