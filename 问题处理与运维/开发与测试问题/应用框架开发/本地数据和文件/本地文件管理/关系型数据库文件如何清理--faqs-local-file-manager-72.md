---
title: "关系型数据库文件如何清理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-72
fileName: faqs-local-file-manager-72
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:29"
---
# 关系型数据库文件如何清理

#### 问题现象

使用关系型数据库提供的API删除数据库，并没有完全删除建库时生成的文件夹和文件，如何彻底删除？

调用deleteRdbStore删除后的文件夹结构如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/a08L3JtgRgamyKxwOJg03A/zh-cn_image_0000002628899110.png?HW-CC-KV=V1&HW-CC-Date=20261205T121434Z&HW-CC-Expire=31536000000&HW-CC-Sign=11D913755FF17FD80466F3127213AE98CADED15CC16E189C2FB4B29480864735)

#### 背景知识

- relationalStore.getRdbStore：创建或打开已有的关系型数据库，开发者可以根据自己的需求配置config参数，然后通过RdbStore调用相关接口执行数据操作。使用Promise异步回调。系统会根据配置创建关系型数据库文件目录，如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/QKybuvYDS1ilh2MdUiNkcg/zh-cn_image_0000002659138379.png?HW-CC-KV=V1&HW-CC-Date=20261205T121434Z&HW-CC-Expire=31536000000&HW-CC-Sign=15F43F5A6E9EFA711A573886D8190B82476A66FB923FB58DD1F6591AF673726F)
- relationalStore.deleteRdbStore：使用指定的数据库文件配置删除数据库，使用Promise异步回调。
- 关系型数据库目录："/data/app/el2/100/database/(bundleName)/entry/rdb/"，参考：获取应用文件路径。

#### 解决方案

使用[@ohos.file.fs (文件管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs)的功能进行文件夹/文件删除。步骤如下：

1. 使用fs.listFileSync获取关系型数据库文件目录(context.databaseDir)下的文件夹/文件。
2. 使用isDirectory判断获取到的是目录还是文件，使用fs.rmdirSync删除目录、使用fs.unlinkSync删除文件。
