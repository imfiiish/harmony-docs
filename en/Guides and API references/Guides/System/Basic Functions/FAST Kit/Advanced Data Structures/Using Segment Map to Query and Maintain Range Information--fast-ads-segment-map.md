---
title: "Using Segment Map to Query and Maintain Range Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fast-ads-segment-map
fileName: fast-ads-segment-map
lang: en
section: "Guides and API references > Guides > System > Basic Functions > FAST Kit > Advanced Data Structures"
updated: "2026-12-02 11:52:59"
---
# Using Segment Map to Query and Maintain Range Information

FAST Kit provides the Segment Map to query and maintain range information, implementing efficient range queries and updates for data sequences. As a data structure designed for efficient management of range information, the Segment Map is well suited for scenarios requiring frequent statistical analysis or modifications over specific data segments. Its typical operations include point updates, range updates, and range queries.

While there are multiple ways to implement Segment Maps, the most common method uses a binary tree, frequently referred to as a Segment Tree. Compared with directly traversing ranges, a Segment Map reduces the time complexity of many range operations from ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/PQvSmOEETjmW3MuKBcjBgA/en-us_image_0000002828549783.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF6E99B3356D2E73604F2C13DCE81E526784295930F0A3699AB13C85A852E40C) to ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/Seh-h4f3SwOdPNEf72QKfw/en-us_image_0000002828669711.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=F101961561BDE0ECB88BF283731EDCA6E5EC84E5B9BB092765FFFFF3E0552487). It provides significant advantages when processing large-scale data and serves as a data structure foundation for building high-performance, responsive apps.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast).

| API | Description |
| --- | --- |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_CreateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_createconfig) ([FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) **config) | Creates the opaque configuration of a Segment Map. |
| FAST_EXPORT void [HMS_FAST_SegmentMap_DestroyConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_destroyconfig) ([FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) *config) | Destroys the opaque configuration of a Segment Map. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_SetQueryType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_setquerytype) ([FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) *config, [FAST_SegmentMapQueryType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapquerytype-1) type) | Sets the query type in the opaque configuration of a Segment Map. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_SetUpdateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_setupdatetype) ([FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) *config, [FAST_SegmentMapUpdateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapupdatetype-1) type) | Sets the update type in the opaque configuration of a Segment Map. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_create) ([FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) *handle, size_t size, const int32_t *array, [FAST_SegmentMapConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmapconfig) *config) | Creates a Segment Map. |
| FAST_EXPORT void [HMS_FAST_SegmentMap_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_destroy) ([FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) handle) | Destroys a Segment Map instance and deallocates memory. Calling this function again after destruction is considered undefined behavior. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_Update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_update) ([FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) handle, size_t left, size_t right, int32_t value) | Performs a range update (value assignment, addition, or subtraction) on a Segment Map based on the configuration. |
| FAST_EXPORT [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_SegmentMap_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_segmentmap_query) ([FAST_SegmentMapHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_segmentmaphandle) handle, size_t left, size_t right, int32_t *result) | Performs a range query on a Segment Map to return statistics like the maximum, minimum, or sum based on the configuration. |

#### Development Procedure

1. Link the related dynamic library in the CMake script.
  ```
  find_library(
      lib_fast_ads
      NAMES fast_ads
  )
  target_link_libraries(entry PRIVATE ${lib_fast_ads})
  ```
2. Call **HMS_FAST_SegmentMap_CreateConfig** to generate a Segment Map configuration instance (**FAST_SegmentMapConfig**).
3. Call **HMS_FAST_SegmentMap_SetQueryType** to set the query type.
4. Call **HMS_FAST_SegmentMap_SetUpdateType** to set the update type.
5. Call **HMS_FAST_SegmentMap_Create** to generate a Segment Map instance (**FAST_SegmentMapHandle**). After the instance is generated, the query and update types cannot be changed.
6. Call **HMS_FAST_SegmentMap_Query** to perform efficient range queries.
7. Call **HMS_FAST_SegmentMap_Update** to perform efficient range updates.
8. Call **HMS_FAST_SegmentMap_Destroy** to destroy the Segment Map instance.
9. Call **HMS_FAST_SegmentMap_DestroyConfig** to destroy the Segment Map configuration instance.

```
#include <cassert>
#include <iostream>
#include "FASTKit/fast_ads_segment_map.h"

FAST_ErrorCode demoSegmentMapSumSet()
{
    FAST_SegmentMapConfig *config = nullptr;
    FAST_SegmentMapHandle handle = nullptr;
    int32_t *array = nullptr;
    FAST_ErrorCode ret;

    ret = HMS_FAST_SegmentMap_CreateConfig(&config);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        return ret;
    }

    do {
        // Initialize the configuration.
        ret = HMS_FAST_SegmentMap_SetQueryType(config, FAST_SEGMENTMAP_QUERY_TYPE_SUM);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }

        ret = HMS_FAST_SegmentMap_SetUpdateType(config, FAST_SEGMENTMAP_UPDATE_TYPE_SET);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }

        // Initialize the array.
        size_t size = 10;
        array = new int32_t[size];
        for (size_t i = 0; i < size; ++i) {
            array[i] = i + 1;
        }
        // array = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

        // Create a Segment Map instance.
        ret = HMS_FAST_SegmentMap_Create(&handle, size, array, config);
        // The initial Segment Map is {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}.
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }

        int32_t result;

        // First query: Query the sum of the range [0, 5).
        ret = HMS_FAST_SegmentMap_Query(handle, 0, 5, &result);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        assert(result == 15);  // 1 + 2 + 3 + 4 + 5 = 15

        // First update: Set each element in the range [3, 7) to -1.
        ret = HMS_FAST_SegmentMap_Update(handle, 3, 7, -1);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        // The Segment Map is updated to {1, 2, 3, -1, -1, -1, -1, 8, 9, 10}.

        // Second query: Query the sum of the range [0, 5).
        ret = HMS_FAST_SegmentMap_Query(handle, 0, 5, &result);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        assert(result == 4);  // 1 + 2 + 3 - 1 - 1 = 4

        // Second update: Set each element in the range [5, 9) to 2.
        ret = HMS_FAST_SegmentMap_Update(handle, 5, 9, 2);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        // The Segment Map is updated to {1, 2, 3, -1, -1, 2, 2, 2, 2, 10}.

        // Third query: Query the sum of the range [0, 10).
        ret = HMS_FAST_SegmentMap_Query(handle, 0, 10, &result);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        assert(result == 22);  // 1 + 2 + 3 -1 -1 + 2 + 2 + 2 + 2 + 10 = 22

        // Third update: Set each element in the range [0, 3) to 0.
        ret = HMS_FAST_SegmentMap_Update(handle, 0, 3, 0);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        // The Segment Map is updated to {0, 0, 0, -1, -1, 2, 2, 2, 2, 10}.

        // Fourth query: Query the sum of the range [3, 7).
        ret = HMS_FAST_SegmentMap_Query(handle, 3, 7, &result);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        assert(result == 2);  // -1 -1 + 2 + 2 = 2

        // Fourth update: Set each element in the range [7, 10) to 5.
        ret = HMS_FAST_SegmentMap_Update(handle, 7, 10, 5);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        // The Segment Map is updated to {0, 0, 0, -1, -1, 2, 2, 5, 5, 5}.

        // Fifth query: Query the sum of the range [0, 10).
        ret = HMS_FAST_SegmentMap_Query(handle, 0, 10, &result);
        if (ret != FAST_ERROR_CODE_SUCCESS) {
            break;
        }
        assert(result == 17);  // 0 + 0 + 0 -1 -1 + 2 + 2 + 5 + 5 + 5 = 17
    } while (0);

    // Destroy the Segment Map instance.
    HMS_FAST_SegmentMap_Destroy(handle);

    // Destroy the configuration.
    HMS_FAST_SegmentMap_DestroyConfig(config);

    // Release the array.
    if (array) {
        delete[] array;
    }

    return ret;
}
```
