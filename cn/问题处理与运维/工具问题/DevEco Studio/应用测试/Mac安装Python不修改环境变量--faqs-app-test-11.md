---
title: "Mac安装Python不修改环境变量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-11
fileName: faqs-app-test-11
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:43"
---
# Mac安装Python不修改环境变量

1. 下载官方Python Mac系统安装包，推荐使用 [3.11.7](https://mirrors.huaweicloud.com/python/3.11.7/python-3.11.7-macos11.pkg)。

2. Mac版本自定义安装可以不修改环境变量，请查看文档：[在 macOS 上使用 Python](https://docs.python.org/zh-cn/3/using/mac.html)不勾选UNIX command-line tools和shell profile updater。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/RAarpQZ8SNqtN3fd0rRYMg/zh-cn_image_0000002654838147.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C591AB47B068285CAB3E615DDDC74C697C62F7C533EEFE9BEE3980F5D01B0C5)

3. 关闭DevEco Studio修改other.xml配置 。

```
cd ~/Library/Application\ Support/Huawei/DevEcoStudio6.0/options
```

```
vi other.xml
```

输入： /python，定位到location.python.path这一行, 修改后面的python路径为/Library/Frameworks/Python.framework/Versions/3.11/bin

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/Xoi6ZgIUR32hyoMqypPS7g/zh-cn_image_0000002624478828.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E79425FEC7C82F092224385D0A268C2A71AE0EF0E8EC2F9E77B1686965BBFF81)
