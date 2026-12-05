---
title: "Tri-Fold Phone App Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-matext-guide
fileName: bpta-matext-guide
lang: en
section: "Best practices > Multi-device development > Multi-Device Experience Optimization > Mobile Phones"
updated: "2026-11-23 13:52:13"
---
# Tri-Fold Phone App Development

#### Overview

Huawei's tri-fold flagship phone features three interconnected screens that can operate in sync, with the hinges allowing the entire screen assembly to fold into three sections. Compared with a bar phone, a tri-fold phone has the following features:

- Its screen size is variable, and the device has user interfaces of different sizes and forms.
- It has special folding status and interaction events. A tri-fold phone can be folded in nine states. For details, see Device Folding Capability.
- The availability and position of the camera change in different folding states.

The main tri-fold phones are Mate XT, Mate XTs, and Mate XT 2.

- The three common usage states of Mate XT and Mate XTs are the single-screen state (F state), dual-screen state (M state), and triple-screen state (G state).
- Mate XT 2 introduces multiple folded states, including single-screen state (F state and N state), dual-screen state (LM state and RM state), and triple-screen state (G state).

| Product Name | Effect |
| --- | --- |
| **Mate XT** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/IGg_NnrcSnOzM0pC7E-NjA/en-us_image_0000002823965079.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=588A21BCCB6B74036F8000FE1D8BAA33A4493BA10E3D483E803C0838D265E264) |
| **Mate XT 2** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/kDRoSsFpRcKBu5ZKJhzSHw/en-us_image_0000002823965071.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=068AD68165578DA6FCC797FA9DCDF9D325B1B1D9B45369A21ED16A6D55D0615F) |

This topic provides the development guidelines for improving user experience of tri-fold phone apps. For details about the basic common capabilities of multi-device development, see [One-Time Development for Multi-Device Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

#### Hardware Specifications

#### Screen Specification Information

This section uses the common screen states of Mate XTs and Mate XT 2 as examples to describe the screen specifications of tri-fold phones.

| Product Name | Device State | Display Specifications (Width × Height) | Effect |
| --- | --- | --- | --- |
| **Mate XTs** | Single-screen state (F) (vertical) | Resolution (vp) (rounded down): 350 × 776 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/R0nGYSn8QVSL2a0ER0Yx5A/en-us_image_0000002795565000.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=983D0CB7EEDA30D7FF583A5EE60973CCE6E81EB123833755AE91B929F57BD9E5) |
| Resolution (px): 1008 × 2232 |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): sm × lg |  |  |  |
| Dual-screen state (M) (vertical) | Resolution (vp) (rounded down): 712 × 776 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/m1um-UTzRbSOeGdeT7rDog/en-us_image_0000002824005059.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B3FFF297D255D12B0C522DB0A32D2A95D38609833FBB1E7033195FBF1F83F2C) |  |
| Resolution (px): 2048 × 2232 |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): md × md |  |  |  |
| Triple-screen state (G) (horizontal) | Resolution (vp) (rounded down): 1107 × 776 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/CHJTt4VzSfG7gMrqn_CMwQ/en-us_image_0000002795565006.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E585481FC3F798AF666070D6678FBF50A8C5352B66CC762A5EE33385C58DCFD7) |  |
| Resolution (px): 3184 × 2232 |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): lg × sm |  |  |  |
| **Mate XT** **2** | Single-screen state (F) (vertical) | Resolution (vp) (rounded down): 380 × 814 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/mDo0bZvyRfW-ghO5eYg4yQ/en-us_image_0000002823965087.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADBB5DBAF8270B1ECFEDCACD78FE6471662DF131CE220BD5DB1E56F4C275AB54) |
| Resolution (px): 1140 × 2442 |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): sm × lg |  |  |  |
| Single-screen state (N) (vertical) | Resolution (vp) (rounded down): 378 × 744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/ZYvU8mOUR6ixroaT0GU62A/en-us_image_0000002795405088.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDE5155269B57B8272BAED2935AD772315CDEE277BF6BD98BCD09CFE0FDAF406) |  |
| Resolution (px): 1136 × 2232 |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): sm × lg |  |  |  |
| Dual-screen state (LM) (vertical) | Resolution (vp) (rounded down): 709 × 744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/VjslbFGBQ7u_hgPETAkaDg/en-us_image_0000002823965061.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EADCAC16FB0231CE3B079819ACE6570E430BB6DCC91AD7C668CBDBDD590EC028) |  |
| Resolution (px): 2128 × 2232 |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): md × md |  |  |  |
| Dual-screen state (RM) (vertical) | Resolution (vp) (rounded down): 682 × 744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/cos3W-7oRb-qErTSOPk5vQ/en-us_image_0000002795565032.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1AEE34490FA705F2F968D8CDF7F88FABAD81B953AAE0A18E73C36D623120555) |  |
| Resolution (px): 2048 × 2232 |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): md × md |  |  |  |
| Triple-screen state (G) (horizontal) | Resolution (vp) (rounded down): 1061 × 744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/sUesdn_YQGez-fzh1HDKPA/en-us_image_0000002795405078.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E2705B61E14B1E81E4447B34C8FB580544E3143A157B0BCA7F9B7F615AEA4E0) |  |
| Resolution (px): 3184 × 2232 |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): lg × sm |  |  |  |

#### Camera Hardware Information

This section describes the camera hardware information of triple-foldable phones. The cameras of Mate XTs and Mate XT 2 are used as examples. In each form, there is one front camera and one rear camera.

| Product Name | Device State | Camera Hardware Information | Effect |  |
| --- | --- | --- | --- | --- |
| **Mate XTs** | Single-screen state (F) (vertical) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/W-QsucpCQeu2tB00gdt94g/en-us_image_0000002795405060.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC063CEA5E3D7F0BA8FD3860FCEB9CB22BAA27E38E4753E5C8CA8D645D746493) |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| Dual-screen state (M) (vertical) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/GrmSHr9KTt2RrQzB_SKqqw/en-us_image_0000002795405094.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A2D7731EC9636960F0A1692AB6A2379C65008FB87E7323DAB2AFA2F86ACEE50) |  |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| Triple-screen state (G) (horizontal) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/I4kCPmvLRneoTe5u1oOPDA/en-us_image_0000002823965077.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C4C151485B7980AE0C4EA27535024B82AA8EFE05B46642D95465A204A849C71) |  |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| **Mate XT 2** | Single-screen state (F) (vertical) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/_tUTBrCNQQCvONf2ltdKsA/en-us_image_0000002823965059.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=72A3B57C6327094C19605D1ED6E5ADB7D4203D19B6E39396B927ED62EA0D40F8) |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| Single-screen state (N) (vertical) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/C91vJeAcRdGXgkxoGk3dWQ/en-us_image_0000002823965049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB5A21018217C98EB3E840ABCEF4AE09C0D70AB9B96ED70453A61A6A434F001B) |  |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| Dual-screen state (LM) (vertical) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/1iE6aEt_Sx2x5tD3eXGngg/en-us_image_0000002824005067.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A3673D88BB1DF55AFD6C08534568D9B2D47C1D39968828F315B188CA3D4087F) |  |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| Dual-screen state (RM) (vertical) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/DnBZjLXRSX-oVH6MH6CKAA/en-us_image_0000002795405074.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F82231DFBD40D2E539491E1D45D4D247B33F623D991355490DE82703EDE5D53) |  |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| Triple-screen state (G) (horizontal) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/5RUGjQznQoCllgjWiaqCbQ/en-us_image_0000002795405076.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFF528FA367FC4933E5AA71FB168DD36DD083C269E78933ECFFBDD08F78EAF2C) |  |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |

Rotation angle of the camera preview stream = (Lens installation angle + Screen rotation angle) % 360. After the device status changes (for example, the device rotates in landscape or portrait mode), the camera preview stream needs to be reset. For details about camera hardware differences and development, see [Cross-Device Camera Interface Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-camera).

In the dual-screen state (M state) of the Mate XTs and the RM state of the Mate XT 2, the front camera is available. However, due to the limitations of the device folding angle and user position, the imaging effect or user experience may not be ideal. Therefore, it is not recommended to use the front camera in these states.

#### Device Folding Capability

The tri-fold phone has nine folding states, each with its own unique features. You can think of it as two bi-fold screens combined. Each of the three screens has three folding states (folded, unfolded, and half-folded), resulting in a total of nine folding states (3 × 3 = 9).

The [display.getFoldStatus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10) API can be used to obtain the current folding state of a device. For details about the returned result, see [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldstatus10). The [display.getFoldDisplayMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfolddisplaymode10) API can be used to obtain the current display mode of a device. For details about the returned result, see [FoldDisplayMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#folddisplaymode10). The following table uses the Mate XTs as an example to describe the folded state and attributes of a tri-fold phone.

| [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldstatus10) | [FoldDisplayMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#folddisplaymode10) | Effect |
| --- | --- | --- |
| FOLD_STATUS_EXPANDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/y1fMriF8TuSdx9KfOsD-tA/en-us_image_0000002795565028.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB47271F9558B7CFF8CB9EF7673997DCF40CE2DEA6C347897CEE7BF73EAD0B99) |
| FOLD_STATUS_FOLDED | FOLD_DISPLAY_MODE_MAIN | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/RTpjbpHDS7aGt8dtcvjduw/en-us_image_0000002795565030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=68CAE8005200BEFBAA1AA094D8CE21CC6E6B89A50E6CF692F269FE4DF95DEE15) |
| FOLD_STATUS_HALF_FOLDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/cof1AqBNTjuiGTNlCZ7d2A/en-us_image_0000002824005041.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=64DD4B6A128414A4092685BB3A30EAA2F77F0CF0A53893DC009196ECC59B0DF0) |
| FOLD_STATUS_EXPANDED_WITH_SECOND_EXPANDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/kWjf7PCQSlWfaDN1V_r5ww/en-us_image_0000002795565022.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADF3F823B5EA1DC8721841F9C336B52CDB886C617802163A5656CB7E4FADEEB1) |
| FOLD_STATUS_EXPANDED_WITH_SECOND_HALF_FOLDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/Hs66UPwoRimK6hDojLlRmg/en-us_image_0000002795405096.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=988D8181382BFB5DA3554830A7DE735F82FB3401590D788B8DB87510BA0700AD) |
| FOLD_STATUS_FOLDED_WITH_SECOND_EXPANDED | FOLD_DISPLAY_MODE_MAIN | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/GQcP4FzlQNyLP4ATCjY-Ug/en-us_image_0000002824005043.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A5CEA5750FB093A9F7924C23DCD6F8209F40A1C407B912298A6BDC308ACAE90) |
| FOLD_STATUS_FOLDED_WITH_SECOND_HALF_FOLDED | FOLD_DISPLAY_MODE_MAIN | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/ziKqICKLS86Awr3cCHoSmQ/en-us_image_0000002823965057.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A7935E9219D0718DE8FD29257EFE447BD56B05827706D3E54222816F292EE87) |
| FOLD_STATUS_HALF_FOLDED_WITH_SECOND_EXPANDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/il5XcOKeSBuRmorBHvm7zw/en-us_image_0000002823965083.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=45DECFF98A4C51799877337C633E27CD63658432305D1EF5FEB1CE527BF93597) |
| FOLD_STATUS_HALF_FOLDED_WITH_SECOND_HALF_FOLDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/1M9tBzEOTP6r7-RCHswiKQ/en-us_image_0000002823965063.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0FED698DF446FD22B1580A1D52299448FF6B75F49BC65AE5FC5CDF0EBBD7D32) |

- The layout adaptation should be based on responsive breakpoints rather than the device folding status. Determine the page layout based on horizontal and vertical breakpoints to ensure consistent responsive performance across different screen states. Do not directly use the device folding status as the basis for determining the layout. This is to avoid display exceptions caused by device differences. For example, the FOLD_STATUS_EXPANDED state of Pura X corresponds to the unfolded state, which uses a bar phone layout. However, the FOLD_STATUS_EXPANDED state of a tri-fold phone corresponds to the dual-screen state, which should use a large square screen layout.
- Only special scenarios such as the hover state can be optimized. In such scenarios, you can use the folding status to implement dedicated layout design. For details about the effect, see Typical Semi-Folded State Adaptation Cases.

#### Innovation and Experience Improvement

#### Finger-Following Interaction

The dual-screen and triple-screen states of a tri-fold phone provide a wider display area, larger information capacity, and wider operation area. To further improve user experience of a tri-fold phone in dual-screen and triple-screen states, it is recommended that the system's new interaction capabilities be adapted. By integrating new features such as smart reachability, popup sheet, and finger-following sheet, users can perform operations more quickly and efficiently.

1. Smart reachability: The system provides the capability to detect the user's current holding hand information. Apps can use the detected hand information to adaptively adjust the display position of core interaction components, effectively improving the convenience of one-handed operation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/-c38A0LXTIqB8ZOqMdng8Q/en-us_image_0000002824005039.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8009698D2EC64D16FDE16E1949A1C56EC84B7245AC7A7B8FD909D556D7A9FB07)
  Subscribe to the [motion.on('holdingHandChanged')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-awareness-motion#motiononholdinghandchanged-20) event to obtain the hand holding information and change the display position of the component.
2. Popup sheet: To minimize lengthy user operation paths, position a popover dialog closer to the hand for quicker user interaction on phones in dual-screen or triple-screen state.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/CKlCUjtLTjK6ouPDlL5IdA/en-us_image_0000002795405100.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB417260722E413C9E82276C496654D0FCF47FAE1ACB2E5B3A86C9667B7A1413)
  When building the UI layout, you can use a conditional expression to determine the display behavior. If the horizontal breakpoint is sm, use a regular centered dialog box. Otherwise, use a popover dialog [PopoverDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#popoverdialog14) to improve the operation efficiency on large-screen devices.
3. Finger-following sheet: In single-screen state, the sheet usually pops up from the bottom of the screen. In dual-screen state, it is recommended that the sheet be displayed in the middle. In triple-screen state, the finger-following sheet or the center sheet can be displayed, depending on service requirements.
  When using [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) to bind the sheet transition, set the sheet attribute **preferType** to [SheetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheettype11).POPUP. After this attribute is set, the bottom pop-up window is displayed by default for devices whose window width is less than 600 vp, and the popup sheet is automatically displayed for other devices.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/Tg264V_cQCuE3gBHUbwNDQ/en-us_image_0000002823965065.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=73F60331BDB3A14B4183DAE4C10C039A9A316502675117558F9B2632171852D7)

#### Semi-Folded State Adaptation

The Mate XT series can switch from the dual-screen state to the semi-folded state. In this state, the device can rest steadily on a desktop, enabling a hands-free experience. It is commonly used in scenarios that do not require frequent interaction, such as video calls, video playback, photography, and music listening. The upper and lower screens need to be properly arranged in such a way that the displayed content avoids the crease in the semi-folded state. For details, see [Semi-Folded State of Foldable Screens](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-folded-hover).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/hLKXvL-pQR-zv3To_fX8uA/en-us_image_0000002795405080.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB61030648F961B9C5B9017CA9C95686329A33F98AEF4A601F3C701500029D7B)

Due to hardware differences, Mate XT 2 does not support the semi-folded state.

#### Open/Close Adaptation

Opening-closing continuity means that an app maintains the continuity of page content, task progress, and running status when switching between screen forms and window states. Users can quickly resume their previous operations, ensuring a smooth transition. For example, when a tri-fold device switches between the single-screen, dual-screen, and triple-screen states, the app page content remains unchanged and the status is seamlessly continued, ensuring that the user experience is not affected. For details about the implementation, see [Opening-Closing Continuity](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section16541144511135).

#### Floating Components

A tri-fold device can be used in single-screen, dual-screen, and triple-screen states. The [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute of the [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component is used to implement the floating navigation bar, which can adapt to various form switching scenarios and fully utilize the visible screen area. The transparent frosted material effect can be configured using the [SystemMaterialParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#systemmaterialparams) parameter to improve the transparency of the UI and adapt to immersive browsing experience. The [HdsTabsMiniBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#hdstabsminibar) component can be used to extend the mini tab bar, expand multi-dimensional quick entries, and adapt to partition operations in dual-screen and triple-screen states. In addition, the interaction logic is unified in single-screen, dual-screen, and triple-screen states, reducing user switching costs and effectively improving operation efficiency and user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/yV8aq5sVSOWaNvCjb23q6Q/en-us_image_0000002795565004.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=96250236C542D24934AA8D88870CBDDCDF131BFD14D4B1E34DDC84187452B441)

#### Adaptive Immersion

A tri-fold device has three states: single-screen, dual-screen, and triple-screen. To avoid issues such as stretching, cropping, and incorrect display ratio of the video playback image during form switching, the adaptive immersive full-screen playback solution can be used. This solution simplifies UI elements and reduces visual interference, allowing users to focus on the video image and fully utilize the large screen's wide view, thereby effectively improving the viewing experience. For details about the implementation, see [Adapting Videos to Different Screen Sizes](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section1452572513130).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/xq355paNSbqOsgb38cIisg/en-us_image_0000002795565036.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=74890CFA11939D06A6BB4385168E9E0E455D2476F9AC99B6A60DDBB0178606BC)

#### Stylus Adaptation

Tri-fold devices mainly use a touchscreen for interactions. Common operations include tap, double-tap, long press, and drag. You can perform functionality adaptation based on these operations. For details, see [Interaction Event](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction).

Mate XTs and Mate XT 2 are equipped with styluses, which support seamless connection and low-latency transmission. The styluses are ready to use upon opening the box and can be used for global annotation, quick note-taking, and remote control, providing a smooth and natural writing and interaction experience. The [Pen Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-introduction) capability provided by the system can help developers flexibly integrate APIs such as handwriting suite, Color picker, and Instant Shape, improving the extensibility and creation efficiency of writing interaction.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/lv3pUDjsSUepbb80rdFNyA/en-us_image_0000002795565020.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F22FADAC8D42F8AEE67E20053B4E9762509BCCE5B2AB53066B89164FEEC0710)

#### Keyboard and Mouse Adaptation

In addition to touchscreen interactions, triple-fold devices also support interactions by connecting a keyboard or a mouse. Take the Mate XTs as an example. The adaptation of keyboard and mouse interactions should include:

- Mouse hover effect: It is recommended that UI components that support interaction within apps on tri-fold devices be adapted to support the mouse hover effect. For details about the development solution, see adaptation of unified interaction events.
- Keyboard shortcuts: Apps must support common shortcuts to improve user operation efficiency. For details about the development solution, see adaptation of unified interaction events.

When an external keyboard is connected to the tablet, the system provides the ESC key event by default. If the app does not listen for the ESC key event, the previous page is displayed. **onKeyEvent** bubbles up by default. In the callback of **onKeyEvent**, return **true** if this event has been processed. This action stops the event from continuing to bubble up and avoids repeated responses from upper layers, thereby preventing the key event from being triggered multiple times.

#### Focus Navigation

When users interact with an app indirectly using keyboards connected to tri-fold devices, you are advised to set interactive elements to a focusable state and configure visual effects for focus states to clearly indicate the current focus position and enhance interaction experience. For details about the development solution, see [Focus Events](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction#section168661941154220).

Generally, tri-fold devices mainly rely on touchscreens for interaction and can be adapted through [unified interactions](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction#section088812013815). When external keyboards and mouse devices are connected, the mouse floating effect, keyboard shortcuts, and focus navigation can be adapted to improve the operation experience of multiple input modes.

#### Multitask View

The [multitask view](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-intro#multitask-views) feature is designed to help users efficiently handle multiple tasks. With this feature, users can run multiple apps on the same screen concurrently and quickly switch between them, breaking through the physical limitations of the screen and improving operation efficiency. Take Mate XTs as an example. In its triple -screen landscape state, the device provides a larger display view and stronger information display and content bearing capabilities. The multitask view capability can fully carry out the space advantages of the device's large screen. A maximum of three windows can run concurrently on the same screen, enabling users to browse information, edit content, and communicate for work at the same time. Multiple tasks can be processed synchronously without conflicting with each other, implementing one-stop collaboration of office, entertainment, and daily operations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/ARbpT6tBSCK8gcgGq_ZstA/en-us_image_0000002795405098.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AA852A4A458F1C0DA7CFC5AB27328F9E059374B3A74F1396292490B18FED482)

#### Common Device Adaptation Issues

#### Truncated/Blank Areas

**Layout Is Normal on Tablets, but Abnormal in the G State of the Tri-Fold Phone**

Issue description: The app page is displayed properly on the tablet, but the image is too large, the font is too large, the image is stretched or compressed, or there is blank space on the screen in the tri-fold device in G state.

Possible cause: You use **"deviceType === tablet"** as the condition for determining the lg breakpoint layout, which adapts only to tablets. As a result, the tri-fold device in the triple-screen state cannot match the correct layout, causing display exceptions.

Solution: The UX layout should be determined based on the window size and shape, not the physical device type. The same UX layout must be consistent across different devices with the same window size. The tri-fold device in triple-screen state should have the same layout as a tablet, the tri-fold device in dual-screen state should have the same layout as a bi-fold device in unfolded state, and the tri-fold device in single-screen state should have the same layout as a bar phone. It is recommended that the breakpoint solution be used to replace the device form API to implement a unified UX layout determination logic. For details, see [Breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301).

The page layout displayed in different folding states of a tri-fold device is determined using the horizontal breakpoint of one-time development for multi-device deployment. The following methods are not recommended for determining UX layout:

1. deviceInfo.deviceType: If the UX layout is determined by device type, the same UX layout cannot be used for one-time development for multi-device deployment.
2. display.isFoldable, display.getFoldStatus and display.getFoldDisplayMode: These APIs cannot distinguish between bi-fold, small-fold, wide-fold, and tri-fold devices, resulting in poor scalability. Most layout exceptions that occur during the folding and unfolding of foldable devices are caused by using the folding status and folding display mode as the layout determination conditions. Even if different foldable screens are in the same folding state, their actual screen attributes differ significantly. If they share the same layout, display issues may arise.

**Incomplete or Abnormal App Starting Window in Unfolded State**

Issue description: When an app is launched on a foldable device in unfolded state, the starting window of the app is not fully displayed on the screen, resulting in blank areas or a truncated page layout.

Possible cause: The starting window is not configured for the app.

Solution: You need to [configure an enhanced starting window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/launch-page-config#configuring-an-enhanced-starting-window) for the app. After the configuration, resources such as the background, images, and icons on the starting window can be automatically adapted to the window size to ensure proper display on devices of different states. For details about the tags, see [startWindow](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#startwindow).

#### Abnormal Rotation

**Tri-Fold Phone's G State Supports Only the Portrait Mode and Cannot Be Rotated**

Issue description: In the G state, a tri-fold device supports only the portrait mode and cannot be rotated.

Possible cause: The developer sets that the rotation feature is enabled when the folding status of the bi-fold device is **FoldStatus.FOLD_STATUS_EXPANDED** (expanded state), and the screen is in portrait mode by default in other states. However, the folding status of the tri-fold device in the G state is **FoldStatus.FOLD_STATUS_EXPANDED_WITH_SECOND_EXPANDED**, which does not match the folding status of the bi-fold device. Therefore, the rotation cannot be triggered, and only the portrait mode is supported.

Solution: Change the **orientation** attribute in the **module.json5** configuration file to **FOLLOW_DESKTOP** according to the rule of [Following the Home Screen Rotation Policies](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction#section3434202623320).

**Screen Orientation Changes During Folding and Unfolding**

Issue description: When a tri-fold device is in the default state and the screen is not actively rotated, the display orientation of the screen automatically changes during the folding and unfolding of the screen.

Possible cause: In different folding states of a tri-fold device, even if the screen rotation angle is the same, the system defines the display orientation differently.

Solution: During development, pay attention to the differences in the default display orientation in different folding states of a tri-fold device to avoid page layout or function exceptions caused by incorrect orientation determination.

| Tri-Fold Folding State | Single-screen State (F State) | Dual-screen State (M State) | Triple-screen State (G State) |
| --- | --- | --- | --- |
| Display effect (charging port facing downwards) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/__KAU-TgSDi7dne3ypyGpw/en-us_image_0000002795565008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=799D2CC3DEE0C88E7E971DF422EB23C4AF25A44ECCB88CE6B6546645A608EFBC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/6eAeIvNLSS2rCQIwP4MxJw/en-us_image_0000002824005065.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=063300C8CCA4B90C7033A2DCC2BBF510C6D659ADE25E7E2249273D6D02995EEF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/TS5Nmg95QTe0lO59JO003A/en-us_image_0000002824005069.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8011BFA863B5BDAF5FDF87E6F4F229DDAA23E414913FA98B1473BC189C99EC74) |
| Screen rotation angle ([Display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display).rotation) | 0 | 0 | 0 |
| Screen orientation ([Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10)) | Portrait mode (**PORTRAIT**) | Portrait mode (**PORTRAIT**) | Inverted landscape mode (**LANDSCAPE_INVERTED**) |
