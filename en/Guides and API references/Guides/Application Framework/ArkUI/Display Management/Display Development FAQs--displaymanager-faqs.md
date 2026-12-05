---
title: "Display Development FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/displaymanager-faqs
fileName: displaymanager-faqs
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Display Management"
updated: "2026-12-02 11:50:02"
---
# Display Development FAQs

#### What Does a FoldDisplayMode Value of 5 Returned by on('foldDisplayModeChange') Mean on Tri-Fold Devices?

**Symptom**

On a tri-fold device, the value returned by the [on('foldDisplayModeChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonfolddisplaymodechange10) listener is **5**, whereas [getFoldDisplayMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfolddisplaymode10) never returns **5**.

**Possible Causes**

1. Meaning of **FoldDisplayMode = 5**
  On tri-fold devices, a **FoldDisplayMode** value of **5** indicates that the device is in the fully expanded display mode, where all three displays are fully unfolded and content is displayed using the maximum available screen area.
2. Why **on('foldDisplayModeChange')** returns **5**
  The **on('foldDisplayModeChange')** API monitors display mode changes in real time and therefore reports all actual display mode values, including **5**. When the listener receives a value of **5**, the device has entered the fully expanded display mode.
3. Why **getFoldDisplayMode()** does not return **5**
  To reduce the cost of adapting applications across different devices and avoid exposing device form factor–specific values, the **getFoldDisplayMode()** API does not return **5**. Instead, you are encouraged to adapt to different display states by using the unified breakpoint management mechanism and the [One-Time Development for Multi-Device Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview) approach, which simplifies layout adaptation.

**Suggestions**

Although you can listen for a **FoldDisplayMode** value of **5** and handle it explicitly, using the [One-Time Development for Multi-Device Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview) approach is recommended for better development efficiency and compatibility. For tri-fold devices, see [Tri-Fold Phone Application Development](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-matext-guide). This approach reduces duplicated adaptation work and helps ensure a consistent and stable user experience across different device types.

#### How Do I Obtain the Display Object for the Lower Screen in Half-Folded Mode on a Foldable PC?

**Symptom**

On a foldable PC in half-folded mode (**foldStatus = FOLD_STATUS_HALF_FOLDED**), calling **getDefaultDisplaySync()** from the lower screen returns the **Display** object for the upper screen (**displayId = 0**).

**Solution**

Use the [getDisplayByIdSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdisplaybyidsync12) API to obtain the **Display** object for the specified **displayId**.

#### What Does the Orientation Value 4 of the Display Object Mean for a Virtual Screen?

**Symptom**

After obtaining the **Display** object of a virtual screen, the orientation value is **4**, which is not within the [Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10) enumeration range.

**Possible Causes**

A virtual screen has no physical screen and cannot perceive the screen orientation. If the screen orientation is not actively set, the system cannot return any value in the **Orientation** enumeration. In this case, the orientation property returns **4** to indicate that the screen orientation is unknown.
