---
title: "设备CPU信息获取方法常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-analysis-kit-faq-0005
fileName: performance-analysis-kit-faq-0005
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维 > 常见问题"
updated: "2026-10-27 03:20:12"
---
# 设备CPU信息获取方法常见问题

**Q：如何获取设备的CPU信息？**

**A**：可以通过以下命令来查看CPU信息：

```
// 查看CPU信息  
hdc shell param get const.product.cpu.abilist
```

返回结果如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/7ykAdVpnQ9GCH_jRJF7hfg/zh-cn_image_0000002795027009.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5DD02A5B33FBE8CE69E142C7A6BC10B095616772C5A1EB019D9CE9EF9DC7077)
