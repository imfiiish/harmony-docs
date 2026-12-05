---
title: "如何获取应用打印的hilog日志到本地查看"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-stability-87
fileName: faq-stability-87
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 稳定性"
updated: "2026-10-27 03:20:11"
---
# 如何获取应用打印的hilog日志到本地查看

#### 问题现象

hilog日志如何导出到本地？

#### 解决方案

hilog日志导出到本地有2种方案：

1. hdc shell hilog > 导出的文件地址。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/HRQlY1CwTB6PHN6rypwKqw/zh-cn_image_0000002628554934.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ED8AB9B6C378B37FB82165F3CE6DE34CA70AE3C18569A1B3BEF9EF78988A47B)
2. 通过hdc file recv /data/log/hilog获取。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/KRMZ3tjsSemabqJGj3X5jw/zh-cn_image_0000002628395034.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=13FBF6FE656C6CF7CE00FA401C8FB65A8BB4692732AA6FB0F8D376CC43F69CCB)
