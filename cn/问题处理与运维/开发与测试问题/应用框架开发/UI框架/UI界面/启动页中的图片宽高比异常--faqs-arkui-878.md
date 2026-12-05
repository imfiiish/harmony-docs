---
title: "启动页中的图片宽高比异常"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-878
fileName: faqs-arkui-878
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:43"
---
# 启动页中的图片宽高比异常

#### 问题现象

应用启动时，启动页显示的图片显示异常，图片中的字体存在明显的拉伸痕迹，文字整体被压扁了。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/_CQMjPBuQT-5zLGt2fKVPg/zh-cn_image_0000002658918839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A6BC0BDBDE6065360E887747F6E95BEEB64A81E3BB7B2D4B2745CFF49263902)

#### 背景知识

- setPreferredOrientation：设置主窗口的显示方向属性。
- objectfit：设置图片的填充效果。
- ImageFit枚举：ImageFit.Fill不保持宽高比进行放大缩小，使得图片或视频充满显示边界，对齐方式为水平居中。
- abilities标签中的orientation配置，可以标识当前UIAbility组件启动时的方向，支持配置枚举，或启动方向资源索引。

#### 问题定位

1. 观察应用竖屏冷启动过程，启动页短暂竖屏展示（其中的文字显示异常）后切换为横屏展示（文字显示正常）之后再进入应用首页。
2. 使用DevEcoTesting的UIViewer工具检查UI结构，启动页中使用了Image组件展示图片。查找原始图片资源，确认其宽高是1920*1080，适合横屏展示，但此时是竖屏显示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/FnrwFTZYT22g5WBh-eIF7w/zh-cn_image_0000002628399624.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=882C55B34EC37037A46E9799CAF97D3D243E6B5DEC1976D57519D7A27AB413E1)
3. 检查Image组件采用的填充效果。是ImageFit.Fill。
  ```
  Image($r('app.media.back_font'))
    .objectFit(ImageFit.Fill)
  ```

#### 分析结论

应用冷启动时，拉起启动页未提前切换至横屏。启动页竖屏展示，且图片未保持宽高比缩放，导致启动页中的文字字体宽度不足，辨识度低。

#### 修改建议

- 建议在拉起启动页前（推荐在EntryAbility的onWindowStageCreate方法中）提前旋转屏幕至横屏。
  ```
  import { UIAbility } from '@kit.AbilityKit';
  import { window } from '@kit.ArkUI';
  
  export default class EntryAbility extends UIAbility {
    onWindowStageCreate(windowStage: window.WindowStage): void {
  
      windowStage.loadContent('pages/SplashPage', (err) => {
        if (err.code) {
          // 异常处理
          return;
        }
        // 获取主窗口
        windowStage.getMainWindow((err, data) => {
          // 切换窗口方向为横屏
          data.setPreferredOrientation(window.Orientation.AUTO_ROTATION_LANDSCAPE_RESTRICTED);
        });
      });
    }
  }
  ```
  效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/NqI7i4kLT7Ge7GvfmA3DoA/zh-cn_image_0000002658798891.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=69294826123F2C0F1C4282766014A384FC9BA0EAA05C1B4E254CF6B50461A9AF)
- 横屏应用可以配置应用仅支持横屏。在module.json5文件中，该文件的路径是src>main>module.json5，abilities标签下的当前UIAbility（默认是EntryAbility）中，添加orientation配置项，值为auto_rotation_landscape_restricted，可以根据实际需要调整。
  ```
  {
    "module": {
      "name": "entry",
      "type": "entry",
      "description": "$string:module_desc",
      "mainElement": "EntryAbility",
      "deviceTypes": [
        "phone"
      ],
      "deliveryWithInstall": true,
      "installationFree": false,
      "pages": "$profile:main_pages",
      "abilities": [
        {
          "name": "EntryAbility",
          "srcEntry": "./ets/entryability/EntryAbility.ets",
          "description": "$string:EntryAbility_desc",
          "icon": "$media:layered_image",
          "label": "$string:EntryAbility_label",
          "startWindowIcon": "$media:startIcon",
          "startWindowBackground": "$color:start_window_background",
          "exported": true,
          // 配置当前UIAbility组件启动时的方向为（反向）横向
          "orientation": "auto_rotation_landscape_restricted",
          "skills": [
            {
              "entities": [
                "entity.system.home"
              ],
              "actions": [
                "ohos.want.action.home"
              ]
            }
          ]
        }
      ],
    }
  }
  ```
  效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/Tmx0bn42T0SHRdo-hi6i4g/zh-cn_image_0000002628559536.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=C02929C8016F19A318F49B7C3AE712909C81839CBCD48B239F2D5F92812D0980)
- 将Image组件的填充效果改为保持宽高比缩放，但该方案可能会导致竖屏显示时图片中的文字缩小/放大。
  ```
  @Entry
  @Component
  struct SplashPage {
    build() {
      Column() {
        Image($r('app.media.back_font'))
        // 配置图片保持宽高比适当缩放，水平居中，填充视图
          .objectFit(ImageFit.Auto)
      }
      .height('100%')
      .width('100%')
    }
  }
  ```
  效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/BVjV3AfuRgyuLBSo0Qv_LQ/zh-cn_image_0000002658918847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121426Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F195F401038718386912779E9DD458A18E307A3A73EAEB3B320669A409C2FA9)
