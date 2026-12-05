---
title: "开发流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-dbprocess
fileName: agc-harmonyos-clouddev-dbprocess
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 开发云侧工程 > 开发云数据库"
updated: "2026-11-28 01:35:00"
---
# 开发流程

|  |  |
| --- | --- |
| 云数据库是一款端云协同的数据库产品，提供端云数据的协同管理、统一的数据模型和丰富的数据管理API接口等能力。云数据库采用基于对象模型的数据存储结构。 数据以对象（Object）的形式存储在不同的存储区中，每一个对象，都是一条完整的数据记录。对象类型（ObjectType）用于定义存储对象的集合，不同的对象类型对应的不同数据结构。存储区（Zone）是一个独立的数据存储区域，每个存储区拥有完全相同的对象类型定义。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/dxWpqQg8SJCd2A9c-3yVRA/zh-cn_image_0000002314532349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C5D7816BE3CB8CE2D754AA36FEF7DDACAB59C01E31A4FD1B96F882C11CEC1F5) |

您可以使用DevEco Studio在端云一体化云侧工程下开发云数据库，总体流程如下。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/hLNPWTHqTJ2UUfwR46Cd1A/zh-cn_image_0000002314347097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B92A3381CCF9F9F69423B9A8A25B392ECC48C46A64C98B67E633B9B91747D5A)

1. 创建对象类型：创建一个用于存储数据条目的对象类型。
2. 添加数据条目：在刚刚创建的对象类型内添加一条条数据，并配置数据所在的存储区。
3. 部署云数据库：数据成功添加后，您可以直接将该数据部署至HarmonyOS 开发者中心。您也可以等所有对象类型和数据条目开发完成后，再统一批量部署到HarmonyOS 开发者中心。
