---
title: "namespace (ASON)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-utils-ason
fileName: arkts-apis-arkts-utils-ason
lang: en
section: "Guides and API references > API references > Application Framework > ArkTS > ArkTS APIs > @arkts.utils (ArkTS Utils)"
updated: "2026-12-02 11:56:56"
---
# namespace (ASON)

A utility class used to parse JSON strings into [sendable data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable#sendable-data-types). ASON allows you to parse JSON strings and generate Sendable data for pass-by-reference across concurrent instances. It also supports conversion from Sendable data into JSON strings.

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

This module can be imported only to ArkTS files (with the file name extension .ets).

#### Modules to Import

```
import { ArkTSUtils } from '@kit.ArkTS';
```

#### ISendable

type ISendable = lang.ISendable

**ISendable** is the parent type of all sendable types except null and undefined. It does not have any necessary methods or properties.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Utils.Lang

| Type | Description |
| --- | --- |
| [lang.ISendable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkts-lang#isendable) | The parent type of all Sendable types. |

#### Transformer

type Transformer = (this: ISendable, key: string, value: ISendable | undefined | null) => ISendable | undefined | null

Defines the type of the conversion result function.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Utils.Lang

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| this | [ISendable](#isendable) | Yes | Object to which the key-value pair to parse belongs. |
| key | string | Yes | Key to parse. |
| value | [ISendable](#isendable) \| undefined \| null | Yes | Value of the key-value pair to parse. |

**Return value**

| Type | Description |
| --- | --- |
| [ISendable](#isendable) \| undefined \| null | **ISendable** object, undefined, or null. |

#### BigIntMode

Enumerates the modes for processing BigInt.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Utils.Lang

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | BigInt is not supported. |
| PARSE_AS_BIGINT | 1 | Parses an integer that is less than -(2^53-1) or greater than (2^53-1) as BigInt. |
| ALWAYS_PARSE_AS_BIGINT | 2 | Parses all integers as BigInt. |

#### ParseReturnType

Enumerates the return types of the parsing result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Utils.Lang

| Name | Value | Description |
| --- | --- | --- |
| OBJECT | 0 | Returns a **SendableObject** object. **Atomic service API**: This API can be used in atomic services since API version 12. |
| MAP13+ | 1 | Returns a **SendableMap** object. **Atomic service API**: This API can be used in atomic services since API version 13. |

#### ParseOptions

Describes the parsing options, which define the BigInt processing mode and the return type of the parsing result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Utils.Lang

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| bigIntMode | [BigIntMode](#bigintmode) | No | No | Mode for processing BigInt. |
| parseReturnType | [ParseReturnType](#parsereturntype) | No | No | Return type of the parsing result. |

#### parse

parse(text: string, reviver?: Transformer, options?: ParseOptions): ISendable | null

Parses a JSON string to generate ISendable data or null.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Utils.Lang

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Valid JSON string. |
| reviver | [Transformer](#transformer) | No | Conversion function. This parameter can be used to modify the value generated after parsing. The default value is undefined. Currently, only the value **undefined** is supported. Other values will be ignored or considered invalid. |
| options | [ParseOptions](#parseoptions) | No | Parsing options. This parameter is used to control the type of the parsing result. The default value is undefined. |

**Return value**

| Type | Description |
| --- | --- |
| [ISendable](#isendable) \| null | ISendable data or **null** (if **null** is passed in). |

**Example**

```
import { ArkTSUtils, collections, lang} from '@kit.ArkTS';

type ISendable = lang.ISendable;
let jsonText = '{"name": "John", "age": 30, "city": "ChongQing"}';
let obj = ArkTSUtils.ASON.parse(jsonText) as ISendable;
console.info((obj as object)?.["name"]);
// Expected output: 'John'
console.info((obj as object)?.["age"]);
// Expected output: 30
console.info((obj as object)?.["city"]);
// Expected output: 'ChongQing'

let options: ArkTSUtils.ASON.ParseOptions = {
  bigIntMode: ArkTSUtils.ASON.BigIntMode.PARSE_AS_BIGINT,
  parseReturnType: ArkTSUtils.ASON.ParseReturnType.OBJECT,
}
let numberText = '{"largeNumber":112233445566778899}';
let parsedNumberData = ArkTSUtils.ASON.parse(numberText, undefined, options) as ISendable;

console.info((parsedNumberData as object)?.["largeNumber"]);
// Expected output: 112233445566778899

let options2: ArkTSUtils.ASON.ParseOptions = {
  bigIntMode: ArkTSUtils.ASON.BigIntMode.PARSE_AS_BIGINT,
  parseReturnType: ArkTSUtils.ASON.ParseReturnType.MAP,
}
let mapText = '{"largeNumber":112233445566778899}';
let parsedMap = ArkTSUtils.ASON.parse(mapText, undefined, options2);
console.info(`parsedMap is ${parsedMap}`);
// Expected output: parsedMap is [object SendableMap]
console.info(`largeNumber is ${(parsedMap as collections.Map<string,bigint>).get("largeNumber")}`);
// Expected output: largeNumber is 112233445566778899
```

#### stringify

stringify(value: Object | null | undefined): string

Converts ArkTS object data into a JSON string, with additional support for Map and Set types.

Since API 18, the parameter type is changed to Object. In versions earlier than API 18, only the ISendable type is supported (except [Int8Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-int8array), [Uint8Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint8array), [Int16Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-int16array), [Uint16Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint16array), [Int32Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-int32array), [Uint32Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint32array), [Uint8ClampedArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-uint8clampedarray) and [Float32Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-float32array)).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Utils.Lang

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | Object \| null \| undefined | Yes | ArkTS object data. |

**Return value**

| Type | Description |
| --- | --- |
| string | JSON string. |

**Example**

```
import { ArkTSUtils, collections, HashMap, HashSet } from '@kit.ArkTS';

let hashMap = new HashMap<string,string>();
hashMap.set("ha", "a");
hashMap.set("sh", "b");
hashMap.set("map", "c");
let str1 = ArkTSUtils.ASON.stringify(hashMap);
console.info(str1);
// Because the storage order of HashMap is determined by hashCode, the storage position is uncertain. The output may be: '{"sh":"b", "ha":"a", "map":"c"}'
let hashSet = new HashSet<string>();
hashSet.add("ha");
hashSet.add("sh");
hashSet.add("set");
let str2 = ArkTSUtils.ASON.stringify(hashSet);
console.info(str2);
// Because the storage order of HashSet is determined by hashCode, the storage position is uncertain. The output may be: '["set", "sh", "ha"]'
let map = new Map<string,string>();
map.set("m", "a");
map.set("a", "b");
map.set("p", "c");
let str3 = ArkTSUtils.ASON.stringify(map);
console.info(str3);
// Expected output: '{"m":"a", "a":"b", "p":"c"}'
let set = new Set<string>();
set.add("s");
set.add("e");
set.add("t");
let str4 = ArkTSUtils.ASON.stringify(set);
console.info(str4);
// Expected output: '["s", "e", "t"]'
let sendableMap = new collections.Map<string,string>();
sendableMap.set("send", "a");
sendableMap.set("able", "b");
sendableMap.set("map", "c");
let str5 = ArkTSUtils.ASON.stringify(sendableMap);
console.info(str5);
// Expected output: '{"send":"a", "able":"b", "map":"c"}'
let sendableSet = new collections.Set<string>();
sendableSet.add("send");
sendableSet.add("able");
sendableSet.add("set");
let str6 = ArkTSUtils.ASON.stringify(sendableSet);
console.info(str6);
// Expected output: '["send", "able", "set"]'
```
