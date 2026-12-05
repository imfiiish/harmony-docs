---
title: "如何判断应用是release包还是debug包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-171
fileName: faqs-ability-171
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:49"
---
# 如何判断应用是release包还是debug包

#### 问题现象

如何判断应用是否为release包？

#### 解决方案

- 方法1：通过命令行：
  - bm dump -n [bundleName] |grep appProvisionType：判断应用程序签名证书文件的类型来判断release还是debug。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/i77uTEZ1TLaruZsOCgR6PA/zh-cn_image_0000002628791476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EB263C31BF65AC2B0DE88BCB36C01D2EB6ED5F9DB8D1E5A07099309164198B3)
  - bm dump -n [bundleName] |grep debug：标识应用是否处于调试模式，取值为true表示应用处于调试模式，取值为false表示应用处于非调试模式，以及应用程序签名证书文件的类型。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/Ser697PFRu6xODpjCyhu1w/zh-cn_image_0000002658990791.png?HW-CC-KV=V1&HW-CC-Date=20261205T121411Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9723826C77474F82BA1849E81C7F9E14CD77DE0BBA9418ACD90A8E7FC3F045A)
- 方法2：通过bundleManager.getBundleInfoForSelf获取自身的应用程序信息：
  - ApplicationInfo.appProvisionType表示应用程序签名证书文件的类型，分为debug和release两种类型。示例代码如下：
    ```
    import { bundleManager } from '@kit.AbilityKit';
    import { BusinessError } from '@kit.BasicServicesKit';
    
    @Entry
    @Component
    struct Index {
    
      build() {
        RelativeContainer() {
          Text('查询应用程序信息')
            .id('HelloWorld')
            .fontSize('25vp')
            .fontWeight(FontWeight.Bold)
            .alignRules({
              center: { anchor: '__container__', align: VerticalAlign.Center },
              middle: { anchor: '__container__', align: HorizontalAlign.Center }
            })
            .onClick(() => {
              let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION;
              bundleManager.getBundleInfoForSelf(bundleFlags).then((data) => {
                let appProvisionType = data.appInfo.appProvisionType;
                console.info(`应用签名证书类型: ${appProvisionType}`);
              }).catch((err: BusinessError) => {
                console.info(`code: ${err.code}; message: ${err.message}`);
              });
            })
        }
        .height('100%')
        .width('100%')
      }
    }
    ```
- 方法三：在编译构建时，Hvigor会生成BuildProfile类，可以通过该类在运行时获取编译构建参数，BuildProfile.BUILD_MODE_NAME即为编译模式。参考链接：获取自定义编译参数-能力说明。
