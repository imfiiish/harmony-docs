---
title: "通用云开发模板"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-emptyability
fileName: agc-harmonyos-clouddev-emptyability
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 附录：云开发工程模板"
updated: "2026-11-28 01:34:28"
---
# 通用云开发模板

#### 适用范围

|  |  |
| --- | --- |
| 模板名称 | 通用云开发模板（[CloudDev]Empty Ability） |
| 模板说明 | DevEco Studio内预置的端云一体化开发模板。当前使用Cloud Foundation Kit（云开发服务，包括云函数、云数据库和云存储）搭建了基础的演示项目，不含业务属性。您可参考模板学习如何进行基础的端云工程开发，后续开发时可删除预置的页面代码。 |
| 支持的应用类型 | HarmonyOS应用元服务 |

#### 效果图

以下为通用云开发模板主要功能模块的效果图。

| 功能模块 | 效果图 | 功能说明 |
| --- | --- | --- |
| 云函数 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/J2oTo2YRSGS1kRP6WunPgw/zh-cn_image_0000002279416936.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=62266DFB16E0DCC7F168F2CFF28EF2EF2375A08646584243D1CEED0BA7809ACC) | 点击“Generate Global Unique ID”时，调用云函数SDK执行部署在HarmonyOS 开发者中心的云对象“id-generator”，生成UUID。 |
| 云数据库 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/AioYeh65QuiFrWbkr83-FA/zh-cn_image_0000002533828117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A2D21519813AFD65D8E0D0BD4D9F3E8AB99C34CA75C1430820472E17CE20741) | 点击“New”创建数据，可在HarmonyOS 开发者中心查看到创建的数据。 |
| 云存储 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/pSEt5dsLS3y6nDkSTdqVGQ/zh-cn_image_0000002279426024.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C40C9C0FB945DD0B6FBC8BEFE92B38D0AF191D10BFCB9BBDE21D245ADD06328) | 点击“Upload Image”上传本地图片，成功后可获取图片链接。 |

#### 体验模板

如您希望在设备上亲自体验该模板的功能和页面效果，可按如下流程操作：

1. 使用模板创建端云一体化开发工程。
2. 将云侧工程一键部署至HarmonyOS 开发者中心。
3. 配置云存储安全策略。
  由于端云一体化开发工程的初始化代码未[配置AccessToken](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudcommon#getaccesstoken)，因此您还需配置云存储的安全策略为始终可读写，否则会导致云存储无法上传文件。具体操作如下：
  1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
  2. 在左上角的应用列表中点击“切换至项目”，选择您的项目。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/2eUopCU9QO6nNwSMKhEMeg/zh-cn_image_0000002765419093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=12F3F353FC34370EA8BDC5583534344F5A87C5057E08C832B9E51AD138492BAB)
  3. 选择“开放能力配置 > 云存储”，进入云存储页面。
  4. 选择“安全”页签，在“配置策略”页面修改默认安全策略为始终可读写后，点击“发布”。
    ```
    agc.cloud.storage[
        match: /{bucket}/{path=**} {
            allow read, write: if true;
        }
    ]
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/qc4svAq1S36lEWf6ZFM5MA/zh-cn_image_0000002492564672.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=E86481692AB2B6E2C513C7F57B28F592751DB45E37ED96096CA3B586E4281002)
4. 将模板工程推包到手机上，在手机上开通应用访问数据权限，即可开始体验模板。
  当前自动签名仅支持“[关联注册应用进行签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-auto#section6333421192714)”方式。
  如使用模拟器体验，请参考[使用模拟器调试](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-emulator)操作。
