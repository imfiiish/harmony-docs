---
title: "Skill检索"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/skill-skill-search-0000002623211169
fileName: skill-skill-search-0000002623211169
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > Skill > 开发Skill > 能力拓展"
updated: "2026-11-02 09:09:45"
---
# Skill检索

本文档旨在指导开发者如何在小艺开放平台创建Skill时，使用Skill检索功能，通过智能检索已有Skill作为模板参考，提升Skill开发效率和质量。

Skill检索是小艺开放平台为Skill开发者提供的智能模板推荐功能，开发者在生成Skill时可以打开**Skill检索**选项。Skill检索是在小艺Claw内置的Skill中进行检索，寻找当前生成Skill能力与网络已发布Skill相似性高的进行模板参考。

#### Skill图谱

Skill图谱是以可视化方式展示检索结果的界面组件，开发者可以直观地看到检索到的Skill检索总量、相似度排序以及Skill详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/qKjTFrSNSRyxbDYZGCEvJg/zh-cn_image_0000002733262404.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F92A81BA5F056001A12C895C590B4C363E4DB3FD79FBFDF94A00B4C50AECB67)

#### 常见问题

**Q1：检索不到任何Skill怎么办？**

A：可能原因及解决方案：

- Skill描述不够详细 → 补充详细描述后重新检索。
- 领域过于新颖 → 可以跳过检索，手动开发。

**Q2：选择范本后，我的修改会丢失吗？**

A：不会。选择范本后，之前的修改会被合并。切换范本时系统会提示保存当前工作。

**Q3：可以同时参考多个Skill吗？**

A：目前一次只能选择一个Skill作为主要范本。但可以在查看详情时参考多个Skill的设计思路。
