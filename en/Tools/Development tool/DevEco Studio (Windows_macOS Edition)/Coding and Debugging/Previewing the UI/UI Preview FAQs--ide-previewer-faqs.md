---
title: "UI Preview FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-faqs
fileName: ide-previewer-faqs
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Previewing the UI"
updated: "2026-12-03 06:51:14"
---
# UI Preview FAQs

#### How do I resolve the "@Consume/@Link decorated property <propertyName> not initialized" error during preview?

**Symptom**

During preview, a blank screen appears, and the error message "Preview failed. View details in the PreviewerLog window." is displayed in the upper part.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/18FEDpoYR3Go8tUAzAtYEA/en-us_image_0000002792863762.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=D17B86A4977F50C866CFE9C175D3C7A72C3EF57879F99343F2EB1ED78A8427D6)

The warning message "@Consume/@Link decorated property *<propertyName>* not initialized." is displayed in the **PreviewerLog** window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/st7D9Q73SZ6FmS4VZk0dMg/en-us_image_0000002793023722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2439FB4DA0DB806537517AA907FEBF14DBAE8C189ECBDCC00FFDC4560DC4FE45)

**Possible Causes**

If the page or component under preview contains members decorated by @Consume or @Link, a blank screen may occur.

**Solution**

Avoid directly previewing child components that contain members decorated with @Consume or @Link. Instead, preview how they look through their parent components.

Sample code:

```
// Add @Preview to ParentComp and preview how ChildComp looks through ParentComp.
@Preview // Component preview
@Component
struct ParentComp {
  // The @Provide-decorated variable reviewVotes is provided by the entry component ParentComp to its descendant components.
  @Provide reviewVotes: number = 10;

  build() {
    Column() {
      Button(`reviewVotes(${this.reviewVotes}), give +1`)
        .onClick(() => this.reviewVotes += 1)
      ChildComp()
    }
  }
}

// Avoid directly previewing ChildComp with @Preview.
@Component
struct ChildComp {
  // The @Consume-decorated variable is bound to the @Provide-decorated variable in its ancestor component ParentComp via the same property name.
  @Consume reviewVotes: number;
  build() {
    Column() {
      Text(`reviewVotes(${this.reviewVotes})`)
      Button(`reviewVotes(${this.reviewVotes}), give +1`)
        .onClick(() => this.reviewVotes += 1)
    }
    .width('50%')
  }
}
```

#### How do I resolve the "There are properties not initialized" error during preview?

**Symptom**

During preview, a blank screen appears, and the error message "Preview failed. View details in the PreviewerLog window." is displayed in the upper part.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/aA1yY8TiTAmpbp0dRiIaUQ/en-us_image_0000002821823671.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=12C99EB526CCA3717BD86F00096AE2B4FA833A20E7FD677D5CE58C35C9A27CFB)

The error message "There are properties not initialized." is displayed in the **PreviewerLog** window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/G1s1kO8HQQ6t0cr4tYqwtA/en-us_image_0000002821743665.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCA2292EBA2E9D24E94456265F26EF6CE0170D4CF5ED81D3CB1D817A160E8BFF)**Possible Causes**

If the preview page or component contains member variables that fail to be initialized, calling the properties or methods of these member variables will result in errors and a blank screen during preview. The possible causes are as follows:

- Scenario 1: Global variables set using methods such as AppStorage are used.
- Scenario 2: Route parameters obtained via router.getParams() are used.

**Solution**

Use a [custom mock](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-mock).

- For scenario 1 where global variables are set using methods such as AppStorage , modify the code as follows:
  ```
  import { MockSetup } from '@ohos/hamock';
  
  export default class Fruit{
    public name: string;
  
    getName(): string{
      return this.name;
    }
  
    constructor(name: string) {
      this.name = name;
    }
  
  }
  @Entry
  @Component
  struct GlobalData {
    @State fruit:Fruit = AppStorage.get("fruit") as Fruit;
  
    @MockSetup
    mock(){
      this.fruit = new Fruit("apple");
    }
  
    build() {
      Row() {
        Column() {
          Text(this.fruit.name)
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
- For scenario 2 where the route parameters are used, modify the code as follows:
  ```
  import { MockSetup } from '@ohos/hamock';
  import { router } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct Page {
    @State params: object = router.getParams();
  
    @MockSetup
    mock(){
      this.params = [];
      this.params["path"] = "path";
    }
  
    build() {
      Row() {
        Column() {
          Text(this.params['path'])
            .fontSize(50)
            .fontWeight(FontWeight.Bold)
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
