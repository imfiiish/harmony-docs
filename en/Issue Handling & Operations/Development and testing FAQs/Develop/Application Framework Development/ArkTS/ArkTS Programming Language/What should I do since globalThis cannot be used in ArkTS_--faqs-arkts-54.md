---
title: "What should I do since globalThis cannot be used in ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-54
fileName: faqs-arkts-54
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:55"
---
# What should I do since globalThis cannot be used in ArkTS?

ArkTS does not support dynamic changes of the object layout, nor does it support global scope and **globalThis**. You can refer to the following solutions:

1. Use a singleton map for transfer.
  ```
  import { common } from '@kit.AbilityKit';
  
  // Construct singleton objects
  export class GlobalThis {
    private constructor() {};
    private static instance: GlobalThis;
    private _uiContexts = new Map<string, common.UIAbilityContext>();
    private value = '';
  
    public static getInstance(): GlobalThis {
      if (!GlobalThis.instance) {
        GlobalThis.instance = new GlobalThis();
      }
      return GlobalThis.instance;
    }
  
    getContext(key: string): common.UIAbilityContext | undefined {
      return this._uiContexts.get(key);
    }
  
    setContext(key: string, value: common.UIAbilityContext): void {
      this._uiContexts.set(key, value);
    }
  
    setValue(value:string){
      this.value = value
    }
  
    getValue():string{
      return this.value;
    }
  }
  ```
2. Use GlobalThis.
  ```
  import { GlobalThis } from '../utils/globalThis';
  
  @Entry
  @Component
  struct Index {
    @State value: string = GlobalThis.getInstance().getValue();
  
    build() {
      Row() {
        Column() {
          Text(this.value)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
          Button("setValue")
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              GlobalThis.getInstance().setValue("TEST");
            })
          Button("getValue")
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              this.value = GlobalThis.getInstance().getValue();
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```

**Reference**

[arkts-no-globalthis](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/arkts-more-cases#arkts-no-globalthis)
