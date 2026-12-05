---
title: "离线环境配置指导"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-no-network
fileName: ide-no-network
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建"
updated: "2026-11-28 01:32:30"
---
# 离线环境配置指导

如果开发者所使用的电脑处于完全无网络的离线环境中，需要先在一台可访问网络的电脑上准备好以下文件，将这些文件拷贝到无网络电脑中。

#### 安装hypium

工程模板的工程级oh-package.json5文件中默认配置了hypium依赖，因此需要安装hypium，如果配置了其他依赖，也可参考以下步骤安装。

在可访问网络的电脑上创建一个空文件夹（如命名为third_library），在文件夹中创建一个oh-package.json5文件，配置hypium依赖，配置如下：

```
{
  "dependencies": {
    "@ohos/hypium": "1.0.18"
  }
}
```

[配置环境变量并打开命令行工具](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-commandline-get#section17776863449)，执行ohpm install命令，会生成oh_modules文件夹和oh-package-lock.json5文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/BSGzHCj5TNuESCSeme6UNQ/zh-cn_image_0000002821743869.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=09C56E4733789616410E61BC310F95520681F852A114F5E951B413B8BFBC489C)

将oh_modules文件夹和oh-package-lock.json5文件拷贝到无网络电脑的工程根目录下。

有网环境和无网环境下使用的ohpm版本需保持一致，否则可能导致oh-package-lock.json5文件不生效。

#### 安装三方库

通过如下两种方式使用三方库：

- 方式一：使用ohpm-repo搭建私仓，将需要依赖的三方包发布至私仓中，并将.ohpmrc文件中的registry配置项的值替换为该私仓地址，以此从私仓中获取依赖。
- 方式二：在可访问网络的电脑上创建一个空文件夹（如命名为third_library），在文件夹中创建一个oh-package.json5文件，设置三方包依赖，配置示例如下：
  ```
  {
    "dependencies": {
      "@ohos/hypium": "1.0.17",
      "@ohos/lottie": "^2.0.0" 
    }
  }
  ```
  打开命令行工具，执行ohpm install命令，会生成oh_modules文件夹和oh-package-lock.json5文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/36AmTeNBSuieXIN5v8upsg/zh-cn_image_0000002821823875.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAE0BE4D84A97FAC962D96F59679803DA3C4B64D499884F03B2D65F9A1A18EE9)
  将oh_modules文件夹和oh-package-lock.json5文件拷贝到无网络电脑的工程根目录下。
  使用方法二时，需要确保可访问网络的电脑与无网络电脑中ohpm版本是一致的，以避免因oh-package-lock.json5文件版本不匹配而导致oh-package-lock.json5文件失效的问题。

#### 部署模拟器

请参考[离线部署模拟器](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-no-network)。
