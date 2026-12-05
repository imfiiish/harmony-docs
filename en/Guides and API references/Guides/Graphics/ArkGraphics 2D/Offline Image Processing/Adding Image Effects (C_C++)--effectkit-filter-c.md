---
title: "Adding Image Effects (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/effectkit-filter-c
fileName: effectkit-filter-c
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Offline Image Processing"
updated: "2026-12-02 11:47:08"
---
# Adding Image Effects (C/C++)

#### When to Use

When processing images offline, you can apply various image effects to achieve different visual presentations, such as setting the blur level, adjusting brightness and grayscale, and inverting colors.

Image effects are primarily applied through filters.

#### Available APIs

The common APIs for setting image effects using filters are listed in the following table. For details about their usage and parameters, see [effect_filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-filter-h).

| API | Description |
| --- | --- |
| EffectErrorCode OH_Filter_CreateEffect(OH_PixelmapNative* pixelmap, OH_Filter** filter) | Creates a filter object based on a pixel map object. |
| EffectErrorCode OH_Filter_Blur(OH_Filter* filter, float radius) | Creates a blur effect and adds it to the filter. |
| EffectErrorCode OH_Filter_Brighten(OH_Filter* filter, float brightness) | Creates a brighten effect and adds it to the filter. |
| EffectErrorCode OH_Filter_GrayScale(OH_Filter* filter) | Creates a grayscale effect and adds it to the filter. |
| EffectErrorCode OH_Filter_Invert(OH_Filter* filter) | Creates an invert effect and adds it to the filter. |
| EffectErrorCode OH_Filter_GetEffectPixelMap(OH_Filter* filter, OH_PixelmapNative** pixelmap) | Obtains the pixel map object generated after filter processing. |
| EffectErrorCode OH_Filter_Release(OH_Filter* filter) | Releases the filter object. |

#### How to Develop

1. Add the following link libraries to **src/main/cpp/CMakeLists.txt** in the native project.
  ```
  target_link_libraries(entry PUBLIC libnative_drawing.so)
  target_link_libraries(entry PUBLIC libhilog_ndk.z.so)
  target_link_libraries(entry PUBLIC libnative_effect.so)
  target_link_libraries(entry PUBLIC libpixelmap.so)
  ```
2. Include the required header files.
  ```
  #include "multimedia/image_framework/image/pixelmap_native.h"
  #include "native_effect/effect_filter.h"
  ```
3. Create an **OH_PixelmapNative** pixel map object.
  Creating a filter requires a pixel map object (**OH_PixelmapNative**) defined by the image framework. You can create a custom pixel map using **OH_PixelmapNative_CreatePixelmap()**, or import a pixel map from an external source using **OH_PixelmapNative_ConvertPixelmapNativeFromNapi()**.
  This section uses **OH_PixelmapNative_CreatePixelmap()** as an example to create an **OH_PixelmapNative** object. This function accepts four parameters: the first parameter is the buffer of image pixel data, used to initialize the pixels of the pixel map; the second parameter is the buffer length; the third parameter is the pixel map format (including width, height, color type, alpha type, etc.); and the fourth parameter is the **OH_PixelmapNative** object, which serves as an output parameter.
  ```
  // The image width and height are 600 * 400 respectively.
  uint32_t width = 600;
  uint32_t height = 400;
  const uint16_t RGBA_MIN = 0x00;
  const uint16_t RGBA_MAX = 0xFF;
  const uint16_t RGBA_SIZE = 4;
  // Byte length. Each pixel in RGBA_8888 occupies 4 bytes.
  size_t bufferSize = width * height * RGBA_SIZE;
  uint8_t *pixels = new uint8_t[bufferSize];
  for (uint32_t i = 0; i < width * height; ++i) {
       // Iterate over and edit each pixel to form alternating red, green, and blue stripes.
       uint32_t n = i / 20 % 3;
       pixels[i * RGBA_SIZE] = RGBA_MIN; // Red channel.
       pixels[i * RGBA_SIZE + 1] = RGBA_MIN; // +1 indicates the green channel.
       pixels[i * RGBA_SIZE + 2] = RGBA_MIN; // +2 indicates the blue channel.
       pixels[i * RGBA_SIZE + 3] = RGBA_MAX; // +3 indicates the opacity channel.
       if (n == 0) {
           pixels[i * RGBA_SIZE] = RGBA_MAX; // Assigns the red channel, making the color appear red.
       } else if (n == 1) {
           pixels[i * RGBA_SIZE + 1] = RGBA_MAX; // +1 assigns the green channel; other channels are 0, producing green.
       } else {
           pixels[i * RGBA_SIZE + 2] = RGBA_MAX; // +2 assigns the blue channel; other channels are 0, producing blue.
       }
  }
  // Set the pixel map format (width, height, color type, alpha type).
  OH_Pixelmap_InitializationOptions *createOps = nullptr;
  OH_PixelmapInitializationOptions_Create(&createOps);
  OH_PixelmapInitializationOptions_SetWidth(createOps, width);
  OH_PixelmapInitializationOptions_SetHeight(createOps, height);
  OH_PixelmapInitializationOptions_SetPixelFormat(createOps, PIXEL_FORMAT_RGBA_8888);
  OH_PixelmapInitializationOptions_SetAlphaType(createOps, PIXELMAP_ALPHA_TYPE_UNKNOWN);
  // Create the OH_PixelmapNative object.
  OH_PixelmapNative *pixelMapNative = nullptr;
  OH_PixelmapNative_CreatePixelmap(pixels, bufferSize, createOps, &pixelMapNative);
  // The pixel data has been copied to the pixel map. Release the pixel data buffer after the creation is complete.
  delete[] pixels;
  // Release the initialization options object.
  OH_PixelmapInitializationOptions_Release(createOps);
  ```
4. Based on the **OH_PixelmapNative** object generated above, create an **OH_Filter** object using the **OH_Filter_CreateEffect()** API.
  ```
  OH_Filter *filter = nullptr;
  EffectErrorCode errCodeCreate = OH_Filter_CreateEffect(pixelMapNative, &filter);
  ```
5. Add different image effects to the filter as needed.
  - You can use the **OH_Filter_Blur()** API to add a blur effect to the filter.
    ```
    float radius = 20.0; // Blur radius.
    EffectErrorCode errCodeEffect = OH_Filter_Blur(filter, radius);
    ```
  - You can use the **OH_Filter_Brighten()** API to add a brightening effect to the filter.
    ```
    float brightness = 0.5; // Brightness level (0 to 1).
    EffectErrorCode errCodeEffect = OH_Filter_Brighten(filter, brightness);
    ```
  - You can use the **OH_Filter_GrayScale()** API to add a grayscale effect to the filter.
    ```
    EffectErrorCode errCodeEffect = OH_Filter_GrayScale(filter);
    ```
  - You can use the **OH_Filter_Invert()** API to add an invert effect to the filter.
    ```
    EffectErrorCode errCodeEffect = OH_Filter_Invert(filter);
    ```
6. Obtain the **OH_PixelmapNative** object processed by the filter.
  ```
  OH_PixelmapNative* filterResult = nullptr;
  EffectErrorCode errCodeResult = OH_Filter_GetEffectPixelMap(filter, &filterResult);
  ```
7. When the image effect generated by the filter is no longer needed, release the **OH_Filter** object in a timely manner using **OH_Filter_Release()**. Similarly, when the original pixelmap and the pixel map generated after filter processing are no longer needed, release them in a timely manner using **OH_PixelmapNative_Release()**.
  ```
  EffectErrorCode errCodeRelease = OH_Filter_Release(filter);
  // Release the pixel map object generated after filter processing.
  OH_PixelmapNative_Release(filterResult);
  // Release the original pixel map object.
  OH_PixelmapNative_Release(pixelMapNative);
  ```
  The following table lists the rendering effects.
  | Image Processing | Rendering Effect |
  | --- | --- |
  | Original image | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/TNLwXqbpTYqSKW0u-cH1xQ/en-us_image_0000002800110208.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7F7AB4695F3A3190D8DDA6C19FA32CAF9852C0E5206C8E7064C7F0005388AEB) |
  | With blur effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/AKhsVz4IQ8uXt0_1YMXnvA/en-us_image_0000002828550103.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EF126F82C0EA04FEAF29FA34E11AF219785815A7E992DB020D65D02DCDD6092) |
  | With brightening effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/WE_0XJDmT76gBExY26FVTA/en-us_image_0000002828670031.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9B5FFBA0742B853E95AF77888D92C49F2941A33A7F16195F6955F5C28527526) |
  | With grayscale effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/eqqEegQPReuYrfP7G3wxbg/en-us_image_0000002800270144.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=422E0F9409FA04EE13D77D4128215E7A82472FF9ED015020E8D0636D686F6486) |
  | With invert effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/LsCtw7kqR7SBwxDUpYb-OQ/en-us_image_0000002800110210.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD50DE61B31B41713A8D5A1F1B23F2B4A8EA56CAC587730C28F366893FCA7038) |
