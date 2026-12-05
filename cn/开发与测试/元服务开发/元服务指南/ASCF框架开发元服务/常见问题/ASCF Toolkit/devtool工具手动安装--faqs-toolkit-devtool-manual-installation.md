---
title: "devtool工具手动安装"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-toolkit-devtool-manual-installation
fileName: faqs-toolkit-devtool-manual-installation
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Toolkit"
updated: "2026-11-27 07:14:58"
---
# devtool工具手动安装

**问题现象：**

devtool工具安装失败，例如下图中的错误。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/1X72wOOVTfSnAoVACVhbbA/zh-cn_image_0000002825519563.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=71ECBBAB6815AD7C3E013A46866F081FACFF6B9AC7D5F553B4B5A109F0451569)

或者

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/6IGgsEa4TsavA0xLQTDs1A/zh-cn_image_0000002797159564.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=F71B4E51124E95A60481E61C7980CD9CB9576EB81ECB826A7C6E92164393387F)

**解决措施：**

手动安装devtool到指定缓存目录。参考ascf缓存目录：

win："C:\Users\你的用户名\AppData\Local\ascf-cache\Cache"

mac："/users/你的用户名/Library/caches/ascf-cache"

下面以Windows为例，首先随便新建一个文件夹，在当前的文件夹下安装devtool工具，安装命令如下：

```
npm install chrome-devtools-built@1.20253003.0
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/Ikr9byEBTKamto22MwRv-w/zh-cn_image_0000002796999624.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C405853BDF48321BEB688B34D80538DDDEFC6E8B3D9DD87EAF6351222CC4B1DC)

进入到"node_modules"目录中，将"chrome-devtools-built"文件夹重命名为"chrome-devtools"并复制到缓存目录下即可。
