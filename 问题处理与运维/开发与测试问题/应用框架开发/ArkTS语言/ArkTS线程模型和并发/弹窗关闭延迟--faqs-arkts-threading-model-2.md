---
title: "弹窗关闭延迟"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-threading-model-2
fileName: faqs-arkts-threading-model-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:32"
---
# 弹窗关闭延迟

#### 问题现象

提示弹窗在页面加载较慢时能够提供良好的用户体验。但若页面加载完成后弹窗仍未关闭，则会影响正常使用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/BxlPyhcSSxendgZQvbPujA/zh-cn_image_0000002628899074.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E42D0F36F98F1CE662340E6B7FD92CB1BF44FA3ED9B4D0790A9529C9D6DBD97)

#### 背景知识

- CustomDialog：通过CustomDialogController类显示自定义弹窗。使用弹窗组件时，优先考虑自定义弹窗，便于弹窗样式与内容的自定义。
- LoadingDialog：进度加载类弹出框，操作正在执行时的提示信息。
- async/await是一种用于处理异步操作的Promise语法糖，使得编写异步代码变得更加简单和易读。通过使用async关键字声明一个函数为异步函数，并使用await关键字等待Promise的解析（完成或拒绝），以同步的方式编写异步操作的代码。

#### 问题定位

1. 使用DevEco Testing查看问题组件，该问题组件为Dialog组件。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/UxACCHhvQKmUi5ofR_Mqfg/zh-cn_image_0000002659258285.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=8105E4F8081C9C59DC3221DDAD197E07BCA255598525B50D1405F9034A98A65D)
2. 排查弹窗Dialog的相关设置，应用使用async和await，在加载完成后台数据时才关闭加载弹窗，导致前台页面显示完成时加载弹窗仍在显示。
  ```
  @CustomDialog
  @Component
  struct LoadingDialogExample {
    controller?: CustomDialogController;
  
  
    build() {
      Row() {
        LoadingProgress()
          .width('40%')
          .height('100%')
          .margin({ left: 10 })
        Text('加载中')
          .fontSize(20)
          .width('40%')
          .height('100%')
          .textAlign(TextAlign.Start)
          .margin({ left: 2 })
      }
      .width('100%')
      .height('100%')
    }
  }
  
  
  @Entry
  @Component
  struct Index {
    @State content: string = '';
    dialogController: CustomDialogController = new CustomDialogController({
      builder: LoadingDialogExample(),
      width: 250,
      height: 60,
      cornerRadius: 10
    })
  
  
    async aboutToAppear(): Promise<void> {
      this.dialogController.open();
      await loadForeData().then((data) => {
        this.content = data;
      }); // 加载前端数据
      await myAsyncFunction(); // 加载后端数据
      this.dialogController.close();
    }
  
  
    build() {
      Column() {
        Text(this.content)
          .fontSize(20)
          .height('10%')
          .width('100%')
          .textAlign(TextAlign.Center)
      }
      .height('100%')
      .width('100%')
    }
  }
  
  
  async function myAsyncFunction(): Promise<void> {
    const result: string = await new Promise((resolve: Function) => {
      // 模拟加载数据
      setTimeout(() => {
        resolve('Hello, world!');
      }, 3000);
    });
  }
  
  
  async function loadForeData(): Promise<string> {
    const result: string = await new Promise((resolve: Function) => {
      // 模拟加载数据
      setTimeout(() => {
        resolve('Hello, world!');
      }, 1000);
    });
    return '测试页面';
  }
  ```

#### 分析结论

应用使用async和await，在加载完成后台数据时才关闭加载弹窗，导致前台页面显示完成时加载弹窗仍在显示。

#### 修改建议

加载完成前台数据后及时关闭加载弹窗，不使用await等待后台数据加载完成。

```
@CustomDialog
@Component
struct LoadingDialogExample {
  controller?: CustomDialogController;

  build() {
    Row() {
      LoadingProgress()
        .width('40%')
        .height('100%')
        .margin({ left: 10 });
      Text('加载中')
        .fontSize(20)
        .width('40%')
        .height('100%')
        .textAlign(TextAlign.Start)
        .margin({ left: 2 });
    }
    .width('100%')
    .height('100%');
  }
}

@Entry
@Component
struct Dialog {
  @State content: string = '';
  dialogController: CustomDialogController = new CustomDialogController({
    builder: LoadingDialogExample(),
    width: 250,
    height: 60,
    cornerRadius: 10
  });

  async aboutToAppear(): Promise<void> {
    this.dialogController.open();
    await loadForeData().then((data) => {
      this.content = data;
    });
    myAsyncFunction();
    this.dialogController.close();
  }

  build() {
    Column() {
      Text(this.content)
        .fontSize(20)
        .height('10%')
        .width('100%')
        .textAlign(TextAlign.Center);
    }
    .height('100%')
    .width('100%');
  }
}

async function myAsyncFunction(): Promise<void> {
  const result: string = await new Promise((resolve: Function) => {
    // 模拟加载数据
    setTimeout(() => {
      resolve('Hello, world!');
    }, 3000);
  });
  console.info(result);
}

async function loadForeData(): Promise<string> {
  const result: string = await new Promise((resolve: Function) => {
    // 模拟加载数据
    setTimeout(() => {
      resolve('Hello, world!');
    }, 1000);
  });
  console.info(result);
  return '测试页面';
}
```

效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/9aJgVaKQQOCLdJTcmpdbXw/zh-cn_image_0000002659138345.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB53001B1E05D0952E5D5C8864BDE7A611510C2472366968730DEAF84D57384F)
