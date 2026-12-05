---
title: "DevEco Studio安装HAP报错unlock screen failed问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-debugging-faq-0010
fileName: app-debugging-faq-0010
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试 > 常见问题"
updated: "2026-10-27 03:15:23"
---
# DevEco Studio安装HAP报错unlock screen failed问题排查

**Q：在启动调试或运行应用/服务时，如果安装HAP失败并显示“error: failed to start ability. error: unlock screen failed in developer mode”错误信息，表示在开发者模式下未能成功解锁屏幕，该如何解决？**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/7_wkGEnZR7amh1v7RcPsDg/zh-cn_image_0000002773062660.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9E1E16BE824D24F197839485DDAC98830CA46922A3D7F291D008B9D43F5A8CA)

**A**：该问题的原因是在锁屏状态下，设备设置了锁屏密码，导致应用无法正常启动。

- 方法一：通过设置显示和亮度中的屏幕休眠选项，延长自动休眠时间。
- 方法二：应用开发时，可不设置锁屏密码。应用启动时，设备将自动亮屏并启动应用。
