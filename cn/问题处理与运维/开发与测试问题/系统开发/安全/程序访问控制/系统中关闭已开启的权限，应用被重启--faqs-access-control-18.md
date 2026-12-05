---
title: "系统中关闭已开启的权限，应用被重启"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-access-control-18
fileName: faqs-access-control-18
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 程序访问控制"
updated: "2026-10-27 03:22:22"
---
# 系统中关闭已开启的权限，应用被重启

#### 问题现象

在应用中请求相机、位置等系统相关权限，然后跳转到应用的权限设置页面，先打开权限，然后再关闭权限，应用会重启。

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/SJzgspx8TZS_jRxjCujH8A/zh-cn_image_0000002658967681.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121437Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEC3D5C381611A5166EDC8833DDEEF8646B6472CC58578F0C69B9E647AA515ED)

#### 背景知识

- 当前系统规格是权限移除（也就是权限从允许到拒绝），会重启进程。
- 如果在进行此操作的同时，于module.json5配置文件中配置removeMissionAfterTerminate参数的值为true，会从任务列表中移除任务，详情可参考abilities标签。
- 关闭权限应用退出时，不会触发onWindowStageDestroy和onDestroy回调。

#### 解决方案

权限移除（即权限从允许到拒绝）后，应用会按照当前系统规格重启，无法避免。如果希望在执行此操作后，在最近任务列表中保存应用快照（即仅重启），则无需配置removeMissionAfterTerminate字段，或者将其设置为false。
