---
title: "Modal Page Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-modal-overview
fileName: arkts-modal-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Popup Windows > Binding Modal Pages"
updated: "2026-12-02 11:51:24"
---
# Modal Page Overview

Modal pages are interactive popups featuring expansive panels that display critical information or enable operations while maintaining the current context. Unlike conventional popup components, modal pages provide substantially more space for content, which you must populate with custom components. By default, these modal pages require explicit user interaction to dismiss. ArkUI offers two distinct types of modal pages: semi-modal and full-modal, each serving different interaction patterns.

- Semi-modal: ideal for multi-form effects, allowing for various styles across different device widths. Users can dismiss the semi-modal page through side swiping, touching the mask, touching the close button, or pulling down.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/EHXPFSsoRzmlPDQOLyYbyw/en-us_image_0000002828549155.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=78BB8D97111DF2E548EEECD05A4B84517FF3AAF408BDB13BCD85A598F30402FC)
- Full-modal: designed for full-screen modal dialog boxes that demand user attention. By default, side swiping is required to dismiss the full-modal page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/mnypVHDJQSyAgenlPlckVQ/en-us_image_0000002828669081.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E37FA53BEE266173897600AECF8A56C61135833588CF1B7C39BC13EF7661F6F)

#### Available APIs

| API | Description |
| --- | --- |
| [bindContentCover](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-contentcover-page) | Use this API to display a full-modal page. It can work with the transition animation and shared element animation to implement complex transition animation effects, for example, displaying an image in full in the modal upon the click of a thumbnail. |
| [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sheet-page) | Use this API to display a custom semi-modal page, for example, a sharing confirmation dialog box. |
| [openBindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#openbindsheet12)/ [updateBindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#updatebindsheet12)/ [closeBindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#closebindsheet12) | Use this API for scenarios independent of UI components, such as global launch, updates, and shutdowns. |

#### Specifications Constraints

- It is recommended that you use the dialog box APIs provided by UIContext. For details about other specifications constraints, see openBindSheet, updateBindSheet, and closeBindSheet.
