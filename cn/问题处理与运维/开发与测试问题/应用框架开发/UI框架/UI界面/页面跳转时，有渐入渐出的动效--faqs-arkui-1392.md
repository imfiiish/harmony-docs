---
title: "页面跳转时，有渐入渐出的动效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1392
fileName: faqs-arkui-1392
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:38"
---
# 页面跳转时，有渐入渐出的动效

#### 问题现象

页面跳转时，有渐入渐出的动效，新旧页面内容出现重叠显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/qzkk1kbHSJKRGxWQEsUh-g/zh-cn_image_0000002658961879.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0E4C2C2C0555AF759525E3A9E6D535587BB8198FF0075D79F000AEC8D516C56)

#### 背景知识

- Web组件提供网页显示的能力。
- transition是基础的组件转场接口，用于实现一个组件出现或者消失时的动画效果。

#### 问题定位

1. 使用DevEco Testing查看该页面的组件，跳转前后的页面分别通过不同的Web组件显示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/jt3hVjTpQi-47ef4VM_kOQ/zh-cn_image_0000002628602668.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=49E5132E50FF114D016F094AF60A376D9D70BCB962C1DA7DC7355FC3D28122BD)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/SVnE_Ht0R3aY25SzyNBE9A/zh-cn_image_0000002658841939.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=8446758893B25BEED079F3EAD2EF13F8A9A13DA64721C0D820DB16B82697F335)
2. 查看跳转之后的Web组件的相关设置，发现应用transition属性设置了透明度渐变的过渡效果。
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebVideo {
    controller: webview.WebviewController = new webview.WebviewController();
    @State isShowNewWeb: boolean = false;
  
    build() {
      Stack() {
        Column() {
          Web({ src: $rawfile('VideoList.html'), controller: this.controller })
            .height('100%')
            .width('100%')
            .fileAccess(true)
            .geolocationAccess(false)
            .onLoadIntercept((event) => {
              if (event.data.getRequestUrl() === 'resource://rawfile/index_cn.html') {
                this.isShowNewWeb = true;
                return true; // 拦截此次跳转
              } else {
                return false; // 允许跳转
              }
            });
        };
  
        if (this.isShowNewWeb) {
          Web({ src: $rawfile('index_cn.html'), controller: this.controller })
            .height('100%')
            .width('100%')
            .fileAccess(true)
            .geolocationAccess(false)
            .transition(TransitionEffect.OPACITY.animation({ duration: 2000, curve: Curve.Ease })); // 设置透明度渐变的过渡效果
        }
      }
      .height('100%')
      .width('100%');
    }
  }
  ```

#### 分析结论

在页面跳转过程中，使用新的Web组件呈现内容，同时对跳转后的Web组件应用transition属性设置了透明度渐变转场效果。

#### 修改建议

- 方案一：不使用新的Web组件来显示页面，而是在原来的Web组件上进行页面跳转。
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct SolutionOne {
    controller: webview.WebviewController = new webview.WebviewController();
  
    build() {
      Stack() {
        Column() {
          Web({ src: $rawfile('VideoList.html'), controller: this.controller })
            .height('100%')
            .width('100%')
            .fileAccess(true)
            .geolocationAccess(false)
          // 不对视频播放页面进行拦截，在原来的Web组件上进行页面跳转
        };
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  src/main/resources/rawfile/VideoList.html：
  ```
  <!DOCTYPE html>
  <html lang="zh">
  <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
      <title>视频列表</title>
      <style>
          body {
            font-family: 'Segoe UI', sans-serif;
            margin: 0;
            padding: 20px;
            color: #333;
          }
  
          /* 视频列表容器 */
          .video-list {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)));
            gap: 20px;
            max-width: 1400px;
            margin: 0 auto;
          }
  
          /* 视频卡片 */
          .video-card {
            display: flex;           /* 启用 Flexbox */
            background-color: #f1f3f5;
            border-radius: 12px;
            overflow: hidden;
            transition: all 0.3s ease;
            position: relative;
          }
  
          .video-text {
            text-align: center;
            width: 100px;
            margin-top: 40px;
          }
  
          .video-thumbnail {
            width: 150px;
            height: 100px;
            object-fit: contain;
            display: block;
            margin-left: 10px;
          }
  
      </style>
  </head>
  <body>
  
  <h1 style="font-size: 16px;">视频列表</h1>
  
  <div class="video-list">
      <!-- 视频项 1 -->
      <div class="video-card" onclick="newPage()">
          <!-- "img/poster1.PNG"需要替换为开发者需要的图片资源文件 -->
          <img src="img/poster1.PNG" alt="视频封面" class="video-thumbnail">
          <div class="video-text"> 视频1</div>
      </div>
  
      <!-- 视频项 2 -->
      <div class="video-card">
          <!-- "img/poster2.PNG"需要替换为开发者需要的图片资源文件 -->
          <img src="img/poster2.PNG" alt="视频封面" class="video-thumbnail">
          <div class="video-text"> 视频2</div>
      </div>
  </div>
  
  <script>
      function newPage() {
          // 跳转到新页面
          window.location.href = "./index_cn.html";
      }
  </script>
  
  </body>
  </html>
  ```
  src/main/resources/rawfile/index_cn.html：
  ```
  <!DOCTYPE html>
  <html lang="en">
  
  <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>测试页面</title>
      <style>
          * {
              padding: 0;
              margin: 0;
          }
  
          body {
              width: 100vw;
              height: 100vh;
              box-sizing: border-box;
          }
  
          .page {
              display: flex;
              flex-direction: column;
              justify-content: flex-start;
              align-items: flex-start;
              width: 100%;
              height: 100%;
              box-sizing: border-box;
          }
  
          .video-box {
              width: 100%;
              display: flex;
              flex-direction: column;
              justify-content: start;
              align-items: center;
              box-sizing: border-box;
              margin-top: 20px;
          }
  
          .myVideo {
              width: 100%;
              height: calc(100vw * 9 / 16);
              object-fit: contain;
              background-color: black;
          }
      </style>
  </head>
  
  <body>
  <div class="page">
      <h1 style="margin-left: 100px;margin-top: 20px">网页视频显示</h1>
      <div class="video-box">
          <video autoplay muted loop class="myVideo" controls>
              <!-- "www.example.mp4"需要替换为开发者需要的视频资源文件 -->
              <source src="www.example.mp4" type="video/mp4">
          </video>
      </div>
  
      <div style="margin-top: 40px; margin-left: 20px">
          <h2>视频简介</h2>
          <div style="margin-top: 10px">
              该网页视频为示例视频
          </div>
      </div>
  </div>
  
  </body>
  
  </html>
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/jdskj7hzS--H8thableYQA/zh-cn_image_0000002628762568.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7882D9FF0B49FD3410160EFD3841475A5090E4EAFCA64EBA782BFC8458447E3)
- 方案二：跳转后的Web组件不设置透明度渐变的过渡效果。
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct SolutionTwo {
    controller: webview.WebviewController = new webview.WebviewController();
    @State isShowNewWeb: boolean = false;
  
    build() {
      Stack() {
        Column() {
          Web({ src: $rawfile('VideoList.html'), controller: this.controller })
            .height('100%')
            .width('100%')
            .fileAccess(true)
            .geolocationAccess(false)
            .onLoadIntercept((event) => {
              console.info('url:' + event.data.getRequestUrl());
              if (event.data.getRequestUrl() === 'resource://rawfile/index_cn.html') {
                this.isShowNewWeb = true;
                return true; // 拦截此次跳转
              } else {
                return false; // 允许跳转
              }
            });
        };
  
        if (this.isShowNewWeb) {
          Web({ src: $rawfile('index_cn.html'), controller: this.controller })
            .height('100%')
            .width('100%')
            .fileAccess(true)
            .geolocationAccess(false)
          // 不设置透明度由浅到深的转场效果
        }
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  src/main/resources/rawfile/VideoList.html：
  ```
  <!DOCTYPE html>
  <html lang="zh">
  <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
      <title>视频列表</title>
      <style>
          body {
            font-family: 'Segoe UI', sans-serif;
            margin: 0;
            padding: 20px;
            color: #333;
          }
  
          /* 视频列表容器 */
          .video-list {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)));
            gap: 20px;
            max-width: 1400px;
            margin: 0 auto;
          }
  
          /* 视频卡片 */
          .video-card {
            display: flex;           /* 启用 Flexbox */
            background-color: #f1f3f5;
            border-radius: 12px;
            overflow: hidden;
            transition: all 0.3s ease;
            position: relative;
          }
  
          .video-text {
            text-align: center;
            width: 100px;
            margin-top: 40px;
          }
  
          .video-thumbnail {
            width: 150px;
            height: 100px;
            object-fit: contain;
            display: block;
            margin-left: 10px;
          }
  
      </style>
  </head>
  <body>
  
  <h1 style="font-size: 16px;">视频列表</h1>
  
  <div class="video-list">
      <!-- 视频项 1 -->
      <div class="video-card" onclick="newPage()">
          <!-- "img/poster1.PNG"需要替换为开发者需要的图片资源文件 -->
          <img src="img/poster1.PNG" alt="视频封面" class="video-thumbnail">
          <div class="video-text"> 视频1</div>
      </div>
  
      <!-- 视频项 2 -->
      <div class="video-card">
          <!-- "img/poster2.PNG"需要替换为开发者需要的图片资源文件 -->
          <img src="img/poster2.PNG" alt="视频封面" class="video-thumbnail">
          <div class="video-text"> 视频2</div>
      </div>
  </div>
  
  <script>
      function newPage() {
          // 跳转到新页面
          window.location.href = "./index_cn.html";
      }
  </script>
  
  </body>
  </html>
  ```
  src/main/resources/rawfile/index_cn.html：
  ```
  <!DOCTYPE html>
  <html lang="en">
  
  <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>测试页面</title>
      <style>
          * {
              padding: 0;
              margin: 0;
          }
  
          body {
              width: 100vw;
              height: 100vh;
              box-sizing: border-box;
          }
  
          .page {
              display: flex;
              flex-direction: column;
              justify-content: flex-start;
              align-items: flex-start;
              width: 100%;
              height: 100%;
              box-sizing: border-box;
          }
  
          .video-box {
              width: 100%;
              display: flex;
              flex-direction: column;
              justify-content: start;
              align-items: center;
              box-sizing: border-box;
              margin-top: 20px;
          }
  
          .myVideo {
              width: 100%;
              height: calc(100vw * 9 / 16);
              object-fit: contain;
              background-color: black;
          }
      </style>
  </head>
  
  <body>
  <div class="page">
      <h1 style="margin-left: 100px;margin-top: 20px">网页视频显示</h1>
      <div class="video-box">
          <video autoplay muted loop class="myVideo" controls>
              <!-- "www.example.mp4"需要替换为开发者需要的视频资源文件 -->
              <source src="www.example.mp4" type="video/mp4">
          </video>
      </div>
  
      <div style="margin-top: 40px; margin-left: 20px">
          <h2>视频简介</h2>
          <div style="margin-top: 10px">
              该网页视频为示例视频
          </div>
      </div>
  </div>
  
  </body>
  
  </html>
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/ref1Qh0rQQiL6No6U10s2w/zh-cn_image_0000002658961881.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=5752CD17B9E469DC7266520DEFD4264F10A881E9247BF67F58059E9FE7096AD8)
