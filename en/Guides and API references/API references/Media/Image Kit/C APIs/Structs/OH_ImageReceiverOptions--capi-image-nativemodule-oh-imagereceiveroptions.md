---
title: "OH_ImageReceiverOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagereceiveroptions
fileName: capi-image-nativemodule-oh-imagereceiveroptions
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:40"
---
# OH_ImageReceiverOptions

```
typedef struct OH_ImageReceiverOptions OH_ImageReceiverOptions
```

#### Overview

The struct describes the data type name of the image receiver options.

OH_ImageReceiverOptions is the image receiver option setter struct encapsulated at the native layer. It is used to pass parameters during the creation of an OH_ImageReceiverNative object. The struct cannot be directly operated. Instead, functions must be called to create and release the struct and operate the fields in the struct.

To create an OH_ImageReceiverOptions object, call [OH_ImageReceiverOptions_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-native-h#oh_imagereceiveroptions_create).

To release an OH_ImageReceiverOptions object, call [OH_ImageReceiverOptions_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-native-h#oh_imagereceiveroptions_release).

The table below describes the content and operation mode of the OH_ImageReceiverOptions struct.

| Field Type | Field Name | Field Description | Operation Function | Function Description |
| --- | --- | --- | --- | --- |
| Image_Size | size | Image size. | [OH_ImageReceiverOptions_GetSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-native-h#oh_imagereceiveroptions_getsize) | Obtains the image size of an OH_ImageReceiverOptions object. |
| Image_Size | size | Image size. | [OH_ImageReceiverOptions_SetSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-native-h#oh_imagereceiveroptions_setsize) | Sets the image size of an OH_ImageReceiverOptions object. |
| int32_t | capacity | Capacity of the image buffer. | [OH_ImageReceiverOptions_GetCapacity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-native-h#oh_imagereceiveroptions_getcapacity) | Obtains the image cache capacity of an OH_ImageReceiverOptions object. |
| int32_t | capacity | Capacity of the image buffer. | [OH_ImageReceiverOptions_SetCapacity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-native-h#oh_imagereceiveroptions_setcapacity) | Sets the image cache capacity of an OH_ImageReceiverOptions object. |

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_receiver_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-native-h)
