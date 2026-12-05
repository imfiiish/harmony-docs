---
title: "平板或PC上，视频布局异常且播放时黑屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-552
fileName: faqs-arkui-552
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:33"
---
# 平板或PC上，视频布局异常且播放时黑屏

#### 问题现象

应用在平板或PC上，视频宽度没有占满整个屏幕且播放时出现黑屏无法播放。

#### 背景知识

- Web：提供具有网页显示能力的Web组件。应用可以在页面中使用Web组件，嵌入Web页面内容，以降低开发成本，提升开发、运营效率。
- mixedMode：设定当安全源尝试从非安全源加载资源时的行为，默认值为MixedMode.None，即禁止安全源从非安全源加载内容。
- video：HTML5中用于嵌入视频内容的标签，支持自动播放、全屏、尺寸控制等属性。

#### 问题定位

1. 使用DevEco Testing查看页面布局，发现视频是通过Web组件中的video标签展示。
2. 根据布局排查video组件的宽度，是否与设备屏幕宽度一致。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/v4eH1XB4SLGKLhe1uApzSg/zh-cn_image_0000002628551556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C61A1BA0FCB9C4897CF0A3F021AC00B4305EB2396683AA1C0F8F8340D1941B4)
3. 播放视频时根据关键字“This request has been blocked”排查日志，发现应用在使用了HTTPS协议的Web页面加载了使用HTTP协议的视频。
  ```
  Mixed Content: The page at 'xxx' was loaded over HTTPS, but requested an insecure video 'xxx'. This request has been blocked; the content must be served over HTTPS.", source: xxx
  ```

#### 分析结论

1. video组件的width设置错误，没有与设备屏幕宽度一致。
2. Web页面的协议和video资源路径的协议不一致，导致无法加载资源。

#### 修改建议

1. 设置video组件的width属性为100%，使其宽度与屏幕宽度一致。核心示例代码如下：
  ```
  <!DOCTYPE html>
  <html lang="zh-CN">
  <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>视频异常</title>
  </head>
  <body>
  <div class="content">
      <video width="100%" controls>
          <!-- 替换为实际地址 -->
          <source src="example.mp4" type="video/mp4">
      </video>
  </div>
  </body>
  </html>
  ```
2. 将Web页面内所有资源文件路径的协议与Web页面的协议类型保持一致或者设置Web组件中的mixedMode属性使其允许加载HTTP和HTTPS混合内容，核心示例代码如下：
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  export struct WebVideoIndex {
    private controller: WebviewController = new webview.WebviewController();
  
    build() {
      Column() {
        Web({ src: $rawfile('webVideo.html'), controller: this.controller })  // 加载本地html页面
          .width('100%')
          .mixedMode(MixedMode.All); // 设置Web组件中的mixedMode属性使其允许加载HTTP和HTTPS混合内容
      }
      .width('100%')
      .height('100%');
    }
  }
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/QQzv_eNFShidQAEhBIETYg/zh-cn_image_0000002628391676.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=335465F877D6E698C95A1342DD60E87771F6B2C6F626D43011E71487B88A97C1)
