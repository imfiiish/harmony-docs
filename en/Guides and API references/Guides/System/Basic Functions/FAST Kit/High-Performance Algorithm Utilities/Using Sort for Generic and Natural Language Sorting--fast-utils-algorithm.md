---
title: "Using Sort for Generic and Natural Language Sorting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fast-utils-algorithm
fileName: fast-utils-algorithm
lang: en
section: "Guides and API references > Guides > System > Basic Functions > FAST Kit > High-Performance Algorithm Utilities"
updated: "2026-12-02 11:52:59"
---
# Using Sort for Generic and Natural Language Sorting

Starting from API version 26.0.0, FAST Kit provides the algorithm library for sorting generic data types. It supports full sorting, partial sorting, and natural language string sorting for any data type.

The algorithm library provides the following capabilities:

- **Generic sorting (HMS_FAST_Algo_Sort)**: fully sorts an array of any data type, leveraging a custom user-defined comparison function for flexible sorting logic.
- **Partial sorting (HMS_FAST_Algo_PartialSortAt)**: performs in-place partial sorting on an array so that the specified range [offset, offset + count) contains the exact elements that would occupy those positions when sorted. Ideal for scenarios such as Top-K selection.
- **Natural language sorting (HMS_FAST_Algo_NaturalSort)**: sorts an array of UTF-8 encoded C-strings using natural alphanumeric ordering, correctly handling numeric sequences (for example, file1, file2, file10 instead of file1, file10, file2).
- **Natural language partial sorting (HMS_FAST_Algo_NaturalPartialSortAt)**: combines natural language sorting with partial sorting to efficiently retrieve a specified range from a sorted string array.

#### Use Cases

The algorithm library is applicable to the following scenarios:

- **Generic sorting**:
  - Data preprocessing: sorts basic data types such as integers and floating-point numbers, preparing for subsequent operations such as binary search.
  - Sorting of custom types: sorts complex types such as structures and object pointers by specific fields using a custom comparison function.
  - Large-scale data sorting: sorts tens of thousands of data records and provides stable sorting performance.
- **Partial sorting**:
  - Top-K selection: quickly retrieves the top K maximum or minimum elements from an array without needing a full sort.
  - Median finding: locates the median element using partial sorting.
  - Quantile calculation: retrieves data values at specific percentiles.
- **Natural language sorting**:
  - File list sorting: sorts file names in natural order (for example, file1.txt, file2.txt, and file10.txt).
  - Version management: correctly sorts version strings (for example, v1.0, v1.10, and v2.0).
  - Numbered resource sorting: sorts resource names like img1, img2, img10 in a user-friendly manner.
  - Multilingual text sorting: supports natural sorting for UTF-8 encoded multilingual text.

#### Basic Concepts

**SortData (sort data descriptor)**: describes the structure of the data to be sorted. It contains three fields: element size (**sizeOf**), array length (**length**), and data pointer (**data**), enabling support for sorting arbitrary data types.

**Comparator (comparison function)**: a developer-provided comparison callback function. It takes pointers to two elements and returns a negative number if the first element is less than the second, zero if they are equal, or a positive number if the first element is greater than the second.

**Natural Sort (natural language sorting)**: an intelligent string sorting method that treats numeric sequences within strings as single numeric values rather than comparing characters individually, producing results that align with human intuition.

**Partial Sort (partial sorting)**: Only ensures that the elements in the specified range are in the correct positions after sorting. The elements outside the range only meet the size relationship with the elements in the range, and are not completely sorted.

#### Constraints

#### Supported Data Types

- Generic sorting: supports any data type, including basic types (such as int and double), structures, and pointers.
- Natural language sorting: supports only the char* string array, and the element size must be equal to sizeof(char*).

#### Memory Requirements

- The sorting operation will exchange elements internally, and therefore requires writable memory.
- Partial sorting modifies the original array, so the provided array pointer must be valid and writable.

#### Comparison Function Requirements

- The comparator must implement strict weak ordering.
- The comparator must not modify the input elements.
- The comparator must be deterministic, always returning the same result for the same inputs.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast).

| API | Description |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Algo_Sort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_algo_sort) ([HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortdata) *data, [HMS_FAST_Sort_CompFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sort_compfunc) comp) | Fully sorts an array of arbitrary type using a user-provided comparison function. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Algo_PartialSortAt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_algo_partialsortat) ([HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortdata) *data, size_t offset, size_t count, [HMS_FAST_Sort_CompFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sort_compfunc) comp) | Performs an in-place partial sort on an array, making the specified range correspond to a sorted segment. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Algo_NaturalSort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_algo_naturalsort) ([HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortdata) *data, int32_t ascend) | Sorts an array of UTF-8 strings using natural language rules. |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Algo_NaturalPartialSortAt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_algo_naturalpartialsortat) ([HMS_FAST_SortData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_sortdata) *data, size_t offset, size_t count, int32_t ascend) | Partially sorts an array of UTF-8 strings using natural language rules, making the specified range correspond to a sorted segment. |

#### Development Procedure

#### Generic Sorting

1. Link the related dynamic library in the CMake script.
  ```
  find_library(
      lib_fast_utils
      NAMES fast_utils
  )
  target_link_libraries(entry PRIVATE ${lib_fast_utils})
  ```
2. Define the comparison function.
3. Construct the **HMS_FAST_SortData** structure.
4. Call **HMS_FAST_Algo_Sort** to perform sorting.
5. Check the return value to determine whether the sorting is successful.
  ```
  #include "FASTKit/fast_utils_algorithm.h"
  #include <cstdio>
  #include <cstdlib>
  
  // Define the integer comparison function.
  static int compareInt(HMS_FAST_SortElementConstPtr first, HMS_FAST_SortElementConstPtr second) {
      int a = *static_cast<const int*>(first);
      int b = *static_cast<const int*>(second);
      if (a < b) return -1;
      if (a > b) return 1;
      return 0;
  }
  
  int main() {
      int arr[] = {5, 2, 8, 1, 9, 3, 7, 4, 6, 0};
      size_t length = sizeof(arr) / sizeof(arr[0]);
      
      HMS_FAST_SortData data = {sizeof(int), length, arr};
      
      FAST_ErrorCode ret = HMS_FAST_Algo_Sort(&data, compareInt);
      if (ret != FAST_ERROR_CODE_SUCCESS) {
          printf("Sorting failed with error code: %d\n", ret);
          return -1;
      }
      
      // After sorting: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
      for (size_t i = 0; i < length; i++) {
          printf("%d ", arr[i]);
      }
      printf("\n");
      
      return 0;
  }
  ```

#### Partial Sorting

1. Define the comparison function (same as that for generic sorting).
2. Construct the **HMS_FAST_SortData** structure.
3. Specify the sorting range parameters (**offset** and **count**).
4. Call **HMS_FAST_Algo_PartialSortAt** to perform partial sorting.
5. Check the return value to determine whether the sorting is successful.
  ```
  #include "FASTKit/fast_utils_algorithm.h"
  #include <cstdio>
  
  static int compareInt(HMS_FAST_SortElementConstPtr first, HMS_FAST_SortElementConstPtr second) {
      int a = *static_cast<const int*>(first);
      int b = *static_cast<const int*>(second);
      if (a < b) return -1;
      if (a > b) return 1;
      return 0;
  }
  
  int main() {
      int arr[] = {9, 4, 7, 1, 3, 8, 5, 6, 2, 0};
      size_t length = sizeof(arr) / sizeof(arr[0]);
      
      HMS_FAST_SortData data = {sizeof(int), length, arr};
      
      // Obtain three elements starting from arr[2].
      FAST_ErrorCode ret = HMS_FAST_Algo_PartialSortAt(&data, 2, 3, compareInt);
      if (ret != FAST_ERROR_CODE_SUCCESS) {
          printf("Partial sort failed with error code: %d\n", ret);
          return -1;
      }
      
      // The three elements in the window are 2, 3, and 4 (sorted).
      printf("Element 2~4: %d, %d, %d\n", arr[2], arr[3], arr[4]);
      
      return 0;
  }
  ```

#### Natural Language Sorting

1. Construct the **HMS_FAST_SortData** structure. (Note that **sizeOf** must be sizeof(char)*.)
2. Specify the sorting direction. (**ascend**: non-zero value indicates ascending order, and **zero** indicates descending order.)
3. Call **HMS_FAST_Algo_NaturalSort** to perform natural language sorting.
4. Check the return value to determine whether the sorting is successful.
  ```
  #include "FASTKit/fast_utils_algorithm.h"
  #include <cstdio>
  
  int main() {
      const char* arr[] = {"file10.txt", "file2.txt", "file1.txt", "file20.txt", "file3.txt"};
      size_t length = sizeof(arr) / sizeof(arr[0]);
      
      HMS_FAST_SortData data = {sizeof(char*), length, const_cast<char**>(arr)};
      
      // Sort in ascending order.
      FAST_ErrorCode ret = HMS_FAST_Algo_NaturalSort(&data, 1);
      if (ret != FAST_ERROR_CODE_SUCCESS) {
          printf("Natural sort failed with error code: %d\n", ret);
          return -1;
      }
      
      // After sorting: file1.txt, file2.txt, file3.txt, file10.txt, file20.txt
      for (size_t i = 0; i < length; i++) {
          printf("%s\n", arr[i]);
      }
      
      return 0;
  }
  ```
