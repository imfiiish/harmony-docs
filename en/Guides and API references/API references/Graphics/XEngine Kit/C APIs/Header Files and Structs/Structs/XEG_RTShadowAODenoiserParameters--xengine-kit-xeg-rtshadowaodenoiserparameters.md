---
title: "XEG_RTShadowAODenoiserParameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowaodenoiserparameters
fileName: xengine-kit-xeg-rtshadowaodenoiserparameters
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_RTShadowAODenoiserParameters

#### Overview

Denoising parameters for the Ray-Traced Shadow and Ambient Occlusion algorithms.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rt_visible_mask.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-visible-mask-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float [temporalBlendFactor](#temporalblendfactor) = 0.075f | Weighting coefficient for mixing the current frame and historical frames during time-domain filtering. After the consistency check is passed, more information about the current frame is used if the weighting value is greater. The value of this parameter is within the [0.01, 1.0] range. The default value is **0.075**. |
| float [positionConstantDistance](#positionconstantdistance) = 1.0f | Threshold for consistency check based on the world space distance in time-domain filtering. The value must be greater than or equal to **0**. If a negative value is passed, the value will be set to **0**. The default value is **1.0**. |
| uint32_t [spatialDenoiseTimes](#spatialdenoisetimes) = 2 | Number of times that the spatial filter is executed. A larger number results in less shadow and ambient occlusion noise, but the noise reduction effect may be weaker. The value of this parameter is within the [0, 5] range. The default value is **2**. |
| float [ghostingAlpha](#ghostingalpha) = 0.0f | Ghosting issues introduced by controlling moving objects during time-domain filtering. If the value is set to **0**, the ghosting issues caused by moving objects are not resolved. A larger value results in better ghosting issue resolution, but slightly weaker noise reduction effect. The value of this parameter is within the [0.0, 1.0] range. The default value is **0.0**. |
| float [spatialNormalWeight](#spatialnormalweight) = 1.0f | Normal weight used by the spatial domain filter. A larger value results in a higher normal weight and sharper image quality. The value of this parameter is within the [0.0, 1.0] range. The default value is **1.0**. |
| uint32_t [spatialMaxKernelStep](#spatialmaxkernelstep) = 0 | Sampling step of the space domain filter. A larger value results in a larger sampling range. The value of this parameter is within the [0, 4] range. The default value is **0**. |

#### Struct Member Variable Description

#### ghostingAlpha

```
float XEG_RTShadowAODenoiserParameters::ghostingAlpha = 0.0f
```

**Description**

Ghosting issues introduced by controlling moving objects during time-domain filtering. If the value is set to **0**, the ghosting issues caused by moving objects are not resolved. A larger value results in better ghosting issue resolution, but slightly weaker noise reduction effect. The value of this parameter is within the [0.0, 1.0] range. The default value is **0.0**.

#### positionConstantDistance

```
float XEG_RTShadowAODenoiserParameters::positionConstantDistance = 1.0f
```

**Description**

Threshold for consistency check based on the world space distance in time-domain filtering. The value must be greater than or equal to **0**. If a negative value is passed, the value will be set to **0**. The default value is **1.0**.

#### spatialDenoiseTimes

```
uint32_t XEG_RTShadowAODenoiserParameters::spatialDenoiseTimes = 2
```

**Description**

Number of times that the spatial filter is executed. A larger number results in less shadow and ambient occlusion noise, but the noise reduction effect may be weaker. The value of this parameter is within the [0, 5] range. The default value is **2**.

#### spatialMaxKernelStep

```
uint32_t XEG_RTShadowAODenoiserParameters::spatialMaxKernelStep = 0
```

**Description**

Sampling step of the space domain filter. A larger value results in a larger sampling range. The value of this parameter is within the [0, 4] range. The default value is **0**.

#### spatialNormalWeight

```
float XEG_RTShadowAODenoiserParameters::spatialNormalWeight = 1.0f
```

**Description**

Normal weight used by the spatial domain filter. A larger value results in a higher normal weight and sharper image quality. The value of this parameter is within the [0.0, 1.0] range. The default value is **1.0**.

#### temporalBlendFactor

```
float XEG_RTShadowAODenoiserParameters::temporalBlendFactor = 0.075f
```

**Description**

Weighting coefficient for mixing the current frame and historical frames during time-domain filtering. After the consistency check is passed, more information about the current frame is used if the weighting value is greater. The value of this parameter is within the [0.01, 1.0] range. The default value is **0.075**.
