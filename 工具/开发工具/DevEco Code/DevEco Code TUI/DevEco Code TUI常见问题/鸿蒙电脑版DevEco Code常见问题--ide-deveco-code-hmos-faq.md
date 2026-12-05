---
title: "鸿蒙电脑版DevEco Code常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-hmos-faq
fileName: ide-deveco-code-hmos-faq
lang: cn
section: "工具 > 开发工具 > DevEco Code > DevEco Code TUI > DevEco Code TUI常见问题"
updated: "2026-11-28 01:36:23"
---
# 鸿蒙电脑版DevEco Code常见问题

#### 在鸿蒙电脑版DevEco Code执行命令时，提示“Permission denied：node”

**问题现象**

执行安装命令或检验环境搭建等命令时，提示没有node权限。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/MXkcYd4jSuCH2zLy0IQCgQ/zh-cn_image_0000002821822629.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE7FDF58C05BB2F32B2B667D1CAB228C3F9D48FED13E2F94FB0964C2E5AC837A)

**可能原因**

配置环境变量时，未使用命令行解压命令行工具commandline-tools-harmonyos-xxx.tar.gz，而是直接鼠标右键解压，导致压缩包中的文件执行权限和软链接丢失，Node.js环境变量添加失败。

**解决措施**

在终端中执行以下命令，对命令行工具解压。更多请参考[搭建环境（鸿蒙电脑）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-install#section193914295163)。

```
tar -zxvf commandline-tools-harmonyos-xxx.tar.gz
```

#### 启动鸿蒙电脑版DevEco Code时，提示"Local credentials are corrupted"

**问题现象**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/DRIwBz6ISNSRMgM2klrzsQ/zh-cn_image_0000002821822625.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=C38376CFC30FB00F558DF3E9A2E5C727D3FB159D65EC5EDECD5E909B9F6E3C80)

**可能原因**

在鸿蒙电脑终端Shell和DevEco Studio中使用DevEco Code时，登录信息独立存放。

当终端Shell和DevEco Studio交叉使用DevEco Code时，在一个平台登录，需先清除另一个平台的登录信息。

**解决措施**

1. 在终端中执行以下命令清除登录信息。
  ```
  deveco auth reset
  ```
2. 打开环境变量配置文件。
  ```
  vim ~/.zshrc
  ```
3. 添加XDG_CONFIG_HOME环境变量，使鸿蒙电脑终端Shell和DevEco Studio中的DevEco Code的登录信息存放到同一个位置。
  ```
  export XDG_CONFIG_HOME=~/.config    # ~/.config用户可自定义为其它路径
  ```

#### 在鸿蒙电脑执行npm install -g @deveco/deveco-code@stable命令报错

**问题现象**

在鸿蒙电脑上执行npm install -g @deveco/deveco-code@stable命令安装DevEco Code时，有报错提示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/GhVQFdtCTYi6HASbV64K3w/zh-cn_image_0000002821742627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=B24F3C0026C3B7049887F667293B9E364AB5A00053EFFBCEF69C2FECBFF8DF9D)

**可能原因**

鸿蒙电脑版DevEco Code只发布了尝鲜版，未发布稳定版。

**解决措施**

通过npm install -g @deveco/deveco-code命令安装尝鲜版。

#### 在鸿蒙电脑DevEco Studio中安装DevEco Code时，提示“无法运行来自非应用市场的扩展程序”

**问题现象**

在鸿蒙电脑DevEco Studio中安装DevEco Code时，弹窗提示“无法运行来自非应用市场的扩展程序”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/3LQnQz4rQ2S-RYLgkyhLPA/zh-cn_image_0000002793022688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AEE2167642C962FEDCEF4BBAB220870B7A57C43806F3CCA294FBA0D09BFCF80)

**可能原因**

鸿蒙电脑的安全策略与防护机制，导致无法直接运行非应用市场的扩展程序。

**解决措施**

点击弹窗中的**去设置 >****隐私和安全**，开启**运行来自非应用市场的扩展程序**后，重新安装DevEco Code。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/Ud76Lny7S0axii2k75oaNQ/zh-cn_image_0000002821742631.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9837DEA25B9D206C9DFB32FD93490A22B62D48CBABB67D3DAD068D0CBCAF461)

#### 在鸿蒙电脑DevEco Studio中安装DevEco Code时，提示“由于网络问题，DevEco Code安装失败，请调整网络后再次尝试”

**问题现象**

在鸿蒙电脑DevEco Studio中安装DevEco Code时，报安装失败。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/HEf0XAU4SyC4h3v9rHkj_A/zh-cn_image_0000002792862714.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8CDF14C301A02592D7D29133852C198A3740C5F5DB10805B2E9BC48D9F2B07E)

**可能原因**

原因一：安装时，使用npm官方源或淘宝镜像源外的其他镜像源，导致安装失败。

原因二：安装时使用npm官方源，由于国内网络访问npm官方仓库速度较慢，导致安装失败。

**解决措施**

方式一：安装时使用淘宝镜像源，提升访问npm仓库速度。

```
npm install -g @deveco/deveco-code --registry=https://registry.npmmirror.com
```

方式二：将全局替换为淘宝镜像后，再执行安装命令，提升访问npm仓库速度。

```
npm config set registry https://registry.npmmirror.com
npm install -g @deveco/deveco-code
```

#### 在鸿蒙电脑DevEco Studio中升级或卸载DevEco Code失败

**问题现象**

在鸿蒙电脑DevEco Studio中升级或卸载DevEco Code失败，显示method为unknown。

- 升级：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/_IN0Tq6UQLmKaEftOqxivw/zh-cn_image_0000002793022684.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBB855D951114E54BA7BF7EEBC497239BCF08E937A7E6D1A1AAF2F03FAD79BDA)
- 卸载：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/O3EN1BWjTCSx_LxkZc_Cqw/zh-cn_image_0000002792862718.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=A25B38324FCCD30610F8E48CC62ACB90717E2E65E281737BDB34F4BD4937E29F)

**可能原因**

使用其他来源（如DevNode-OH）的node，未使用DevEco Studio或Command Line Tools中自带的node。

**解决措施**

重新配置环境变量，具体请参考[搭建环境（鸿蒙电脑）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-install#section193914295163)。

#### 在鸿蒙电脑DevEco Code中，实名后依然无法通过实名制验证

**问题现象**

在鸿蒙电脑DevEco Code中，实名后依然无法通过实名制验证, 登录已经实名的账号后，界面依然进入到实名制界面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/2dKrpWuUR7WdtZDuyyWe1A/zh-cn_image_0000002792862720.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7B5CF100B7575FB207568E4CCD7BC1C9067C36C6AE4E7C1DC5F7B08FE3F5C7B)

**可能原因**

本地缓存的认证信息已经过期，需要重置刷新。

**解决措施**

在终端中输入deveco auth reset重置认证信息后，重新登录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/1XbdHD7zRfy38Bp_o59eww/zh-cn_image_0000002793022690.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CE87F84019B623BCBC40D5B30A7483846FFC5D5214804DFE1F57907825EC120)
