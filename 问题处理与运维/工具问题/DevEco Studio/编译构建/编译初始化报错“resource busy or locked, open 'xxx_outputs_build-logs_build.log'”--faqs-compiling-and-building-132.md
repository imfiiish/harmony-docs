---
title: "编译初始化报错“resource busy or locked, open 'xxx\outputs\build-logs\build.log'”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-132
fileName: faqs-compiling-and-building-132
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:11"
---
# 编译初始化报错“resource busy or locked, open 'xxx\outputs\build-logs\build.log'”

**问题现象**

在升级DevEco Studio至5.0.3.403版本后，打开旧工程时，可能会遇到以下错误：resource busy or locked, open 'xxx\outputs\build-logs\build.log'。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/7LwtDM5XQ6Sb1iMFw1cOfA/zh-cn_image_0000002654837925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=61C4E09A6991A1E7F25007106410C5DD543AF577C4DD1280F7EC5D4C0F0828A9)

**问题原因**

初始化时，日志写入存在冲突，.hvigor目录中的build-log文件被占用，导致报错。

**解决方案**

- 方法一：点击编辑器窗口上方的Sync Now。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/kZusECeFQQqIuYGEO7PoRw/zh-cn_image_0000002624478616.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=74BE51F021ED8EF80B794AE52D06F9305BFD222D0080B137E3BE0B0CFB83D669)
- 方法二：点击工具栏File > Sync and Refresh Project。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/HiXUemH7T3OCxOz1v_usuQ/zh-cn_image_0000002654797973.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=6277E3FA58ECABDCA0A91C8D736D9233EC1AF03DFF7C21197CE33BDB4557F536)
- 方法三：如果方法一和方法二无法解决问题，可以手动删除工程目录下的 .hvigor目录，然后重启并执行 Sync。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/N2OubVfnQC20wvEwLGxRMg/zh-cn_image_0000002624638522.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=6815168AF81FB8B14F7C6731D3563D9F8D47D840D4115B1D815AB6FC92C3A656)
