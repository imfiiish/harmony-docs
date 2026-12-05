---
title: "DownloadFileButton"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-downloadfilebutton
fileName: ohos-arkui-advanced-downloadfilebutton
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:57:56"
---
# DownloadFileButton

A download file button that provides a unified style of download button in file download scenarios.

This component is supported since API version 12. Updates will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { DownloadFileButton } from '@kit.ArkUI';
```

#### Child Components

Not supported

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

#### DownloadFileButton

DownloadFileButton({ contentOptions: DownloadContentOptions, styleOptions: DownloadStyleOptions })

Defines a download file button that provides a unified style of download button in file download scenarios.

**Decorator**: @Component

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| contentOptions | [DownloadContentOptions](#downloadcontentoptions) | Yes | @State | Content displayed on the download button. |
| styleOptions | [DownloadStyleOptions](#downloadstyleoptions) | Yes | @State | Options for creating the download file button. |

#### DownloadContentOptions

Defines the content displayed in the download file button.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | [DownloadIconStyle](#downloadiconstyle) | No | Yes | Icon style of the download button. Default value: not set. If this parameter is not passed, no icon is displayed. At least one of icon and text must be set; otherwise, the component cannot be displayed properly. |
| text | [DownloadDescription](#downloaddescription) | No | Yes | Text description of the download button. Default value: not set. If this parameter is not passed, no text description is displayed. At least one of icon and text must be set; otherwise, the component cannot be displayed properly. |

#### DownloadStyleOptions

Defines the style of the icon and text in the download file button.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| iconSize | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Size of the icon on the download button. The percentage format is not supported. This attribute takes effect only when **contentOptions.icon** is set. Default value: 16vp Unit: vp |
| layoutDirection | [DownloadLayoutDirection](#downloadlayoutdirection) | No | Yes | Layout direction of the icon and text on the download button. This attribute takes effect only when both **contentOptions.icon** and **contentOptions.text** are set. Default value: **DownloadLayoutDirection.HORIZONTAL** |
| fontSize | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Size of the text on the download button. The percentage format is not supported. This attribute takes effect only when **contentOptions.text** is set. Default value: **16fp** Unit: fp |
| fontStyle | [FontStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontstyle) | No | Yes | Style of the text on the download button. This attribute takes effect only when **contentOptions.text** is set. Default value: **FontStyle.Normal** |
| fontWeight | number\|[FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontweight)\|string | No | Yes | Font weight of the text on the download button. This attribute takes effect only when **contentOptions.text** is set. For the number type, the value ranges from 100 to 900 at an interval of 100, and the default value is 400. A larger value indicates a heavier font weight. For the string type, only the string form of the number type value is supported, for example, "400", as well as "bold", "bolder", "lighter", "regular", and "medium", which correspond to the respective enum values in **FontWeight**. Default value: **FontWeight.Medium** |
| fontFamily | string\|[Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Font of the text on the download button. This attribute takes effect only when **contentOptions.text** is set. Default font: **'HarmonyOS Sans'** |
| fontColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the text on the download button. This attribute takes effect only when **contentOptions.text** is set. Default value: **#ffffffff** |
| iconColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the icon on the download button. This attribute takes effect only when **contentOptions.icon** is set. Default value: **#ffffffff** |
| textIconSpace | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Spacing between the icon and text on the download button. This attribute takes effect only when both **contentOptions.icon** and **contentOptions.text** are set. Default value: **4vp** Unit: vp |

#### DownloadIconStyle

Defines the icon style of the download file button.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| FULL_FILLED | 1 | Filled style icon. |
| LINES | 2 | Line style icon. |

#### DownloadDescription

Defines the description on the download button. Different text descriptions apply to different scenarios: **DOWNLOAD** is used for general file download scenarios, **DOWNLOAD_FILE** is used for download scenarios where the file object needs to be emphasized, the **SAVE** series is used for saving scenarios (such as saving images and saving files), **DOWNLOAD_AND_SHARE** is used for scenarios where sharing is required after download, and the **RECEIVE** series is used for file receiving scenarios.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DOWNLOAD | 1 | The text on the download file button is **Download**. |
| DOWNLOAD_FILE | 2 | The text on the download file button is **Download File**. |
| SAVE | 3 | The text on the download file button is **Save**. |
| SAVE_IMAGE | 4 | The text on the download file button is **Save Image**. |
| SAVE_FILE | 5 | The text on the download file button is **Save File**. |
| DOWNLOAD_AND_SHARE | 6 | The text on the download file button is **Download and Share**. |
| RECEIVE | 7 | The text on the download file button is **Receive**. |
| CONTINUE_TO_RECEIVE | 8 | The text on the download file button is **Continue**. |

#### DownloadLayoutDirection

Defines the direction of the icon and text in the download file button.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| HORIZONTAL | 0 | The icon and text on the download file button are arranged horizontally. |
| VERTICAL | 1 | The icon and text on the download file button are arranged vertically. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### Example

```
// xxx.ets

import { picker } from '@kit.CoreFileKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { DownloadFileButton, DownloadLayoutDirection, DownloadIconStyle, DownloadDescription } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    Column() {
      DownloadFileButton({
        contentOptions: {
          icon: DownloadIconStyle.FULL_FILLED,
          text: DownloadDescription.DOWNLOAD
        },
        styleOptions: {
          iconSize: '16vp',
          layoutDirection: DownloadLayoutDirection.HORIZONTAL,
          fontSize: '16vp',
          fontStyle: FontStyle.Normal,
          fontWeight: FontWeight.Medium,
          fontFamily: 'HarmonyOS Sans',
          fontColor: '#ffffffff',
          iconColor: '#ffffffff',
          textIconSpace: '4vp'
       }
      })
        .backgroundColor('#007dff')
        .borderStyle(BorderStyle.Dotted)
        .borderWidth(0)
        .borderRadius('24vp')
        .position({ x: 0, y: 0 })
        .markAnchor({ x: 0, y: 0 })
        .offset({ x: 0, y: 0 })
        .constraintSize({})
        .padding({
          top: '12vp',
          bottom: '12vp',
          left: '24vp',
          right: '24vp'
        })
        .onClick(() => {
          this.downloadAction();
        })
    }
  }

  downloadAction() {
    try {
      const document = new picker.DocumentSaveOptions();
      document.pickerMode = picker.DocumentPickerMode.DOWNLOAD;
      new picker.DocumentViewPicker().save(document, (err: BusinessError, result: Array<string>) => {
        if (err) {
          return;
        }
        console.info(`downloadAction result:  ${JSON.stringify(result)}`);
      });
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      console.error(`downloadAction failed. Code: ${err.code}, message: ${err.message}`);
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/SZCZYt8KSIexyOw6WffVAQ/en-us_image_0000002828551451.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A739748BE91831FDB8965060EE0EF24EBE8ADF9483048E52BCAE67360819A03)
