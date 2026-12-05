---
title: "Target AOT编译AP文件生成失败问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0021
fileName: compiling-and-building-faq-0021
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:25"
---
# Target AOT编译AP文件生成失败问题排查

**Q：Target AOT编译，AP文件生成失败，并报错提示“errno: 13”表示权限不足，如下图所示。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/8hd-8NGhSTWud1nA_YpuFA/zh-cn_image_0000002772702484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=30C605AE1B4735D3B453CBAF960605E3DDC48C815B3B24C92C82CAD8C30047EB)

**A**：errno: 13表示权限不足，请通过下述措施解决：

打开命令行工具，输入以下命令，关闭selinux权限管控。

```
hdc shell
setenforce 0
```

以上设置重启将会失效，若设备重启请重新进行以上设置。
