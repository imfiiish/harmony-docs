---
title: "截屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-screenshot
fileName: ide-screenshot
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:33:31"
---
# 截屏

在调试过程中，可以通过多种方式截取屏幕截图。

#### 通过DevEco Studio截屏

1. 连接真机设备或模拟器。
2. 在DevEco Studio底部切换到**Log**页签。
3. 点击左侧工具栏中![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/9w__z8wjQd-OEVpgKBaLNA/zh-cn_image_0000002793023534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=85A975D1D69C0CD37BEA36F5541630E87D0E5B2AD3083B778A41451B91A7345D)，即可截取屏幕截图。
  截图的图片将直接显示在DevEco Studio中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/hXNApRnHTeWPEiY1lqlCCQ/zh-cn_image_0000002821823475.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC0539A5DCA10B9A7995F509C453BD596E210733F7AF636DF94BA7E9337FD186)
4. （可选）在图片显示区域右击，选择**Copy Path/Reference...**可以查看截屏的本地存储路径或者在菜单栏下方查看本地存储路径。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/BG-RBh5rT9uoDV2ubuWdbw/zh-cn_image_0000002792863566.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F901EBA769273A67943E55D21320DC7AA1B16AEA67EA4F73BFAA780F42F1FF1B)

#### 通过命令行方式截屏

hdc是可以用于调试的命令行工具，通过该工具可以实现截屏功能。更多关于命令行工具hdc的说明请参见[hdc工具使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc)。

```
hdc shell snapshot_display -f /data/local/tmp/0.jpeg  // -f参数指定图片在设备上的存储路径，如不指定，会在命令执行完成后显示图片默认存储路径。
hdc file recv /data/local/tmp/0.jpeg  // 将图片从设备发送到本地目录，本示例将图片发送到当前执行hdc命令的目录。
```
