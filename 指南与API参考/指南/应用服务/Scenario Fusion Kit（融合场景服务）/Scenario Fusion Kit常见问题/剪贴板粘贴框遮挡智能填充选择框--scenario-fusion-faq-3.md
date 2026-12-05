---
title: "剪贴板粘贴框遮挡智能填充选择框"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-faq-3
fileName: scenario-fusion-faq-3
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Scenario Fusion Kit（融合场景服务） > Scenario Fusion Kit常见问题"
updated: "2026-11-30 07:08:18"
---
# 剪贴板粘贴框遮挡智能填充选择框

**现象描述**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/pEkAM79aQxSG3X4zSArrzg/zh-cn_image_0000002826632869.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121213Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA96FB5C02CB993307163F1480526ADD72B574142D15D3C013295ED51F1A9E48)

**解决措施**

在代码文件中设置.selectionMenuHidden(true)，使剪贴板粘贴框隐藏。

```
Row() {
  Text('姓名：').textAlign(TextAlign.End).width('25%')
  TextInput().width('75%').contentType(ContentType.PERSON_FULL_NAME).selectionMenuHidden(true)
}
```
