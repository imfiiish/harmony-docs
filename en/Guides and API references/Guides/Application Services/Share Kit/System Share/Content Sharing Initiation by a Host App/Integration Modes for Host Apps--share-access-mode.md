---
title: "Integration Modes for Host Apps"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-access-mode
fileName: share-access-mode
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > System Share > Content Sharing Initiation by a Host App"
updated: "2026-12-02 11:49:27"
---
# Integration Modes for Host Apps

Share Kit provides two modes for host apps to integrate the System Share capability.

| Integration Mode | Method & Application Scenario | Display Effect |
| --- | --- | --- |
| Full integration | **Directly use the system sharing panel.** This mode is applicable to Huawei-developed apps and apps which do not have business requirements on the sharing mode area. You can directly use the system sharing panel to reduce development costs. | The system sharing panel is directly used. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/Hk8IqfVBQxOHJn9Y7uNs4g/en-us_image_0000002800110654.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EEB6D2DD2924A6D5FAC7DD409FE3A42C1DE66E9FA42C510081A8DAA5003A667) |
| Half integration | **You develop the sharing panel and provide the System Share entry on the sharing panel.** This mode is applicable to apps which have business requirements for the sharing mode area or have their unique service logic. | On the left is a demo of your self-developed sharing panel, which provides the System Share entry. When a user taps **System Share**, the system sharing panel is displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/Wlw_ZdsRTN2igzJ4EFYTeA/en-us_image_0000002828550547.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D626315191E8F747EAA993B42573F35C93D832AD098C24A2F68EBA86FCEE7FB) |

#### Sample Code for the Full Integration Mode

[Reference: Development Procedure for Initiating Content Sharing Through System Share in a Mobile App](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-mobilephone-app-share#development-procedure)

#### Code Snippet for the Half Integration Mode

To enhance sharing experience, use the HarmonyOS system resource **$r('sys.symbol.share')** for the icon and **System Share** for text. Do not change the settings.

```
// Use the icon in Symbol format provided by the system as the sharing icon.
SymbolGlyph($r('sys.symbol.share'))
// Use System Share as the text.
Text('System Share')
```

For details about the complete sample code, please refer to [Sample Code - Access Model](https://gitcode.com/harmonyos_samples/share-kit_-sample-code_-clientdemo_-arkts/blob/master/entry/src/main/ets/components/AccessModel.ets).
