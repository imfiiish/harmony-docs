---
title: "OhosImageReceiverInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagereceiverinfo
fileName: capi-image-ohosimagereceiverinfo
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# OhosImageReceiverInfo

```
struct OhosImageReceiverInfo {...}
```

#### Overview

The struct describes the information about an image receiver.

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_receiver_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t width | Default width of the image received by the consumer, in pixels. |
| int32_t height | Default height of the image received by the consumer, in pixels. |
| int32_t format | Image format **OHOS_IMAGE_FORMAT_JPEG** created by using the receiver. |
| int32_t capicity | Maximum number of images that can be cached. This parameter is used only as an expected value. The actual capacity is determined by the device hardware. |
