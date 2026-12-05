---
title: "调用云存储业务接口失败，app日志提示“'state':65”，upload进程日志提示“404 Not Found”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-faq-6
fileName: cloudfoundation-faq-6
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > Cloud Foundation Kit常见问题 > 云存储"
updated: "2026-11-30 07:09:17"
---
# 调用云存储业务接口失败，app日志提示“"state":65”，upload进程日志提示“404 Not Found”

**问题现象**

通过“使用指定的实例”方式初始化云存储实例时，调用业务接口（如调用uploadFile接口上传文件）失败，出现如下错误提示：

- app日志提示“"state":65”
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/PSIslEHRR9Ol0VqsHdsHUQ/zh-cn_image_0000002826512619.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=23FD578C3CDC3ACE2BBCD6088AB74AB63FBBEB8B7F5D8D07632FBB9E7A6C50F4)
- upload进程的日志提示“404 Not Found”（通过设置“No filters”模式、过滤“C01C50”关键字查找）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/OrLO8wkCTGqb_Q6-zw3o_w/zh-cn_image_0000002797992696.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A903E77C07A6C7195676C78F6D94F6D05419E39ABCC592B41F09686C8625FA9)

**解决措施**

出现此问题，原因是当前云侧不存在该存储实例，或传入的存储实例名称错误。

请检查您传入的存储实例名称，确保云侧存在该存储实例，且传入的存储实例名称与云侧存储实例名称完全一致。
