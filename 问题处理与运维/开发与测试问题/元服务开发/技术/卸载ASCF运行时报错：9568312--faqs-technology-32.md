---
title: "卸载ASCF运行时报错：9568312"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-32
fileName: faqs-technology-32
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:26"
---
# 卸载ASCF运行时报错：9568312

#### 问题现象

在通过命令行工具卸载设备上的ASCF运行时，系统提示卸载失败。

执行的卸载命令如下：

```
hdc shell bm uninstall -s -n com.huawei.hms.ascfruntime
```

控制台返回的错误信息如下：

```
error: failed to uninstall bundle.
code:9568312
error: The version of the shared bundle is dependent on other applications.
```

报错截图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/Up_B6o72TKC9ZAZqidI4MQ/zh-cn_image_0000002628398452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=85973E77B9F23548886852C62D0A310FFF1C5B84BC9B1B64C885D25F8660A871)

#### 背景知识

ASCF运行时为设备上的各类元服务提供底层的运行环境与公共依赖。根据系统的包管理机制，为了保证系统中已安装应用/元服务的正常运行，当一个共享包被其他应用程序依赖时，系统会拦截对该共享包的卸载操作，并抛出依赖冲突的错误。

#### 问题定位

查看控制台输出的错误信息：“**The version of the shared bundle is dependent on other applications**”。这明确指出当前尝试卸载的包是一个共享包，且设备内存在依赖该包的应用程序。

#### 分析结论

导致问题现象出现的原因是：存在未卸载的元服务应用依赖了当前的ASCF运行时。包管理器的安全机制阻止了强制卸载被依赖的共享包。必须先清理掉所有依赖该运行时的上层应用程序/元服务，切断依赖链后，才能成功卸载底层的ASCF运行时本身。

#### 修改建议

需要先卸载依赖当前设备上ASCF运行时的所有元服务应用，再卸载ASCF运行时本体。具体步骤如下：

1. 批量卸载依赖应用：在终端中执行以下命令，该命令会遍历设备中的元服务包，检查其是否依赖ASCF运行时，并在确认依赖后自动执行卸载：hdc shell bm dump -a | grep com.atomicservice | while IFS= read -r line; do grep_result=$(bm dump -n $line | grep com.huawei.hms.ascfruntime); if [ ! -z "$grep_result" ]; then bm uninstall -n $line; fi; done所有依赖ASCF运行时的包卸载成功：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/CPQeK2kxTR6BxqR4LHQYew/zh-cn_image_0000002658917675.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEE69F105A1A8C265EBADE5331FACF086178FE4123179DD2468230D96A4B01A1)
2. 卸载ASCF运行时：依赖项清理完毕后，再次执行针对ASCF运行时的卸载命令：bm uninstall -s -n com.huawei.hms.ascfruntime提示“uninstall bundle successfully.”，表示ASCF运行时卸载成功：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/uN1c-_L-S6SU3YtL-ppuiw/zh-cn_image_0000002658797735.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=657E81AF0A61762E9E8184DB8042DE6B75545DF6DCA0F4EF918D7C295173AB30)
