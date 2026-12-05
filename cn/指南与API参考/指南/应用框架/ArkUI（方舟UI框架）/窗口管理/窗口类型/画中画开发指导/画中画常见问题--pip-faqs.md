---
title: "画中画常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pip-faqs
fileName: pip-faqs
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > 窗口管理 > 窗口类型 > 画中画开发指导"
updated: "2026-11-30 07:12:49"
---
# 画中画常见问题

#### 画中画如何实现多个视频流播放

开发者需要实现多个视频流播放，可以通过自定义节点将视频流封装为NodeController，创建画中画时配置为自定义节点[customUIController](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-pipwindow#pipconfiguration)，实现多个视频流播放 。

#### 画中画如何实现节点切换

开发者可以使用画中画typeNode方案，typeNode方案支持通过[updateContentNode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-pipwindow#updatecontentnode18)方法更新画中画节点。

#### 画中画如何解决拖动删除或点击关闭按钮关闭后，后台声音仍然存在的问题

对于申请了长时任务的应用，画中画拖动删除或点击关闭后仅删除画中画窗口，并不会结束应用进程。开发者需要开启画中画生命周期监听，在STOPPED生命周期中主动关闭任务或进程。
