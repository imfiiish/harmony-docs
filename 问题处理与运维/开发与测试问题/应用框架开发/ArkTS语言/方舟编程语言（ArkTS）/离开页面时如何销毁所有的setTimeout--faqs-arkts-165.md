---
title: "离开页面时如何销毁所有的setTimeout"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-165
fileName: faqs-arkts-165
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:49"
---
# 离开页面时如何销毁所有的setTimeout

#### 问题现象

在一个页面上设置多个[setTimeout](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-timer)定时器，如果存在未执行结束的，在离开页面再次打开这个页面后，setTimeout会接着被运行，关闭页面时如何销毁所有的setTimeout？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/HBuJ3EJHRI6uMs4zrN7Itw/zh-cn_image_0000002659138343.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121412Z&HW-CC-Expire=31536000000&HW-CC-Sign=27C0BFECAFFF83FA4837716A2F28CB6AEB800818051D2D53F90ECEC8CD037115)

#### 背景知识

setTimeout：设置一个定时器，该定时器在定时器到期后执行一个函数并在回调被执行后自动删除，或使用[clearTimeout](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-timer#cleartimeout)接口手动删除。

#### 解决方案

目前没有可以清理所有定时器的API，可以使用一个全局数组来存储所有定时器的ID，并在路由跳转、应用进入后台等场景时循环清除这些定时器。

```
@Entry
@Component
struct clearAllTimeouts1 {
  timeouts: number[] = [];
  @State content: number = 0;
  @State clickNum: number = 0;

  clearAllTimeouts(timeouts: number[]) {
    timeouts?.forEach(timeoutId => {
      clearTimeout(timeoutId); // 按照定时器ID循环清除定时器
    });
    this.timeouts = []; // 初始化数组
  }

  onPageHide() {
    this.clearAllTimeouts(this.timeouts); // 离开页面时清除所有定时器
  }

  build() {
    Row() {
      Column({ space: 20 }) {
        Button('create')
          .onClick(() => {
            this.clickNum++;
            let newTimeoutId = setTimeout(() => {
              this.content++;
            }, 2000);
            this.timeouts.push(newTimeoutId);
          });
        Button('clear')
          .onClick(() => {
            this.clickNum = 0;
            this.content = 0;
            this.clearAllTimeouts(this.timeouts); // 主动触发清除所有定时器
          });
        Text('点击了' + this.clickNum + '次按钮');
        Text('创建了' + this.content + '个定时器');
      }
      .width('100%');
    }
    .height('100%');
  }
}
```
