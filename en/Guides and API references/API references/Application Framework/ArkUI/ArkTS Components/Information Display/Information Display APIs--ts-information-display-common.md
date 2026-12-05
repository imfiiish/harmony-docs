---
title: "Information Display APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-information-display-common
fileName: ts-information-display-common
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Information Display"
updated: "2026-12-02 11:58:25"
---
# Information Display APIs

Provides APIs for displaying information in [Gauge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge) and [DataPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datapanel) components.

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### MultiShadowOptions

Defines shadow style properties.

**Widget capability**: This API can be used in ArkTS widgets since API version 23.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| radius | number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Shadow blur radius. The default value varies by API version. API version 10 and earlier versions: **5** Since API version 11: **20** Unit: vp. The value of the number type must be greater than 0. **NOTE** A value less than or equal to 0 is handled as the default value. |
| offsetX | number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | X-axis offset. There is no value range restriction for the number type. Default value: **5** Unit: vp. |
| offsetY | number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Y-axis offset. There is no value range restriction for the number type. Default value: **5** Unit: vp. |
