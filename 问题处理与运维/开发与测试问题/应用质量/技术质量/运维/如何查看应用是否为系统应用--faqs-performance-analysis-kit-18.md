---
title: "如何查看应用是否为系统应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-18
fileName: faqs-performance-analysis-kit-18
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-10-27 03:19:53"
---
# 如何查看应用是否为系统应用

1. 连接设备。
2. 执行以下命令打印日志（Bundle Name获取参考：bundleManager.getBundleInfoForSelf）：
  ```
  hdc shell bm dump -n <Bundle Name>
  ```
3. 当isSystemApp字段返回值为true时，表示当前应用是系统应用。
  返回的部分结果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/A_3EzelQSHaojl7d7CWZFw/zh-cn_image_0000002624476468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FCB1CBD4BAC4B528FAB3AB6DF8E0E953644372C56E62C88096419DA7959438F)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/QQ7C_hwmR8SXyQ8T1U3iag/zh-cn_image_0000002654795827.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD1FCE5872314EE8704B3F89A3907E318D2FBB83B1B7455368A56F2180A74CD9)
