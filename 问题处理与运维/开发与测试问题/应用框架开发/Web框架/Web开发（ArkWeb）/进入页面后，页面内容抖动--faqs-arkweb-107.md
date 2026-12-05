---
title: "进入页面后，页面内容抖动"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-107
fileName: faqs-arkweb-107
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:30"
---
# 进入页面后，页面内容抖动

#### 问题现象

进入Web页面后，页面内容先上移后下移，造成视觉上页面内容抖动。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/vVMiyr74RaGst5ZvO8cx0g/zh-cn_image_0000002629059044.png?HW-CC-KV=V1&HW-CC-Date=20261205T121436Z&HW-CC-Expire=31536000000&HW-CC-Sign=135ACE729454F9F5C631CFC9A8CD32F505774771FAE45052889624D47B4F5192)

#### 背景知识

- 在H5页面中，如果需要定时执行某些操作（如轮询数据、更新界面、动画等），可以使用JavaScript提供的两个核心定时器函数：
  - setTimeout()：在指定时间后执行一次函数。
  - setInterval()：每隔一定时间重复执行函数。
- 在H5页面中，display属性设置为hidden可实现不显示组件。

#### 问题定位

查看该H5页面的设置，该页面使用setTimeout在数据为空时不显示该组件。

```
<head>
    <link rel="stylesheet" type="text/css" href="./css/index.css">
    <meta charset="UTF-8">
    <style>
        body {
          font-size: 18px;
          height: 100%;
          width: 100%;
          padding: 30px;
        }

        .hidden {
          display: none;
        }
    </style>
</head>
<body>
<div id="contentA" class="hidden" style="height: 60px;width:100%;font-size: 30px;">
    <h1 id="displayName"></h1>
</div>
<div style="height: 80px;width:100%;font-size: 50px;margin-top:20px;">
    青青园中葵，朝露待日晞。
    阳春布德泽，万物生光辉。
    常恐秋节至，焜黄华叶衰。
    百川东到海，何时复西归？
    少壮不努力，老大徒伤悲。
</div>
<script>
    let name = null;
    document.getElementById("displayName").textContent = name;
    document.getElementById("contentA").classList.remove("hidden");

    // 0.1秒后若没有获取到数据则不显示组件
    setTimeout(() => {
        if(name==null){
            document.getElementById("contentA").classList.add("hidden");
        }
      }, 100);

    // 模拟加载数据
    setTimeout(() => {
        name = "汉乐府";
        document.getElementById("contentA").classList.remove("hidden");
        document.getElementById("displayName").textContent = "作者：" + name;
      }, 500);
</script>
</body>
```

#### 分析结论

H5页面设置了在数据为空时不显示该组件，且数据获取的等待时间过短，导致未在规定时间内获取到数据时该组件进行隐藏，下方内容上移。而加载到数据后显示该组件，下方内容下移，从而造成页面内容抖动。

#### 修改建议

- 方案一：删除在数据为空时不显示该组件的设置。
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebVideo {
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Stack() {
        Web({ src: $rawfile('text1.html'), controller: this.controller })
          .height('100%')
          .width('100%')
          .fileAccess(true)
          .geolocationAccess(false)
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  src/main/resources/rawfile/text1.html：
  ```
  <head>
      <link rel="stylesheet" type="text/css" href="./css/index.css">
      <meta charset="UTF-8">
      <style>
          body {
            font-size: 18px;
            height: 100%;
            width: 100%;
            padding: 30px;
          }
      </style>
  </head>
  <body>
  <div id="contentA" class="hidden" style="height: 60px;width:100%;font-size: 30px;">
      <h1 id="displayName"></h1>
  </div>
  <div style="height: 80px;width:100%;font-size: 50px;margin-top:20px;">
      青青园中葵，朝露待日晞。
      阳春布德泽，万物生光辉。
      常恐秋节至，焜黄华叶衰。
      百川东到海，何时复西归？
      少壮不努力，老大徒伤悲。
  </div>
  <script>
      let name = null;
      document.getElementById("displayName").textContent = name;
  
      // 模拟加载数据
      setTimeout(() => {
          name = "汉乐府"
          document.getElementById("displayName").textContent = "作者：" + name;
        }, 500);
  </script>
  </body>
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/EskykdyBRC6_Q1Md7hXeBA/zh-cn_image_0000002659258347.png?HW-CC-KV=V1&HW-CC-Date=20261205T121436Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7AB3A6B297BEF73EE07AC82495F84053BBAA41109E890B83950FAE2C6BDAB53)
- 方案二：延长数据获取的等待时间。
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebVideo {
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Stack() {
        Web({ src: $rawfile('text2.html'), controller: this.controller })
          .height('100%')
          .width('100%')
          .fileAccess(true)
          .geolocationAccess(false)
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  src/main/resources/rawfile/text2.html：
  ```
  <head>
      <link rel="stylesheet" type="text/css" href="./css/index.css">
      <meta charset="UTF-8">
      <style>
          body {
            font-size: 18px;
            height: 100%;
            width: 100%;
            padding: 30px;
          }
  
          .hidden {
            display: none;
          }
      </style>
  </head>
  <body>
  <div id="contentA" class="hidden" style="height: 60px;width:100%;font-size: 30px;">
      <h1 id="displayName"></h1>
  </div>
  <div style="height: 80px;width:100%;font-size: 50px;margin-top:20px;">
      青青园中葵，朝露待日晞。
      阳春布德泽，万物生光辉。
      常恐秋节至，焜黄华叶衰。
      百川东到海，何时复西归？
      少壮不努力，老大徒伤悲。
  </div>
  <script>
      let name = null;
      document.getElementById("displayName").textContent = name;
      document.getElementById("contentA").classList.remove("hidden");
  
      // 1秒后若没有获取到数据则不显示组件
      setTimeout(() => {
          if(name==null){
              document.getElementById("contentA").classList.add("hidden");
          }
        }, 1000);
  
      // 模拟加载数据
      setTimeout(() => {
          name = "汉乐府";
          document.getElementById("contentA").classList.remove("hidden");
          document.getElementById("displayName").textContent = "作者：" + name;
        }, 500);
  </script>
  </body>
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/G39R0tZtT3mCXjnC_2e_aQ/zh-cn_image_0000002628899128.png?HW-CC-KV=V1&HW-CC-Date=20261205T121436Z&HW-CC-Expire=31536000000&HW-CC-Sign=73F89496876E2C775207FA431CCF7B43581350C1FDB09CA4D812BEBA6B75B9C0)
