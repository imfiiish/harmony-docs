---
title: "XEG_DDGIVolumeEntryParameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgivolumeentryparameters
fileName: xengine-kit-xeg-ddgivolumeentryparameters
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_DDGIVolumeEntryParameters

#### Overview

Describes the mandatory parameters of each DDGI volume.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rtgi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rtgi-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [volumeIndex](#volumeindex) | Volume index, which must be unique. The value range is [0, 65535]. |
| uint32_t [raysPerProbe](#raysperprobe) | Number of rays emitted by probes. The recommended value is **64**. The value range is [1, 1024]. |
| float [probeMaxRayDistance](#probemaxraydistance) | Maximum intersection distance of the rays emitted by probes. The recommended value is **1000.0**. |
| float [volumePosition](#volumeposition) [3] | Coordinates of the volume center. |
| float [probeSpacing](#probespacing) [3] | Probe spacing. The value must be greater than **0**. |
| uint32_t [volumeLightingChannelMask](#volumelightingchannelmask) | Volume lighting channel mask. The recommended value is **0xFFFFFFFF**. |
| uint32_t [volumeProbeGridCounts](#volumeprobegridcounts) [3] | Number of probes. The value range is [1, 32]. |
| float [volumeProbeIrradianceEncodingGamma](#volumeprobeirradianceencodinggamma) | Gamma correction coefficient of irradiance. The recommended value is **5.0**. The value cannot be **0**. |
| float [probeHysteresis](#probehysteresis) | Historical weight of probe illuminance. The recommended value is **0.95**. The value range is [0.0, 1.0]. |
| float [probeChangeThreshold](#probechangethreshold) | Probe change threshold. The recommended value is **1.0**. |
| float [probeBrightnessThreshold](#probebrightnessthreshold) | Probe brightness threshold. The recommended value is **1.0**. |
| float [volumeNormalBias](#volumenormalbias) | Probe normal bias. The recommended value is **0.12**. |
| float [volumeViewBias](#volumeviewbias) | Probe view bias. The recommended value is **0.48**. |
| float [volumeBlendDistance](#volumeblenddistance) | Volume lighting blending distance. The recommended value is **1.0**. |
| float [volumeBlendDistanceBlack](#volumeblenddistanceblack) | Fade-in range of the lighting at the volume edges. The recommended value is **1.0**. |
| float [probeBackfaceThreshold](#probebackfacethreshold) | Backward judgment threshold of probes. The recommended value is **0.0**. |
| float [probeMinFrontfaceDistance](#probeminfrontfacedistance) | Minimum forward distance of probes. The recommended value is **0.0**. |
| float [volumeIrradianceScalar](#volumeirradiancescalar) | Volume irradiance scaling ratio. The recommended value is **1.0**. The value must be non-negative. |
| float [emissiveMultiplier](#emissivemultiplier) | Emissive intensity multiplier. The recommended value is **1.0**. The value must be non-negative. |
| float [lightingMultiplier](#lightingmultiplier) | Lighting multiplier. The recommended value is **1.0**. The value must be non-negative. |
| bool [bForceUpdate](#bforceupdate) | Indicates whether to forcibly update all probes. The value **true** indicates that all probes are forcibly updated, and the value **false** indicates that some probes are updated. The recommended value is **false**. |
| VkImageView [probeIrradianceSH](#probeirradiancesh) | 3D image that stores the second-order spherical harmonic coefficients of probe irradiance. The width, height, and depth are **volumeProbeGridCounts.y** × 4 (number of second-order spherical harmonic coefficients), **volumeProbeGridCounts.x**, and **volumeProbeGridCounts.z**, respectively. The **VkFormat** value is **VK_FORMAT_R32G32B32A32_SFLOAT**. |

#### Struct Member Variable Description

#### bForceUpdate

```
bool XEG_DDGIVolumeEntryParameters::bForceUpdate
```

**Description**

Indicates whether to forcibly update all probes. The value **true** indicates that all probes are forcibly updated, and the value **false** indicates that some probes are updated. The recommended value is **false**.

#### emissiveMultiplier

```
float XEG_DDGIVolumeEntryParameters::emissiveMultiplier
```

**Description**

Emissive intensity multiplier. The recommended value is **1.0**. The value must be non-negative.

#### lightingMultiplier

```
float XEG_DDGIVolumeEntryParameters::lightingMultiplier
```

**Description**

Lighting multiplier. The recommended value is **1.0**. The value must be non-negative.

#### probeBackfaceThreshold

```
float XEG_DDGIVolumeEntryParameters::probeBackfaceThreshold
```

**Description**

Backward judgment threshold of probes. The recommended value is **0.0**.

#### probeBrightnessThreshold

```
float XEG_DDGIVolumeEntryParameters::probeBrightnessThreshold
```

**Description**

Probe brightness threshold. The recommended value is **1.0**.

#### probeChangeThreshold

```
float XEG_DDGIVolumeEntryParameters::probeChangeThreshold
```

**Description**

Probe change threshold. The recommended value is **1.0**.

#### probeHysteresis

```
float XEG_DDGIVolumeEntryParameters::probeHysteresis
```

**Description**

Historical weight of probe illuminance. The recommended value is **0.95**. The value range is [0.0, 1.0].

#### probeIrradianceSH

```
VkImageView XEG_DDGIVolumeEntryParameters::probeIrradianceSH
```

**Description**

3D image that stores the second-order spherical harmonic coefficients of probe irradiance. The width, height, and depth are **volumeProbeGridCounts.y** × 4 (number of second-order spherical harmonic coefficients), **volumeProbeGridCounts.x**, and **volumeProbeGridCounts.z**, respectively. The **VkFormat** value is **VK_FORMAT_R32G32B32A32_SFLOAT**.

#### probeMaxRayDistance

```
float XEG_DDGIVolumeEntryParameters::probeMaxRayDistance
```

**Description**

Maximum intersection distance of the rays emitted by probes. The recommended value is **1000.0**.

#### probeMinFrontfaceDistance

```
float XEG_DDGIVolumeEntryParameters::probeMinFrontfaceDistance
```

**Description**

Minimum forward distance of probes. The recommended value is **0.0**.

#### probeSpacing

```
float XEG_DDGIVolumeEntryParameters::probeSpacing[3]
```

**Description**

Probe spacing. The value must be greater than **0**.

#### raysPerProbe

```
uint32_t XEG_DDGIVolumeEntryParameters::raysPerProbe
```

**Description**

Number of rays emitted by probes. The recommended value is **64**. The value range is [1, 1024].

#### volumeBlendDistance

```
float XEG_DDGIVolumeEntryParameters::volumeBlendDistance
```

**Description**

Volume lighting blending distance. The recommended value is **1.0**.

#### volumeBlendDistanceBlack

```
float XEG_DDGIVolumeEntryParameters::volumeBlendDistanceBlack
```

**Description**

Fade-in range of the lighting at the volume edges. The recommended value is **1.0**.

#### volumeIndex

```
uint32_t XEG_DDGIVolumeEntryParameters::volumeIndex
```

**Description**

Volume index, which must be unique. The value range is [0, 65535].

#### volumeIrradianceScalar

```
float XEG_DDGIVolumeEntryParameters::volumeIrradianceScalar
```

**Description**

Volume irradiance scaling ratio. The recommended value is **1.0**. The value must be non-negative.

#### volumeLightingChannelMask

```
uint32_t XEG_DDGIVolumeEntryParameters::volumeLightingChannelMask
```

**Description**

Volume lighting channel mask. The recommended value is **0xFFFFFFFF**.

#### volumeNormalBias

```
float XEG_DDGIVolumeEntryParameters::volumeNormalBias
```

**Description**

Probe normal bias. The recommended value is **0.12**.

#### volumePosition

```
float XEG_DDGIVolumeEntryParameters::volumePosition[3]
```

**Description**

Coordinates of the volume center.

#### volumeProbeGridCounts

```
uint32_t XEG_DDGIVolumeEntryParameters::volumeProbeGridCounts[3]
```

**Description**

Number of probes. The value range is [1, 32].

#### volumeProbeIrradianceEncodingGamma

```
float XEG_DDGIVolumeEntryParameters::volumeProbeIrradianceEncodingGamma
```

**Description**

Gamma correction coefficient of irradiance. The recommended value is **5.0**. The value cannot be **0**.

#### volumeViewBias

```
float XEG_DDGIVolumeEntryParameters::volumeViewBias
```

**Description**

Probe view bias. The recommended value is **0.48**.
