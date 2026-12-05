---
title: "HarmonyOS 开发者中心的控制台无法选择要提交的新版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-appgallery-63
fileName: faqs-appgallery-63
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit）"
updated: "2026-10-27 03:02:35"
---
# HarmonyOS 开发者中心的控制台无法选择要提交的新版本

#### 问题现象

HarmonyOS 开发者中心的控制台进行新版本提交，无法选择需要提交的新版本。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/I-SoDFj8SlKLFDHYu7D92w/zh-cn_image_0000002628554516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121449Z&HW-CC-Expire=31536000000&HW-CC-Sign=7747B8E3872CFB6309096098838A5567F2D24BFA41880FD3755D86DC953ABD9A)

#### 解决方案

1. 在“上传包”窗口，先选择“使用场景”，然后点击“+”上传软件包。若软件包需要在全网正式发布，请选择“测试和正式上架”，根据需求选择是否在中国大陆发布。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/Od8Lcuo2RBKViwniiXTM_Q/zh-cn_image_0000002658913839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121449Z&HW-CC-Expire=31536000000&HW-CC-Sign=0682F77D2D34BA54DC9736CFA0B4697B120EB8399C88C77954F3F70F5B7A96B7)
2. 配置发布国家或地区，选择“特定国家或地区”：应用仅在所选国家或地区发布。其中，发布国家的中国大陆选项选择需与“上传包”窗口中的选择保持一致。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/AyBsThqaRZm93hhtK8uV-Q/zh-cn_image_0000002658793897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121449Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D1C171F3003E3D224E94D847D7DB99258EFD7019EA8C6D5E3D37BFBCDA6AD99)

#### 总结

如果上传包时选择中国大陆，则发布国家必须包含中国大陆；如果上传包时没有选择中国大陆，则发布国家必须不包含中国大陆；如果不一致，则重新上传即可。
