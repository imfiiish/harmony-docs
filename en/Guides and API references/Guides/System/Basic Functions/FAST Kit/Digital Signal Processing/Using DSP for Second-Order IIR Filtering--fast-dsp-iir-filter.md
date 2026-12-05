---
title: "Using DSP for Second-Order IIR Filtering"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fast-dsp-iir-filter
fileName: fast-dsp-iir-filter
lang: en
section: "Guides and API references > Guides > System > Basic Functions > FAST Kit > Digital Signal Processing"
updated: "2026-12-02 11:53:13"
---
# Using DSP for Second-Order IIR Filtering

Second-order IIR filters are used for filtering operations in audio and signal processing, such as implementing low-pass, high-pass, or band-pass filtering.

Second-order IIR filters utilize a Direct Form II Transposed structure, supporting multi-channel (e.g., stereo) and cascaded multi-section (e.g., higher-order filters) configurations. They also feature dynamic activation and bypass control, allowing flexible runtime adjustments to the filtering characteristics.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast).

| API | Description |
| --- | --- |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_create) (size_t numChannels, size_t numSections, size_t maxFrames, FAST_Biquadm** filter) | Creates and initializes a multi-channel, multi-section second-order IIR filter bank (single-precision). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm_CreateD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_created) (size_t numChannels, size_t numSections, size_t maxFrames, FAST_BiquadmD** filter) | Creates and initializes a multi-channel, multi-section second-order IIR filter bank (double-precision). |
| void [HMS_FAST_Biquadm_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_destroy) (FAST_Biquadm* filter) | Destroys a second-order filter instance (single-precision). |
| void [HMS_FAST_Biquadm_DestroyD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_destroyd) (FAST_BiquadmD* filter) | Destroys a second-order filter instance (double-precision). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm_SetCoeffSingle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_setcoeffsingle) (FAST_Biquadm* filter, const float* coeff, size_t stride) | Sets all second-order filter coefficients from a single-precision source array (single-precision filter). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm_SetCoeffDouble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_setcoeffdouble) (FAST_Biquadm* filter, const double* coeff, size_t stride) | Sets all second-order filter coefficients from a double-precision source array (single-precision filter). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm_SetCoeffSingleD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_setcoeffsingled) (FAST_BiquadmD* filter, const float* coeff, size_t stride) | Sets all second-order filter coefficients from a single-precision source array (double-precision filter). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm_SetCoeffDoubleD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_setcoeffdoubled) (FAST_BiquadmD* filter, const double* coeff, size_t stride) | Sets all second-order filter coefficients from a double-precision source array (double-precision filter). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm_SetActiveFilters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_setactivefilters) (FAST_Biquadm* filter, const uint8_t* activeMask) | Sets the activation mask for second-order filter sections (single-precision). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm_SetActiveFiltersD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm_setactivefiltersd) (FAST_BiquadmD* filter, const uint8_t* activeMask) | Sets the activation mask for second-order filter sections (double-precision). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_Biquadm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadm) (FAST_Biquadm* filter, const float** input, const size_t strideInput, float** output, const size_t strideOutput, size_t length) | Processes multi-channel audio through a second-order filter bank (single-precision). |
| [FAST_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#fast_errorcode-1) [HMS_FAST_BiquadmD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_biquadmd) (FAST_BiquadmD* filter, const double** input, const size_t strideInput, double** output, const size_t strideOutput, size_t length) | Processes multi-channel audio through a second-order filter bank (double-precision). |

#### Development Procedure

1. Link the related dynamic library in the CMake script.
  ```
  find_library(
      lib_fast_dsp
      NAMES fast_dsp
  )
  target_link_libraries(entry PRIVATE ${lib_fast_dsp})
  ```
2. Include the header file.
  ```
  #include "FASTKit/fast_dsp_common.h"
  ```
3. Call **HMS_FAST_Biquadm_Create** to create a filter instance (single-precision) or call **HMS_FAST_Biquadm_CreateD** to create a filter instance (double-precision).
4. Call **HMS_FAST_Biquadm_SetCoeffSingle** to set the filter coefficient.
5. (Optional) Call **HMS_FAST_Biquadm_SetActiveFilters** to set the activation mask for filter sections.
6. Call **HMS_FAST_Biquadm** to perform filtering.
7. Call **HMS_FAST_Biquadm_Destroy** to destroy the filter instance.

#### Sample Code

#### Single-Channel Filter Example

```
#include <cstdio>
#include <cstdlib>
#include "FASTKit/fast_dsp_common.h"

FAST_ErrorCode single_channel_filter_demo() {
    // Filter parameters: 1 channel, 1 section, and a maximum of 100 frames.
    size_t num_channels = 1;
    size_t num_sections = 1;
    size_t max_frames = 100;

    FAST_Biquadm* filter = nullptr;
    FAST_ErrorCode ret;

    // Create a filter.
    ret = HMS_FAST_Biquadm_Create(num_channels, num_sections, max_frames, &filter);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to create filter: %d\n", ret);
        return ret;
    }

    // Set the filter coefficients (b0, b1, b2, a1, a2).
    // Example coefficients of the low-pass filter.
    float coefficients[] = {
        0.049922035f,  // b0
        0.099844069f,  // b1
        0.049922035f,  // b2
        -1.558153539f, // a1
        0.649003273f   // a2
    };

    ret = HMS_FAST_Biquadm_SetCoeffSingle(filter, coefficients, 1);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to set coefficients: %d\n", ret);
        HMS_FAST_Biquadm_Destroy(filter);
        return ret;
    }

    // Prepare input and output data.
    const size_t num_samples = 10;
    float input[num_samples] = {1.0f, 1.0f, 1.0f, 1.0f, 1.0f,
                                1.0f, 1.0f, 1.0f, 1.0f, 1.0f};
    float output[num_samples];

    const float* input_channels[] = {input};
    float* output_channels[] = {output};

    // Perform filtering.
    ret = HMS_FAST_Biquadm(filter, input_channels, 1, output_channels, 1, num_samples);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to process: %d\n", ret);
        HMS_FAST_Biquadm_Destroy(filter);
        return ret;
    }

    printf("Filtered output:\n");
    for (size_t i = 0; i < num_samples; ++i) {
        printf("  output[%zu] = %f\n", i, output[i]);
    }

    // Destroy the filter.
    HMS_FAST_Biquadm_Destroy(filter);

    return FAST_ERROR_CODE_SUCCESS;
}
```

#### Multi-Channel Filter Example

```
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include "FASTKit/fast_dsp_common.h"

FAST_ErrorCode multi_channel_filter_demo() {
    // Filter parameters: 2 channels (stereo), 2 cascaded sections, and a maximum of 1000 frames.
    size_t num_channels = 2;
    size_t num_sections = 2;
    size_t max_frames = 1000;

    FAST_Biquadm* filter = nullptr;
    FAST_ErrorCode ret;

    // Create a filter.
    ret = HMS_FAST_Biquadm_Create(num_channels, num_sections, max_frames, &filter);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to create filter: %d\n", ret);
        return ret;
    }

    // Set the filter coefficients: 2 sections per channel, arranged in [channel][section] order.
    float coefficients[] = {
        // Section 1 coefficients for channel 0.
        0.049922035f, 0.099844069f, 0.049922035f, -1.558153539f, 0.649003273f,
        // Section 2 coefficients for channel 0.
        0.049922035f, 0.099844069f, 0.049922035f, -1.558153539f, 0.649003273f,
         // Section 1 coefficients for channel 1.
        0.049922035f, 0.099844069f, 0.049922035f, -1.558153539f, 0.649003273f,
        // Section 2 coefficients for channel 1.
        0.049922035f, 0.099844069f, 0.049922035f, -1.558153539f, 0.649003273f
    };

    ret = HMS_FAST_Biquadm_SetCoeffSingle(filter, coefficients, 1);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to set coefficients: %d\n", ret);
        HMS_FAST_Biquadm_Destroy(filter);
        return ret;
    }

    // Prepare input and output data.
    const size_t num_samples = 100;
    float input_left[num_samples];
    float input_right[num_samples];
    float output_left[num_samples];
    float output_right[num_samples];

    // Initialize input data (sine wave).
    for (size_t i = 0; i < num_samples; ++i) {
        input_left[i] = sinf(i * 0.1f);
        input_right[i] = sinf(i * 0.1f + 0.5f);
    }

    const float* input_channels[] = {input_left, input_right};
    float* output_channels[] = {output_left, output_right};

    // Perform filtering.
    ret = HMS_FAST_Biquadm(filter, input_channels, 1, output_channels, 1, num_samples);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to process: %d\n", ret);
        HMS_FAST_Biquadm_Destroy(filter);
        return ret;
    }

    printf("Multi-channel filter processed %zu samples\n", num_samples);

    // Destroy the filter.
    HMS_FAST_Biquadm_Destroy(filter);

    return FAST_ERROR_CODE_SUCCESS;
}
```

#### Dynamic Filter Section Activation Example

```
#include <cstdio>
#include <cstdlib>
#include "FASTKit/fast_dsp_common.h"

FAST_ErrorCode dynamic_filter_activation_demo() {
    // Filter parameters: 1 channel, 3 sections, and a maximum of 100 frames.
    size_t num_channels = 1;
    size_t num_sections = 3;
    size_t max_frames = 100;

    FAST_Biquadm* filter = nullptr;
    FAST_ErrorCode ret;

    // Create a filter.
    ret = HMS_FAST_Biquadm_Create(num_channels, num_sections, max_frames, &filter);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to create filter: %d\n", ret);
        return ret;
    }

    // Set coefficients for the three-section filter.
    float coefficients[] = {
        0.049922035f, 0.099844069f, 0.049922035f, -1.558153539f, 0.649003273f,  // Section 0.
        0.049922035f, 0.099844069f, 0.049922035f, -1.558153539f, 0.649003273f,  // Section 1.
        0.049922035f, 0.099844069f, 0.049922035f, -1.558153539f, 0.649003273f   // Section 2.
    };

    ret = HMS_FAST_Biquadm_SetCoeffSingle(filter, coefficients, 1);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to set coefficients: %d\n", ret);
        HMS_FAST_Biquadm_Destroy(filter);
        return ret;
    }

    // Set the activation mask. Activate only section 0 and section 2, and bypass section 1.
    uint8_t active_mask[] = {1, 0, 1};
    ret = HMS_FAST_Biquadm_SetActiveFilters(filter, active_mask);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to set active filters: %d\n", ret);
        HMS_FAST_Biquadm_Destroy(filter);
        return ret;
    }

    // Prepare input and output data.
    const size_t num_samples = 10;
    float input[num_samples] = {1.0f, 1.0f, 1.0f, 1.0f, 1.0f,
                                1.0f, 1.0f, 1.0f, 1.0f, 1.0f};
    float output[num_samples];

    const float* input_channels[] = {input};
    float* output_channels[] = {output};

    // Perform filtering (passing through section 0 and section 2 only).
    ret = HMS_FAST_Biquadm(filter, input_channels, 1, output_channels, 1, num_samples);
    if (ret != FAST_ERROR_CODE_SUCCESS) {
        printf("Failed to process: %d\n", ret);
        HMS_FAST_Biquadm_Destroy(filter);
        return ret;
    }

    printf("Filtered output with dynamic activation:\n");
    for (size_t i = 0; i < num_samples; ++i) {
        printf("  output[%zu] = %f\n", i, output[i]);
    }

    // Destroy the filter.
    HMS_FAST_Biquadm_Destroy(filter);

    return FAST_ERROR_CODE_SUCCESS;
}
```
