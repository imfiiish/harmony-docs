---
title: "Using ConcurrentHashMap to Query and Maintain Key-Value Information in a Multithreaded Environment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fast-ads-concurrent-hashmap
fileName: fast-ads-concurrent-hashmap
lang: en
section: "Guides and API references > Guides > System > Basic Functions > FAST Kit > Advanced Data Structures"
updated: "2026-12-02 11:53:07"
---
# Using ConcurrentHashMap to Query and Maintain Key-Value Information in a Multithreaded Environment

ConcurrentHashMap provided by FAST Kit is specifically designed for key-value data management in high-concurrency scenarios. It is primarily designed for secure storage, fast access, and efficient updates in a multithreaded environment. It is suitable for create, read, update, and delete (CRUD) operations that require high concurrent throughput and data consistency. Typical scenarios include single-point insertion, deletion, query, and concurrent modifications.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast).

| API | Description |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_ConcurrentHashmap_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_create) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle, [HMS_FAST_ConcurrentHashmap_HashFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_hashfunc) hasher, [HMS_FAST_ConcurrentHashmap_KeyEqualFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_keyequalfunc) equaler, float maxLoadFac, size_t numShards) | Creates a ConcurrentHashMap with the given configuration. |
| void [HMS_FAST_ConcurrentHashmap_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_destroy) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle) | Destroys a specified ConcurrentHashMap. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_ConcurrentHashmap_Insert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_insert) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle, const [FAST_ConcurrentHashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapkeyptr) key, const [FAST_ConcurrentHashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapvalueptr) value, [FAST_ConcurrentHashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapvalueptr)* originValue) | Inserts a given key-value pair into a ConcurrentHashMap. If the key already exists, the existing value is overwritten with **value**, and the address of the original value is stored in **originValue**. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_ConcurrentHashmap_Find](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_find) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle, const [FAST_ConcurrentHashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapkeyptr) key, [FAST_ConcurrentHashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapvalueptr)* value) | Searches for the input key in a given ConcurrentHashMap and saves the corresponding value into **value**. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_ConcurrentHashmap_Erase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_erase) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle, const [FAST_ConcurrentHashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapkeyptr) key, [FAST_ConcurrentHashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapkeyptr)* originKey, [FAST_ConcurrentHashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapvalueptr)* originValue) | Deletes the input key from the given HashMap and saves the addresses corresponding to the key and value into **originKey** and **originValue**, respectively. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_ConcurrentHashmap_TryInsert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_tryinsert) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle, const [FAST_ConcurrentHashmapKeyPtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapkeyptr) key, const [FAST_ConcurrentHashmapValuePtr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmapvalueptr) value) | Inserts a given key-value pair into a ConcurrentHashMap. If the key already exists, no operation is performed. |
| size_t [HMS_FAST_ConcurrentHashmap_Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_size) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle) | Returns the number of elements in a given HashMap. |
| void [HMS_FAST_ConcurrentHashmap_Clear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_clear) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle) | Clears all elements maintained in a given HashMap. |
| size_t [HMS_FAST_ConcurrentHashmap_EraseIf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_eraseif) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle, [HMS_FAST_ConcurrentHashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_hookfunc) condFunc, void* condCtx, [HMS_FAST_ConcurrentHashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_hookfunc) freeFunc, void* freeCtx) | Deletes all elements that meet the developer-defined conditions from the HashMap and releases the memory in the developer-defined manner. |
| void [HMS_FAST_ConcurrentHashmap_Traverse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_traverse) ([FAST_ConcurrentHashmapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_concurrenthashmaphandle)* handle, [HMS_FAST_ConcurrentHashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_hookfunc) condFunc, void* condCtx, [HMS_FAST_ConcurrentHashmap_HookFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_concurrenthashmap_hookfunc) workFunc, void* workCtx) | Traverses the HashMap and modifies all key-value pairs that meet the developer-defined conditions in the developer-defined manner. |

#### Development Procedure

1. Link the related dynamic library in the CMake script.
  ```
   find_library(
       lib_fast_ads
       NAMES fast_ads
   )
  target_link_libraries(entry PRIVATE ${lib_fast_ads})
  ```
2. Call related APIs to manage key-value information.
  ```
  #include "FASTKit/fast_ads_concurrent_hashmap.h"
  
  // Define how to calculate hash values and compare keys.
  uint64_t custom_hash_int(const FAST_ConcurrentHashmapKeyPtr key) {
      static std::hash<int> hasher;
      int* intKey = (int*)key;
      return hasher(*intKey);
  }
  
  int32_t custom_equal_int(const FAST_ConcurrentHashmapKeyPtr key1, const FAST_ConcurrentHashmapKeyPtr key2) {
      int* intKey1 = (int*)key1;
      int* intKey2 = (int*)key2;
      return (*intKey1) == (*intKey2);
  }
  
  // Customize the deletion condition.
  int32_t custom_erase_cond(FAST_ConcurrentHashmapKeyPtr key, FAST_ConcurrentHashmapValuePtr val, void* context) {
      return 1;
  }
  
  // Free the memory held by the key and value pointers.
  int32_t custom_free(FAST_ConcurrentHashmapKeyPtr key, FAST_ConcurrentHashmapValuePtr val, void* context) {
      int* intKey = (int*)key;
      int* intVal = (int*)val;
      delete intKey;
      delete intVal;
      return 0;
  }
  
  // Customize the modification condition. You can also pass nullptr to modify all elements.
  int32_t custom_modify_cond(FAST_ConcurrentHashmapKeyPtr key, FAST_ConcurrentHashmapValuePtr val, void* context) {
      return 1;
  }
  
  int32_t custom_work(FAST_ConcurrentHashmapKeyPtr key, FAST_ConcurrentHashmapValuePtr val, void* context) {
      int* intVal = (int*)val;
      int* intCtx = (int*)context;
      *intVal += (*intCtx);
      return 1;
  }
  
  static napi_value RunConcurrentHashmap(napi_env env, napi_callback_info info)
  {
      // Create a ConcurrentHashMap with proper configurations. The typical values of the load factor (loadfac) and the number of segments (numShards) are 0.8 and 64, respectively.
      // The load factor mainly affects operations within each segment. A larger load factor usually results in lower memory consumption but higher operational overhead.
      // The number of segments mainly affects the ConcurrentHashMap as a whole. A larger number of segments generally means better concurrency performance but greater memory consumption.
      FAST_ConcurrentHashmapHandle handle;
      HMS_FAST_ConcurrentHashmap_HashFunc hasher = &custom_hash_int;
      HMS_FAST_ConcurrentHashmap_KeyEqualFunc equaler = &custom_equal_int;
      float loadfac = 0.8;
      size_t numShards = 64;
      int ret = HMS_FAST_ConcurrentHashmap_Create(&handle, hasher, equaler, loadfac, numShards);
  
      // Initialize an empty HashMap and insert elements into it.
      const int size = 10;
      int keys[size] = {1,2,3,4,5,6,7,8,9,10};
      int vals[size] = {1,2,3,4,5,6,7,8,9,10};
      for (int i = 0; i < size; ++i) {
          ret = HMS_FAST_ConcurrentHashmap_Insert(
              handle,
              (FAST_ConcurrentHashmapKeyPtr)&(keys[i]),
              (FAST_ConcurrentHashmapValuePtr)&(vals[i]),
              nullptr
          );
      } // After the insertion, the HashMap should contain {1: 1, 2: 2, ..., 10: 10}.
      
      // Use insert to overwrite the existing key. If tryInsert is used, the existing key will not be overwritten.
      int key2 = 1;
      int val2 = 2;
      int* originVal0;
      ret = HMS_FAST_ConcurrentHashmap_Insert(
          handle,
          (FAST_ConcurrentHashmapKeyPtr)&key2,
          (FAST_ConcurrentHashmapValuePtr)&val2,
          (FAST_ConcurrentHashmapValuePtr*)&originVal0
      ); // {1: 2, ...}, and originVal0 == &vals[0]
  
      // Use the key to search for the corresponding value and save the result in the input pointer. When using this API, you need to verify the return value ret.
      // If the value of ret is not FAST_ERROR_CODE_SUCCESS, the value obtained by res is invalid.
      int targetKey = 1;
      int* res;
      ret = HMS_FAST_ConcurrentHashmap_Find(
          handle,
          (FAST_ConcurrentHashmapKeyPtr)&targetKey,
          (FAST_ConcurrentHashmapValuePtr*)&res
      ); // (*res) == 2
  
      // Remove the key-value pair associated with the key from the ConcurrentHashMap and retrieve the associated memory addresses.
      // You can use originKey/Val to obtain the address of the pre-inserted element for memory management. You can also use nullptr as the input parameter.
      int* originKey1;
      int* originVal1;
      int deleteKey = 1;
      ret = HMS_FAST_ConcurrentHashmap_Erase(
          handle,
          (FAST_ConcurrentHashmapKeyPtr)&deleteKey,
          (FAST_ConcurrentHashmapKeyPtr*)&originKey1,
          (FAST_ConcurrentHashmapValuePtr*)&originVal1
      ); // originKey1 == &keys[0] && originVal1 == &val2
  
      // Query the number of elements in the ConcurrentHashMap.
      size_t curSize = HMS_FAST_ConcurrentHashmap_Size(handle); // curSize == 9
  
      // Clear all elements in the ConcurrentHashMap.
      HMS_FAST_ConcurrentHashmap_Clear(handle);
      curSize = HMS_FAST_ConcurrentHashmap_Size(handle); // curSize == 0
  
      for (int i = 0; i < 6; i++) {
          int* key = new int{i};
          int* val = new int{i};
          ret = HMS_FAST_ConcurrentHashmap_Insert(
              handle,
              (FAST_ConcurrentHashmapKeyPtr)key,
              (FAST_ConcurrentHashmapValuePtr)val,
              nullptr
          );
      } // {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5}
  
      // Use the Traverse API to perform the custom_work operation on the elements that meet the custom_modify_cond condition.
      int context = 10;
      HMS_FAST_ConcurrentHashmap_Traverse(
          handle,
          (HMS_FAST_ConcurrentHashmap_HookFunc)&custom_modify_cond,
          nullptr,
          (HMS_FAST_ConcurrentHashmap_HookFunc)&custom_work,
          (void*)&context
      ); // {0: 10, 1: 11, 2: 12, 3: 13, 4: 14, 5: 15}
  
      // Use the EraseIf API to delete all key-value pairs that meet the custom_erase_cond condition and use custom_free to clear the corresponding memory.
      ret = HMS_FAST_ConcurrentHashmap_EraseIf(
          handle,
          (HMS_FAST_ConcurrentHashmap_HookFunc)&custom_erase_cond,
          nullptr,
          (HMS_FAST_ConcurrentHashmap_HookFunc)&custom_free,
          nullptr
      ); // size == 0 && ret == 6
  
      // Destroy the ConcurrentHashMap.
      HMS_FAST_ConcurrentHashmap_Destroy(handle);
      return 0;
  }
  ```
