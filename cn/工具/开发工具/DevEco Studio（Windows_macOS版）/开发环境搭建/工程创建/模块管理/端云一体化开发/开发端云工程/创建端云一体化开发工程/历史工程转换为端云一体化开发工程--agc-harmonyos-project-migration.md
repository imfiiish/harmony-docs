---
title: "历史工程转换为端云一体化开发工程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-project-migration
fileName: agc-harmonyos-project-migration
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 创建端云一体化开发工程"
updated: "2026-11-28 01:34:58"
---
# 历史工程转换为端云一体化开发工程

如您此前已经创建了非端云一体化开发工程，希望直接转换为端云一体化开发工程，可执行如下操作：

1. 创建一个端云一体化开发工程，其中工程的类型（HarmonyOS应用或元服务）必须与您历史工程类型一致，同时Bundle name必须指定为您历史工程的Bundle name。在创建端云一体化开发工程过程中，该Bundle name会关联到HarmonyOS 开发者中心应用、项目等云端资源。
2. 打开创建的端云一体化开发工程，右击端开发工程“Application”，选择“Open In > Explorer”，打开工程文件所在的目录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/k94oB0heRY627At1RyQWyQ/zh-cn_image_0000002214858725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3AD3459118953187D1E4486BF255DC8EE6EF2829D3A222854479F92A0722FB3)
3. 删除端云一体化开发工程的端侧工程目录“Application”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/J8R9U4c3TMeMYqYLlV5YWg/zh-cn_image_0000002277950390.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A090D374FE5073EE5133F27854C82393FDF06D9D7268CE20A09B20C57D47AA2)
4. 将历史工程目录（如“MyApplication30”）拷贝至步骤3的端云一体化开发工程目录下，并改名为“Application”。
5. 重新打开端云一体化开发工程，可发现历史工程的端侧代码已迁移至端云一体化开发工程。
