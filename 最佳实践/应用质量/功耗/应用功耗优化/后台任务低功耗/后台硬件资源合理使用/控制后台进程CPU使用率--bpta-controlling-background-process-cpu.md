---
title: "控制后台进程CPU使用率"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-controlling-background-process-cpu
fileName: bpta-controlling-background-process-cpu
lang: cn
section: "最佳实践 > 应用质量 > 功耗 > 应用功耗优化 > 后台任务低功耗 > 后台硬件资源合理使用"
updated: "2026-11-30 08:03:23"
---
# 控制后台进程CPU使用率

CPU使用率表示进程在CPU上的运行时间占总时间的百分比，计算公式为：CPU使用率 = 运行时间 / 总时间。单核CPU使用率的最大值为100%，多核CPU使用率的最大值为核数乘以100%。例如，8核CPU使用率的最大值为800%。

系统将进程的任务调度到多个CPU核上，进程在所有核上运行的时间总和与总时间的比值即为该进程的CPU使用率。例如，1秒内进程在所有核上运行的总时间为1.1秒，则该进程的CPU使用率为110%。

#### 约束

后台进程在10分钟内的单核CPU使用率不得超过80%。

短时任务后台进程CPU使用率约束：后台进程任务期间单核CPU使用率不得高于80%。

#### 调测验证

1. 连接设备，打开命令行窗口，输入hdc shell进入设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/dFqcz4k7Qwu8LdD7QRIa6Q/zh-cn_image_0000002229450601.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E75930D6B4ED6F3C3C17FB88B5CE296F9F8B620A0CC1EEF6EE67D56C8D611D9)
2. 输入ps -ef | grep bundleName，查询应用使用率的进程号。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/3q18j1a9T6aQ54oTEi_22Q/zh-cn_image_0000002229336117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=222E31360BF2BB27F7210279634381B5684783AA9091C9583EB50ADFC7DD8ACE)
3. 输入：top -p xxx，查看对应进程的使用率。查询结果中，CPU列显示进程的实时使用率。其中，xxx是进程ID(PID)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/QGSBs2brReuC3dCbk64FuQ/zh-cn_image_0000002194010320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F571E2DABB3700C527B4DF720F8374EFE99FDA1A8ABE94217D4735450FD16DB)
