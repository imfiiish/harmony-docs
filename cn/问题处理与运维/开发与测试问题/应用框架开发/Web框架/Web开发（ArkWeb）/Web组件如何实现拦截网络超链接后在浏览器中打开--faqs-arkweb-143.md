---
title: "Web组件如何实现拦截网络超链接后在浏览器中打开"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-143
fileName: faqs-arkweb-143
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:37"
---
# Web组件如何实现拦截网络超链接后在浏览器中打开

#### 问题现象

Web中加载包含网络图片链接的HTML网页，如何实现点击网络图片链接后跳转至手机浏览器打开？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/i0llbsE-R1iOD1uM167sqw/zh-cn_image_0000002659258357.png?HW-CC-KV=V1&HW-CC-Date=20261205T121436Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A188EBEB40BAF2C60FC40AD7901EEB0DF32CCED0B4E7414589C2292008C6EA8)

#### 背景知识

- WebviewController：WebviewController可以控制Web组件各种行为。一个WebviewController对象只能控制一个Web组件，且必须在Web组件和WebviewController绑定后，才能调用WebviewController上的方法（静态方法除外）。
- onLoadIntercept：当Web组件加载URL之前触发该回调，用于判断是否阻止此次访问。默认允许加载。
- startAbility：启动一个UIAbility。使用callback异步回调。仅支持在主线程调用。

#### 解决方案

- 访问在线网页时需添加网络权限：ohos.permission.INTERNET，具体申请方式请参考声明权限。
- 创建Web组件来加载网页内容，通过onLoadIntercept回调拦截需要跳转的网址，然后使用系统能力打开外部浏览器并加载拦截的网址。

```
import { webview } from '@kit.ArkWeb';
import { common, Want } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct WebJumpBrowser {
  controller: webview.WebviewController = new webview.WebviewController();
  context = this.getUIContext().getHostContext() as common.UIAbilityContext;

  build() {
    Column() {
      Web({
        // 此处地址实际使用过程中替换为真实地址
        src: 'www.example.com',
        controller: this.controller
      })
        .fileAccess(false)
        .geolocationAccess(false)
        .domStorageAccess(true)
        .onLoadIntercept((event) => {
          // 拦截所有请求
          let url = event.data.getRequestUrl();
          console.info('Intercepting URL: ' + url);
          // 判断是否需要外部打开（这里示例所有https链接都外部打开）
          if (url.startsWith('https://')) {
            // 调用方法在外部浏览器打开
            this.openInExternalBrowser(url);
            return true;
          }
          return false;
        });
    }
    .width('100%')
    .height('100%');
  }

  // 在外部浏览器打开链接的方法
  openInExternalBrowser(url: string) {
    try {
      let want: Want = {
        action: 'ohos.want.action.viewData',
        entities: ['entity.system.browsable'],
        uri: url,
      };
      this.context.startAbility(want)
        .then(() => {
          console.info('Open browser successfully');
        })
        .catch((err: BusinessError) => {
          let code = (err as BusinessError).code;
          let message = (err as BusinessError).message;
          console.error(`startAbility failed, code is ${code}, message is ${message}`);
        });
    } catch (error) {
      console.error(`An unexpected error occurred. Error code: ${error.code}, message is ${error.message}`);
    }
  }
}
```
