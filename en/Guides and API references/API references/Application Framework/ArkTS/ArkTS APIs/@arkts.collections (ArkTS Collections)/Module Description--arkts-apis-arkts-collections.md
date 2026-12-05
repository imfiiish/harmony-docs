---
title: "Module Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections
fileName: arkts-apis-arkts-collections
lang: en
section: "Guides and API references > API references > Application Framework > ArkTS > ArkTS APIs > @arkts.collections (ArkTS Collections)"
updated: "2026-12-02 11:56:03"
---
# Module Description

The ArkTS container set provided by this module can be used for high-performance data transfer in concurrent scenarios. Its functions are similar to those of the corresponding built-in JavaScript containers, but an ArkTS container instance cannot add or update properties through "." or "[]".

When an ArkTS container is passed between multiple concurrent instances, the default behavior is reference passing, which allows multiple concurrent instances to operate on the same container instance at the same time. In addition, copy passing is also supported, that is, each concurrent instance holds an ArkTS container instance.

ArkTS containers are not thread-safe. They internally use a fail-fast mechanism: when it is detected that multiple concurrent instances make structural changes to a container at the same time, an exception is triggered. Therefore, when reading from and writing to a container in multiple threads, the container user must use the asynchronous lock mechanism provided by ArkTS to ensure safe access to the ArkTS container.

Currently, the following ArkTS containers are provided: [Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-array), [Map](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-map), [Set](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-set), TypedArray ([Int8Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-int8array), [Uint8Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint8array), [Int16Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-int16array), [Uint16Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint16array), [Int32Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-int32array), [Uint32Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint32array), [Uint8ClampedArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint8clampedarray) and [Float32Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-float32array)), [ArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-arraybuffer), [BitVector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-bitvector), and [ConcatArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-concatarray).

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- This module can be imported only to ArkTS files (with the file name extension .ets).

#### Modules to Import

```
import { collections } from '@kit.ArkTS';
```
