---
title: "ArkWeb视频横屏全屏播放问题定位"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkweb-kit-troubleshooting-0004
fileName: arkweb-kit-troubleshooting-0004
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb） > 故障排查"
updated: "2026-10-27 03:21:52"
---
# ArkWeb视频横屏全屏播放问题定位

#### 问题现象

H5页面视频点击全屏后，视频页面只能保持竖屏全屏显示，未能跟随屏幕横竖屏变化。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/ifNasVJkTBy2Ms4eGx0Gjg/zh-cn_image_0000002768114830.png?HW-CC-KV=V1&HW-CC-Date=20261205T121435Z&HW-CC-Expire=31536000000&HW-CC-Sign=C66217D1DB4E0C1C0452B29E7B60D000F768503697A33A96F82DBD9A1D86E275)

#### 定位过程

1. 通过DevEco Testing查看视频页面所在组件，该组件为Web组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/wtmCFRLlTZiOu9vc7oxxWA/zh-cn_image_0000002797434787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121435Z&HW-CC-Expire=31536000000&HW-CC-Sign=B85EEB88934EB7B9BE6187703F3132F7B52A0F39575FAC514F2AE04F61A42D46)
2. 全局搜索setPreferredOrientation方法，查看应用是否设置了横竖屏切换。
  ```
      import { webview } from '@kit.ArkWeb';
      import { window } from '@kit.ArkUI';
      import { common } from '@kit.AbilityKit';
  
      @Entry
      @Component
      struct Index {
        controller: webview.WebviewController = new webview.WebviewController();
        context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
        aboutToAppear(): void {
          window.getLastWindow(this.context).then((lastWindow) => {
            lastWindow.setWindowLayoutFullScreen(true);
          });
        }
  
        build() {
          Column() {
            // $rawfile('index_cn.html')需要替换为开发者需要的网页资源文件
            Web({ src: $rawfile('index_cn.html'), controller: this.controller })
              .height('100%')
              .width('100%')
              .fileAccess(true)
              .geolocationAccess(false)
              .onFullScreenEnter(() => {
                // 未使用setPreferredOrientation设置旋转屏幕
              })
              .onFullScreenExit(() => {
                // 未使用setPreferredOrientation设置旋转屏幕
              });
          }
          .height('100%')
          .width('100%');
        }
      }
  ```

#### 分析结论

应用未使用setPreferredOrientation，Web组件全屏时未触发屏幕旋转功能，导致视频竖屏全屏播放，不能横屏全屏播放。

#### 修改建议

使用setPreferredOrientation，在Web组件全屏时设置屏幕旋转功能。

```
import { webview } from '@kit.ArkWeb';
import { window } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  controller: webview.WebviewController = new webview.WebviewController();
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;

  aboutToAppear(): void {
    window.getLastWindow(this.context).then((lastWindow) => {
      lastWindow.setWindowLayoutFullScreen(true);
    });
  }

  private changeOrientation(isLandscape: boolean) {
    window.getLastWindow(this.context).then((lastWindow) => {
      lastWindow.setPreferredOrientation(isLandscape ? window.Orientation.LANDSCAPE : window.Orientation.PORTRAIT); // 设置屏幕旋转
      lastWindow.setWindowSystemBarEnable(isLandscape ? [] : ['status', 'navigation']); // 设置沉浸式全屏
    });
  }

  build() {
    Column() {
      Web({ src: $rawfile('index_cn.html'), controller: this.controller })
        .height('100%')
        .width('100%')
        .fileAccess(true)
        .geolocationAccess(false)
        .onFullScreenEnter(() => {
          this.changeOrientation(true);
        })
        .onFullScreenExit(() => {
          this.changeOrientation(false);
        });
    }
    .height('100%')
    .width('100%');
  }
}
```

src/main/resources/rawfile：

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

        .descriptions {
            width: 100%;
            height: 78px;
            padding: 8px 0;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            margin-bottom: 12px;
            box-sizing: border-box;
            margin-top: 96px;
            padding-left: 16px;
        }

        .title {
            color: rgba(0, 0, 0, 0.9);
            font-size: 30px;
            font-weight: 700;
            line-height: 40px;
            height: 40px;
        }

        .sub-title {
            color: rgba(0, 0, 0, 0.6);
            font-size: 14px;
            font-weight: 400;
            line-height: 19px;
        }

        .video-box {
            width: 100%;
            display: flex;
            flex-direction: column;
            justify-content: start;
            align-items: center;
            box-sizing: border-box;
            margin-top: 200px;
        }

        .img-subtitle {
            color: black;
            font-size: 16px;
            font-weight: 400;
            line-height: 21px;
            margin-top: 8px;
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
    <div class="video-box">
        <video autoplay muted loop class="myVideo" controls>
            <!-- www.example.mp4需要替换为开发者需要的视频资源 -->
            <source src="www.example.mp4" type="video/mp4">
        </video>
    </div>
</div>

</body>

</html>
```

效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/1tOjCw83RIC8uOp1gZ6YOQ/zh-cn_image_0000002797394765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121435Z&HW-CC-Expire=31536000000&HW-CC-Sign=A12497DA813B66F8E0B005C7876A7D24D5640883F7E4287EF982025604D4A830)
