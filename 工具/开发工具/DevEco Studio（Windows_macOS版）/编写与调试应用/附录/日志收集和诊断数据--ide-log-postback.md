---
title: "日志收集和诊断数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-log-postback
fileName: ide-log-postback
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 附录"
updated: "2026-11-28 01:33:24"
---
# 日志收集和诊断数据

若开发过程中遇到DevEco Studio卡顿、卡死或其他故障时，可通过如下两种方式回传日志信息，帮助DevEco Studio提升稳定性体验。

该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。

**方式一**

可点击**DevEco Studio****Error**问题弹窗中的**Send Report**，点击**OK**后向DevEco Studio回传日志信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/yIdfgyRJTFygmyWDHwHXGw/zh-cn_image_0000002793023576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A8A842EC3BE8F85A76318F4B7BE6F400B5493F08B0152B0AEEACF00CF0FFEA5)

**方式二**

1. 开发者需要开启数据采集功能，请在File > Settings（macOS为DevEco Studio > Preferences/Settings）> Appearance & Behavior > System Settings > Data Sharing设置界面，勾选Send usage statistics。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/NTxNWTqyTaq05WBfcg4jaA/zh-cn_image_0000002821823521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=7047751DB9C6747F614E90363617EB68E7BB1EF2F68F276675764DA2842C8E5F)
2. 回传DevEco Studio日志信息。
  - 26.0.0及以上版本
    1. 点击菜单栏Help > Collect Logs and Diagnostic Data或点击工具窗口右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/mT33ZVD2RQihZirkYas7IQ/zh-cn_image_0000002792863598.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6AF294958549F80F0BC1C44317DA06E20E750F8AABAF455786A410271C0514C)Feedback按钮。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/fYADqcgZSnyNehcJZXxaIw/zh-cn_image_0000002793023568.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=A576A7352FF475AFC9F67BE91C591277DAAD7EAA72A02D2241CC8EBE245351D0)
    2. 在Problem Description中填写问题描述，点击Add可上传图片或视频文件，点击View Details查看和选择要上传的.log文件。若需上传日志文件，请勾选Upload DevEco Studio Logs。点击Submit，向DevEco Studio回传日志信息。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/lDXi0v7cRG-HTYK65Ue95g/zh-cn_image_0000002792863612.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=B272FEF5BBF40670EB09B2E3758F80AE8566C5C16401780B1E5E9E765C49C16F)
      附件和日志文件最大支持上传500MB的文件，且附件仅支持上传图片或视频文件。
  - 26.0.0以下版本
    1. 点击菜单栏Help > Collect Logs and Diagnostic Data。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/TenaNzm9Sh6D53_YybmIOg/zh-cn_image_0000002793023572.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D64343138DA4BBFA8DDD1DFC51A913F516B9F89865C2A7BCF72BD4043E48AE2)
    2. 选择.log文件后，点击OK向DevEco Studio回传日志信息。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/tfvEn7gQQL63DiGxYPs4OQ/zh-cn_image_0000002792863602.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=5156BDA8B8F06A262E53537872216648A3F1EAA834122C0332EA9570D13ED814)
