---
title: "fast_collections_hashmap.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-collections-hashmap-8h
fileName: fast-kit-fast-collections-hashmap-8h
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:43"
---
# fast_collections_hashmap.h

#### Overview

This file defines data structures and functions related to a hash map.

**File to include:** <FASTKit/fast_collections_hashmap.h>

**Library:** libfast_collections.so

**System capability:** SystemCapability.FAST.Core

**Since:** 26.0.0

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

#### Summary

#### Type Definitions

| Name | Description |
| --- | --- |
| typedef void* [FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) | Handle to a hash map. |
| typedef void* [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) | Pointer to a hash map key. |
| typedef void* [FAST_HashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapvalueptr) | Pointer to a hash map value. |
| typedef uint64_t(* [HMS_FAST_Hashmap_HashFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_hashfunc)) (const [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) key) | Custom hash calculation function. |
| typedef int32_t(* [HMS_FAST_Hashmap_KeyEqualFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_keyequalfunc)) (const [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) leftKey, const [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) rightKey) | Custom key comparison function. |
| typedef int32_t(* [HMS_FAST_Hashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_hookfunc)) (const [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) key, [FAST_HashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapvalueptr) value, void* context) | Custom general callback function format. |

#### Functions

| Name | Description |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Hashmap_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_create) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle)* handle, [HMS_FAST_Hashmap_HashFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_hashfunc) hasher, [HMS_FAST_Hashmap_KeyEqualFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_keyequalfunc) equaler) | Creates a hash map instance. |
| void [HMS_FAST_Hashmap_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_destroy) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle) | Destroys a hash map instance. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Hashmap_Insert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_insert) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle, const [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) key, const [FAST_HashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapvalueptr) value, [FAST_HashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapvalueptr)* originValue) | Inserts a given key-value pair into a hash map. If the key already exists, overwrites the existing value with the new value and saves the address of the original value into **originValue**. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Hashmap_Find](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_find) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle, const [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) key, [FAST_HashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapvalueptr)* value) | Retrieves the value associated with the given key and stores the value in **value**. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Hashmap_Erase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_erase) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle, const [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) key, [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr)* originKey, [FAST_HashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapvalueptr)* originValue) | Deletes the input key from the given hash map and saves the addresses of the corresponding key and value into **originKey** and **originValue**, respectively. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Hashmap_TryInsert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_tryinsert) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle, const [FAST_HashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapkeyptr) key, const [FAST_HashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmapvalueptr) value) | Inserts a given key-value pair into a hash map. If the key already exists, no operation is performed. |
| size_t [HMS_FAST_Hashmap_Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_size) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle) | Returns the number of elements in a hash map. |
| void [HMS_FAST_Hashmap_Clear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_clear) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle) | Deletes all elements from a hash map. |
| size_t [HMS_FAST_Hashmap_EraseIf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_eraseif) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle, [HMS_FAST_Hashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_hookfunc) condFunc, void* condCtx, [HMS_FAST_Hashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_hookfunc) freeFunc, void* freeCtx) | Deletes all elements that meet the specified conditions from a hash map and releases the memory in a custom manner. |
| void [HMS_FAST_Hashmap_Traverse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_traverse) ([FAST_HashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_hashmaphandle) handle, [HMS_FAST_Hashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_hookfunc) condFunc, void* condCtx, [HMS_FAST_Hashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_hashmap_hookfunc) workFunc, void* workCtx) | Traverses a hash map and modifies all key-value pairs that meet the specified conditions in a custom manner. |
