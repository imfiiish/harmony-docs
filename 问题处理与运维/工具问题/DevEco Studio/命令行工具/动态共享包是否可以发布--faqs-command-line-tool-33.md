---
title: "动态共享包是否可以发布"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-command-line-tool-33
fileName: faqs-command-line-tool-33
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 命令行工具"
updated: "2026-10-27 03:15:02"
---
# 动态共享包是否可以发布

#### 问题现象

动态共享包是否支持发布？是否支持源码发布？如何引用发布后的动态共享包？

#### 背景知识

[HSP](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)（Harmony Shared Package）是动态共享包，包含代码、C++库、资源和配置文件，通过HSP可以实现代码和资源的共享。HSP不支持独立发布上架，而是跟随宿主应用的APP包一起发布，与宿主应用同进程，具有相同的包名和生命周期。

- 应用内HSP：在编译过程中与应用包名（bundleName）强耦合，只能给某个特定的应用使用。
- 集成态HSP：构建、发布过程中，不与特定的应用包名耦合；使用时，工具链支持自动将集成态HSP的包名替换成宿主应用包名，并且会重新签名生成一个新的HSP包，作为宿主应用的安装包，这个新的HSP也属于宿主应用HAP的应用内HSP。

#### 解决方案

- OpenHarmony三方库中心仓仅支持HAR共享包发布，不支持HSP共享包发布，如需在应用内共享HSP，从ohpm命令行工具1.3.0版本和ohpm-repo私仓1.1.0版本开始，可将HSP共享包以.tgz文件形式发布到ohpm-repo。
- HSP不支持源码发布，仅支持以.tgz文件形式发布到ohpm-repo。无法直接从私仓的HSP中拿到源码，HAR有源码模式，可以使用源码模式进行调试开发，参考源码HAR。
- 动态共享包HSP包不能直接发布在ohpm-repo内，需要以.tgz文件形式发布共享，以发布集成态HSP为例参考如下步骤：
  - 创建编译集成态HSP：
    1. 创建方-按如下步骤新建HSP模块publish_hsp：
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/_QY21BfcQO6utaQRFLrdng/zh-cn_image_0000002658928951.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2A90FB1698441CB05A523C24E6B8FEC044765202B32A91B02E4BA2A8476E2BD)
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/O-WTz2hIRaeE3xloTd3aAw/zh-cn_image_0000002658808995.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=779851FD603FC62B7DBAF034E1F787BBA087D1E1C9F0062B66990E3638F5AF4C)
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/1gAJvZVuTI68Nkz7aNkXcw/zh-cn_image_0000002628409730.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=07086D424A34CBB1F4D599A87A67508AE6B88A89D20A7909D2A203AF967241F9)
    2. 创建方-工程级build-profile.json5中useNormalizedOHMUrl配置项设置为true。
    3. 创建方-模块级build-profile.json5中integratedHsp配置项设置为true。
    4. 点击工具栏右上角Product图标切换编译模式为release：
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/O_WxBKHnQu6Xq9MEDWKpvg/zh-cn_image_0000002628569632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAD9BB881631847963013DD7AE279DA9047D891F388708BF5BEC599F489C38F4)
    5. 选中publish_hsp模块的根目录，点击Build图标，选择Make Module 'publish_hsp'启动构建可得到.tgz产物：
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/YiVsztp9Rqaag4IifstT_w/zh-cn_image_0000002658928953.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=39F2575C4F6EB49DB1CA8974585D3CE752AF3DD4C9EC5CF2E08802D3BF2DD0C3)
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/1HkLhTKNQjON5o0TY-WsMg/zh-cn_image_0000002658808997.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C0EDCA701B170DF227B415791BDD934CB29DB3DA0600A1C484B099845ABDEFF)
  - 发布HSP：
    使用[ohpm publish](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-publish)命令即可将publish_hsp-default.tgz上传至ohpm-repo私仓，私仓搭建参考[ohpm-repo私仓搭建工具](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo)：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/0JtR08jEQfifyo1-U2EbXw/zh-cn_image_0000002628409732.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=67DA2BA07BFEA0E7093A7527CEEE8C66812620DEAFFB7AD76F5E2A757571287E)
  - 引用已使用的集成态HSP：
    1. 使用方-工程级build-profile.json5中useNormalizedOHMUrl配置项设置为true。
    2. 使用方-在主模块的oh-package.json5配置文件dependencies配置依赖私有库：publish_hsp: "1.0.0"。
