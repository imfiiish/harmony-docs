---
title: "获取want参数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/instant-service-jump-link-want-0000002544873559
fileName: instant-service-jump-link-want-0000002544873559
lang: cn
section: "上架分发与运营 > 分发 > 智慧助手·今天 > 服务直达 > 服务直达支持元服务 > 获取跳转链接"
updated: "2026-10-30 09:06:08"
---
# 获取want参数

Want参数是应用组件间通信的核心载体对象，作用为启动目标应用/元服务并传递信息。

**图1**常见Want用法示意图 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/YohrSLKqQ-6vWvinxWDrSA/zh-cn_image_0000002752481263.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=E31C4794C9C3DA1051767726CA23AE8B22BBAA5CA8BE42784BEB3AC7D6660927)

**拉起方代码示例：**

此段代码，可用于测试跳转参数是否可以正常跳转至对应商品、门店、子服务的落地页。

```
//page/xxx.ets
let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext
// 待拉起元服务appId
let appId: string = '123456';
// 开发者自定义参数options，在openAtomicService接口中可看做是want
//此处展示的是当开发者配置了展示的栏目ID与对应的跳转地址
let options: AtomicServiceOptions = {
  parameters:{
    displayId: 0,
    path:'pages/Detail'
  }
};
try {
    //使用openAtomicService接口打开元服务，本质上此处的options与want相同
  context.openAtomicService(appId, options)
    .then((result: common.AbilityResult) => {
      // 执行正常业务
      console.info('openAtomicService succeed');
    })
    .catch((err: BusinessError) => {
      // 处理业务逻辑错误
      console.error(`openAtomicService failed, code is ${err.code}, message is ${err.message}`);
    });
} catch (err) {
  // 处理入参错误异常
  let code = (err as BusinessError).code;
  let message = (err as BusinessError).message;
  console.error(`openAtomicService failed, code is ${code}, message is ${message}`);
}
```

**被拉起方代码示例：**

此段为开发者在元服务内根据want参数跳转对应落地页的代码示例。

```
//page/xxx.ets
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';

export default class FuncAbilityA extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    // 接收拉起方UIAbility传过来的参数
    let funcAbilityWant = want;
    let displayId = funcAbilityWant?.parameters?.displayId;
    console.info('displayId', displayId)
    //执行跳转操作
    router.pushUrl({
        url: funcAbilityWant?.path // 解析want中携带的地址参数并进行对应的跳转操作
    }, router.RouterMode.Standard, (err) => { 
    if (err) {
      console.error(`Invoke pushUrl failed, code is ${err.code}, message is ${err.message}`);
      return;
    }
    console.info('Invoke pushUrl succeeded.');
  });
  }
  //...
}
```

**在子服务根据实际需求配置want**

例如可以配置为某个指定栏目的 "channelID"："123"。

**图2**添加子服务示意图 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/AMbqEwKoQyi1mhn1YyWc1A/zh-cn_image_0000002722801460.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB31A6DC58B1A7D4208BEF86905B23510C6D1A0DC00EA9085878F6D6ECDACF85)

**被拉起方代码示例：**

```
//page/xxx.ets
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';

export default class FuncAbilityA extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    // 接收拉起方UIAbility传过来的参数
    let funcAbilityWant = want;
    let channelID = funcAbilityWant?.parameters?.channelID;
    console.log('want.channelID: ', channelID)
    //执行跳转操作
    router.pushUrl({
        url: `pages/${channelID}` // 解析want中携带的地址参数并进行对应的跳转操作
    }, router.RouterMode.Standard, (err) => { 
    if (err) {
      console.error(`Invoke pushUrl failed, code is ${err.code}, message is ${err.message}`);
      return;
    }
    console.info('Invoke pushUrl succeeded.');
  });
  }
  //...
}
```
