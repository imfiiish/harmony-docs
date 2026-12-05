---
title: "如何通过hdc命令关闭整个应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-47
fileName: faqs-performance-analysis-kit-47
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-10-27 03:19:59"
---
# 如何通过hdc命令关闭整个应用

可以通过以下命令结束应用：

```
hdc shell aa force-stop <bundleName>
```

返回“force stop process successfully”，表示应用已成功结束。

示例如下：

```
hdc shell aa force-stop com.example.myapplication
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/rxjMinKiQTWMdsdUcTA7uw/zh-cn_image_0000002654835777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC7CFAD78253ECEAC803034D83B8FA977A1C726CDE7DB011A7009C0154FB0812)

**参考链接**

[aa工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/aa-tool)
