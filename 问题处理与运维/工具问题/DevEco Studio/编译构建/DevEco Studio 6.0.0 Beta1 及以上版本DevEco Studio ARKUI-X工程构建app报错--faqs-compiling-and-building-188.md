---
title: "DevEco Studio 6.0.0 Beta1 及以上版本DevEco Studio ARKUI-X工程构建app报错"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-188
fileName: faqs-compiling-and-building-188
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:14"
---
# DevEco Studio 6.0.0 Beta1 及以上版本DevEco Studio ARKUI-X工程构建app报错

**问题现象**

构建app报错：“Could not open settings generic class cache for settings file”

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/Yl4mCngTRdWWpFLAgzqQdA/zh-cn_image_0000002654798059.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CAC2F43D96FB91D74067B88AB76847F41F89CB06837CE1A475E9AF3B8B22DD3)

**常见错误场景**

当前工程使用的是低于DevEco Studio 6.0.0 Beta1 版本的DevEco Studio创建的。

**问题原因**

DevEco Studio 6.0.0 Beta1版本DevEco Studio内置的Java版本为21，当前Gradle的版本低于Java21配套的版本。

**解决措施**：

- 方式一：升级gradle版本
  修改Gradle-wrapper.properties中的distributionUrl，升级为8.4版本。
  ```
  distributionUrl=https\://repo.huaweicloud.com/gradle/gradle-8.4-bin.zip
  ```

- 方式二：指定使用Java17
  如果本地有JDK17，可以在Gradle.properties中通过org.gradle.java.home变量指定使用Java17。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/TsLvxnY-SEm6dOeUb-pWnQ/zh-cn_image_0000002624638612.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C12CF1E0B838ACEBF9AF5D7AE3D86035CDD4E9D956236221506FBFC86D302B6)
