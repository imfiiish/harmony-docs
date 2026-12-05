---
title: "如何通过应用侧日志定位预加载问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-faq-5
fileName: cloudfoundation-faq-5
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > Cloud Foundation Kit常见问题 > 预加载"
updated: "2026-11-30 07:08:57"
---
# 如何通过应用侧日志定位预加载问题

预加载的日志进程为“clouddevelopproxy”，日志过滤选择“No filters”。

下文列举几种场景下的日志提示信息：

- 场景一：系统服务在应用安装期间预加载数据成功
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/zWSA820-Rl6375tcLSYVSw/zh-cn_image_0000002826632561.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=709B9B333BDB5204B017F8490153A19DEBE26A27C9B23C84FAA3F78621C7E0D1)
  预加载数据成功时日志会提示：http onSuccess code: 200，并且提示预加载的数据大小：get rsp data, len 47（单位为字节）。
- 场景二：应用调用getPrefetchResult接口获取预加载数据成功
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/1IfAZIdRReOzuTSNf22hMg/zh-cn_image_0000002826512621.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=67A3C193E7E78FF5446EA8126EF6B1947958798258049A65AB4F56645EEBC774)
  数据获取成功时，无Error级别日志，会提示OnGetPreloadCache: end status:0。
- 场景三：应用调用getPrefetchResult接口获取预加载数据失败
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/SiAesVEASZ6iPeXwEyII-A/zh-cn_image_0000002798152626.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=59AC5B8E07436B1871D77A9CA902354457407FF23F4BB94F203DEE45595C52A4)
  **问题现象**
  数据获取失败时，存在Error级别日志，会提示GetPreloadData get cache fail。
  **解决措施**
  出现此问题，可按照如下步骤排查和解决：
  1. 检查系统服务在应用安装期间预加载数据的日志。如果打印日志与上文场景一提示的日志信息不一致，则继续执行后续步骤。
  2. 确认是否存在多次调用安装预加载接口问题。安装预加载接口不支持多次调用。
  3. 排除以上原因后，检查日志中是否出现“appid **** is not in white list, to skip”或者“XXX Read timed out”。如果出现，请参考运行应用时提示“appid **** is not in white list, to skip”或者运行应用时报“XXX Read timed out”异常解决。
