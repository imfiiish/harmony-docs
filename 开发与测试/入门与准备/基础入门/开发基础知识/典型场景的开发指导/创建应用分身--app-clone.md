---
title: "创建应用分身"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/app-clone
fileName: app-clone
lang: cn
section: "开发与测试 > 入门与准备 > 基础入门 > 开发基础知识 > 典型场景的开发指导"
updated: "2026-11-30 07:04:49"
---
# 创建应用分身

应用分身能在一个设备上安装多个相同的应用，实现多个账号同时登录并独立运行。主要应用场景有社交账号双开、游戏大小号双开等，无需账号切换，从而省去频繁登录的繁琐。

创建应用分身之后，桌面上会出现多个相同图标的应用，其中带有下角标的应用图标表示分身应用。

主应用与分身应用之间的关系如下：

- 主应用和分身应用共享同一个应用。例如，当主应用更新/升级时，主应用与分身应用都会同步更新，包括应用的图标（icon）和名称（label）、应用的新特性等。
- 主应用和分身应用，其对应的使能和相关配置都是独立的，数据也是彼此隔离。
- 主应用被卸载时，所有分身应用也会同步卸载。卸载分身应用时，不会影响主应用。

以下图片展示了应用分身的效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/ktZtrxkzSTaIXmQCGta9Hw/zh-cn_image_0000002797990772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121321Z&HW-CC-Expire=31536000000&HW-CC-Sign=634E42E9D19C310C7A64034CC66AACDFB02B4DFA93E450FEA21A8AAB8D911E4D)

#### 约束与限制

输入法应用配置分身无效，无法创建应用分身。

#### 应用分身的开发步骤

1. 配置应用分身的方法。
  在工程项目中对AppScope/app.json5配置文件配置[multiAppMode](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/app-configuration-file#multiappmode标签)字段。具体配置如下：
  ```
  {
    "app": {
      // ...
      "multiAppMode": {
        "multiAppModeType": "appClone",
        "maxCount": 2
      }
    }
  }
  ```
2. 创建分身应用。
  - 首先将已配置好的工程编译打包安装到设备上。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/vu0EznUAQ8ekFenyb8zeXA/zh-cn_image_0000002826630645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121321Z&HW-CC-Expire=31536000000&HW-CC-Sign=525D99DD96B31BC49D5C20AE74272566CC2FD916F64E08B2169C9937E6DE546B)
  - 然后打开设置>系统>应用分身，点击“创建分身”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/FqWjmwPYSO-QKa7in4dsRg/zh-cn_image_0000002826510703.png?HW-CC-KV=V1&HW-CC-Date=20261205T121321Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEF46E8DEE95A488CB7C6F8B227DFF84EFF137D3F543F6E1CADE69EF9C557753)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/fiZ4Hw03Ra6NXuwwd6QBzg/zh-cn_image_0000002798150704.png?HW-CC-KV=V1&HW-CC-Date=20261205T121321Z&HW-CC-Expire=31536000000&HW-CC-Sign=D98623CF01D06178A4B77E69392012B501A87102C0F0F42FF9ECC56DE7906A16)
  - 返回桌面，检查创建是否成功。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/ccljcOHbSEyfShpwZaNLyw/zh-cn_image_0000002797990772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121321Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E5AF8E3B4E082B4F803CEFDAA717D38931FCD041AC401605DD91EED59F88016)
    图中的三个应用的进程、运行、数据、通知等，都是彼此独立的。
