---
title: "如何实现资源替换overlay机制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-164
fileName: faqs-ability-164
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:48"
---
# 如何实现资源替换overlay机制

#### 问题现象

HarmonyOS如何实现资源替换的静态overlay以及动态overlay？

#### 背景知识

- overlay机制：overlay是一种资源替换机制，针对不同品牌、产品的显示风格，开发者可以在不重新打包HAP的情况下，通过配置和使用overlay资源包，实现应用界面风格变换。overlay资源包只包含资源文件、资源索引文件和配置文件。
- 静态overlay机制：在应用安装时已确定的资源包（如主题、图标、多语言文本等）。这些资源包作为HAP（Harmony Ability Package）的一部分被固化到应用中，初始状态（启用/禁用）在安装时设定。
- 动态overlay机制：通过运行时API动态切换静态overlay资源包状态（启用/禁用）的机制。它不修改资源内容，而是控制静态资源包的生效状态。
- HSP（Harmony Shared Package）是动态共享包，包含代码、C++库、资源和配置文件，通过HSP可以实现代码和资源的共享。HSP不支持独立发布上架，而是跟随宿主应用的APP包一起发布，与宿主应用同进程，具有相同的包名和生命周期。
- addResource：应用运行时加载指定的资源路径，实现资源覆盖。
- overlay.setOverlayEnabled：设置当前应用中overlay特征module的禁用使能状态。

#### 解决方案

|  | 动态overlay | 静态overlay |
| --- | --- | --- |
| overlay资源包类型 | HAP/HSP | HSP |
| 核心API | ResourceManager.addResource/removeResource | overlay.setOverlayEnabled |
| 应用场景 | 静态资源定制（多语言、主题）。 | 动态UI交互（导航菜单、浮动面板）。 |

1. 利用静态overlay机制实现资源替换：
  1. 主应用EntryAbility中使能静态overlay：
    ```
    // EntryAbility.ets文件
    onCreate(): void {
      this.context.getApplicationContext().setColorMode(ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET);
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onCreate');
      // 系统默认使能，这里可以不设置
      overlay.setOverlayEnabled('staticOverlay', true, (err) => {
        if (err) {
          hilog.error(DOMAIN, 'testTag', 'err code: ' + err.code + ' ' + 'message:' + err.message);
          return;
        }
        console.info('setOverlayEnabled success');
      });
    }
    ```
  2. 主应用Index页面中使用Resource目录下的“bg.png”文件:
    ```
    // Index.ets
    @Entry
    @Component
    struct Index {
    
      build() {
        RelativeContainer() {
          Image($r('app.media.bg'))
            .width(100)
            .height(100)
            .alignRules({
              center: { anchor: '__container__', align: VerticalAlign.Center },
              middle: { anchor: '__container__', align: HorizontalAlign.Center }
            })
        }
        .height('100%')
        .width('100%')
      }
    }
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/f1Roj8iWRDis_swjtxWg6A/zh-cn_image_0000002658870847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=7647AF9E06D6DC0B3C261B1EE31D38694030A4D2D902F907274377A7F901CBA0)
  3. 创建静态overlay资源包staticOverlay.hsp，Resource目录中也有“bg.png”文件，路径和entry相同：
    - 使用DevEco Studio创建HSP模块，和正常创建HSP步骤一致，不再赘述。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/gd9V-V7nRM299Xu4xkubWg/zh-cn_image_0000002628791472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A086E094AB1B265B7687C186A4FDF8E38809C20349F3D4364D77C957F09B8F0)
    - staticOverlay.hsp中module.json5配置：
      targetModuleName和targetPriority标签需要单独设置。
      targetModuleName：字符串类型，指定要overlay的应用中的目标moduleName，这里需要替换Entry的资源，所以设置为Entry的moduleName。
      targetPriority：整数类型，指定overlay优先级。
      ```
      // staticOverlay module.json5
      {
        "module": {
          "name": "staticOverlay",
          "type": "shared",
          "description": "$string:shared_desc",
          "deviceTypes": [
            "phone"
          ],
          "deliveryWithInstall": true,
          "pages": "$profile:main_pages",
          "targetModuleName": "entry",
          "targetPriority": 1
        }
      }
      ```
  4. 编译静态overlay资源包staticOverlay.hsp：
    由于静态overlay需要替换实现主Entry包中的资源，所以需要注意的是，要在DevEco Studio上Run->Edit Configurations中选中entry包进行勾选“Deploy Multi Hap/Hsp Packages”选项，打包编译时会将静态资源包编译到应用HAP中：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/NgBP8jM4RluUYaeIeiPRNg/zh-cn_image_0000002658990787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3E35675C3431AB00F719611A5C2E913AC108F71FBEE1D39B904D0A4EABED5A4)
    执行编译后，在静态资源包这里会看到编译生成了编译产物：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/T5dmwaCfSCGb0GiClotM5w/zh-cn_image_0000002628631570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=B56DB7831331D0EA0ED00738CC1D7002D8F1AAB64DD7B9AE875931582210A444)
  5. 最终，应用安装后的效果为：
    staticOverlay包中“bg.png”资源替换了entry包中的“bg.png”，资源文件的路径、名称要和被替换包中资源文件一致。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/ofVM9SCHQBuX6IkTEIvfBQ/zh-cn_image_0000002658870849.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB753AFC3FC86998C59C3D259B54B52BB226FC09981D46AE08F616524136CCF0)
2. 利用动态overlay机制实现资源替换：
  1. 主应用Index页面中使用Resource目录下的“bg.png”文件:
    ```
    // Index1.ets
    import { common } from '@kit.AbilityKit';
    
    @Entry
    @Component
    struct Index1 {
      context: common.Context = this.getUIContext().getHostContext() as common.Context;
      @State image: PixelMap = this.context.resourceManager.getDrawableDescriptor($r('app.media.bg').id).getPixelMap();
    
      build() {
        RelativeContainer() {
          Image(this.image)
            .width(100)
            .height(100)
            .alignRules({
              center: { anchor: '__container__', align: VerticalAlign.Center },
              middle: { anchor: '__container__', align: HorizontalAlign.Center }
            }).onClick(()=> {
              let path = this.context.bundleCodeDir + '/dynamicOverlay.hsp';
              try {
                this.context.resourceManager.addResource(path);
                this.image = this.context.resourceManager.getDrawableDescriptor($r('app.media.bg').id).getPixelMap();
              } catch (error) {
                let code: number = (error as BusinessError<number>).code;
                let message: string = (error as BusinessError<string>).message;
                console.error(`addResource failed, error code: ${code}, message: ${message}.`);
              }
          })
        }
        .height('100%')
        .width('100%')
      }
    }
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/MEFvagZoQy6rQGTFf-R-Hw/zh-cn_image_0000002628791474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=540BDC0DB1B99F9CF5FABE05E2C82891A5814DDE16318532BE2907B2E8907738)
  2. 创建动态overlay资源包dynamicOverlay.hsp，Resource目录中也有“bg.png”文件，路径和entry相同：
    - 使用DevEco Studio创建HSP，和正常创建HSP步骤一致，不再赘述。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/J1SKGqUmQoCQOByyMNuY4Q/zh-cn_image_0000002658990789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=87C82B59FA449D201BE1CCFA4E279BC8863E8F37AE1DFAAC0E591A1AF2FC1B18)
    - dynamicOverlay.hsp中module.json5配置：（动态overlay不需要配置targetModuleName和targetPriority标签）。
      ```
      // dynamicOverlay module.json5
      {
        "module": {
          "name": "dynamicOverlay",
          "type": "shared",
          "description": "$string:shared_desc",
          "deviceTypes": [
            "phone"
          ],
          "deliveryWithInstall": true,
          "pages": "$profile:main_pages"
        }
      }
      ```
  3. 编译动态overlay资源包dynamicOverlay.hsp，和上述静态overlay资源包编译步骤一致，不再赘述。
  4. 应用安装后，点击图标运行效果预览：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/01koVHw1TLGIjXJ11EogDA/zh-cn_image_0000002628631572.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=6392CC58A839DD14BD2492BF63A553026D2F3945F7D33D7696D2DC8BFCCD797E)
