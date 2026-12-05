---
title: "Troubleshooting Guide for XComponent-Based Image Rendering"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-xcomponent-render-problem-guide
fileName: bpta-xcomponent-render-problem-guide
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Photo & Video"
updated: "2026-11-23 13:52:36"
---
# Troubleshooting Guide for XComponent-Based Image Rendering

#### Overview

As a rendering component, [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) can be used to meet your requirements for advanced custom rendering, such as displaying camera preview streams and rendering game images. Problems such as black screen and frame freezing may occur during XComponent-based rendering. This document provides troubleshooting guidance from three aspects: [XComponent Rendering Principles](#section626613618205), [Positioning Tool Chain for Image Rendering](#section074510384219), and [Typical Case Analysis](#section1140135819212).

#### XComponent Rendering Principles

**XComponent** is responsible for creating the surface and notifying the app of surface-related information through callbacks. Apps can set the properties of the surface through dedicated APIs. It should be noted that the component itself has no awareness of the actual drawn content and does not provide direct rendering APIs. The following figure shows the architecture of **XComponent** rendering.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/gryY-pDaSKi8EDIDuWmZQg/en-us_image_0000002795404342.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=11AC50388A77C920DE9A987360CEB9120784CA0E63A5A86139E78D5DBE223D70)

**XComponent** holds a surface. You can call the APIs of the [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow) module to apply for and submit a buffer to the image queue, thereby transferring the custom drawing content to the surface. The following figure shows the main process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/9YgHAnviT7aj2reR3kY8xQ/en-us_image_0000002795404340.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C8AF844AB59584A5C3573990CD6C0F842AC634A238A3D74AAE5F983F88DBB08)

The following figure shows the data flow.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/W1oYo5vnQluKSO8s8pDYyg/en-us_image_0000002823964325.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8CA69BA0C127C5BA4BF2E8A516ADEF7CAB3F67F0BC9E1428958B74E0164F4FD)

After the preceding process is complete, the self-rendered content of the app can be displayed in the surface held by **XComponent**. **XComponent** integrates the surface into the UI, and the displayed content is the self-drawn content you sent. The default position and size of the surface are the same as those of **XComponent**. You can use the [setXComponentSurfaceRect()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#setxcomponentsurfacerect12) API to customize the position and size of the surface.

#### Positioning Tool Chain for Image Rendering

#### Key HiLog Information and Common Error Codes

- Key log information of XComponent
  Search for **XComponent** in the log to obtain the component ID, triggering information of [onSurfaceCreated()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#onsurfacecreated12) and [onLoad()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#onload), and surface ID obtained through [getXComponentSurfaceId()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#getxcomponentsurfaceid9), as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/zJhxIilWTOeTp2IyDSxNUg/en-us_image_0000002823964329.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=06B234B668B628A7853A462106ED2FC930E51ED7987C3F4A02D8598D55029761)

- Image rendering exception information and error codes
  Search for **C01401** or **Bufferqueue** in the log to obtain the image rendering exception information and the corresponding error code. For details about the error codes, see [OHNativeErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-graphic-error-code-h#ohnativeerrorcode). The following figure shows the exception information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/zOVU5kkyTtqNlhpBJG2klQ/en-us_image_0000002824004317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DE402B9B8C78F30B934E3B6AB86A2560D374E4C708C19584058DABE3A76CCB3)

#### Image Rendering Information Query Using Hidumper

- Querying the UI component tree
  Obtain the component tree information by referring to [Obtaining an Application Component Tree](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper#obtaining-an-application-component-tree). Then, search for **XComponent** to obtain the **XComponent** information, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/d2rL2J5NSxWLOs-H2PPubg/en-us_image_0000002823964331.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA63A790488135F0910E1753D50A847F3F1FDC0B623D83496A9EC8DE9814C4DA)

- Querying Render Service capabilities
  Obtain the Render Service information by referring to [Obtaining System Service Details](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper#obtaining-system-service-details), as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/9aZse1OpSfO3pz69FIbYqw/en-us_image_0000002795564284.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=407BD24D73129A6C995A88E817315A8D344F2D52A265AEE68D7BFA03F2C0043F)

- Querying common information about Render Service
  You can run the **hdc shell "hidumper -s RenderService -a allInfo"** command to obtain information about the surface and RS tree at the same time.
  1. Obtain the RS tree information.
  The RS tree indicates the rendering tree information converted by Render Service based on the UI component tree. Run the **hdc shell "hidumper -s RenderService -a RSTree" > RSTree.dump** command to obtain the RS tree information, and then search for **SURFACE_NODE** to obtain the node information corresponding to **XComponent**, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/Hv-QaGCoTJa7yQB-zFt32w/en-us_image_0000002824004311.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=21D5F362A36A5C3C5663BFDA0D10EEAE9FEB35BF1565F93CB3E9DC867C6A5CF3)
  2. Obtain the surface information.
  Run the **hdc shell "hidumper -s RenderService -a surface" > surface.dump** command to obtain the surface information, and then search for **XComponent id** and **Surface id** of **XComponent** to obtain surface and image queue information corresponding to **XComponent**, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/8SCXWMl9TkSp7_OlhuLxyg/en-us_image_0000002795564274.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CE79F81A80B5A188486AD2E50F4BE806363FB1ED2DCFEE63B1FC4C9D7E00CF8)

#### Analysis on Abnormal Information About Image Rendering Frames

- View frame data.
  For details, see [Checking Frame Data Statistics of All Processes](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-frame#section670916141348).

- Analyze the frame data.
  For details, see [Analyzing Frame Data](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-frame-case#section116411449153910).

#### Typical Case Analysis

#### Analysis on XComponent Lifecycle Exceptions

**Symptom**

After **NativeWindow** is obtained from **XComponent** through the [OnSurfaceCreated()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-callback#onsurfacecreated) API of [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent), **NativeWindow** is passed to the rendering child thread for use. When the page exits and **XComponent** is destroyed, a crash occurs.

**Possible causes**

1. When XComponent is destroyed, the reference count of NativeWindow is decremented by 1. If the reference count becomes 0 and the child thread is still using NativeWindow, a crash occurs.
2. The lifecycle of an OH_NativeXComponent instance is closely related to XComponent. If you still operate this instance after XComponent is destroyed, the app may crash due to stability issues.

**Solution**

1. Before passing NativeWindow to the child thread, use OH_NativeWindow_NativeObjectReference() to increase the reference count by 1. After the child thread has finished using NativeWindow, use OH_NativeWindow_NativeObjectUnreference() to decrease the reference count by 1.
2. Replace the APIs related to OH_NativeXComponent with those related to OH_ArkUI_SurfaceHolder by referring to Migrating from OH_NativeXComponent to OH_ArkUI_SurfaceHolder.

#### Analysis on Multi-Layer Overlay Exceptions Between XComponent and Other Components

**Symptom**

The background of the content drawn using **XComponent** is transparent, but only the content drawn at the first layer can be seen in the cascading layout.

**Possible causes**

If your custom drawn content includes transparent elements, they will blend with the content below the surface. If the transmitted content is completely transparent and the background color of **XComponent** is set to black, a black area will be displayed, and the content below the cascading layout will be invisible.

**Solution**

Set **backgroundColor** of **XComponent** to transparent.

#### Analysis on the Black Screen Problem

**Symptom**

When **XComponent** is used for rendering, a black screen is displayed.

**Possible causes**

1. The XComponent lifecycle is abnormal. For example, the component is not created or the surface ID is abnormal.
2. The XComponent rendering is abnormal. For example, there is no XComponent node in the RS tree, or the width or height of XComponent is 0.
3. The buffer data sent by the app is abnormal. For example, no buffer is sent, or a completely black buffer is sent.

**Solution**

1. Check whether onSurfaceCreated()/onLoad() is successfully triggered and whether the surface ID is normal by referring to the key log information of XComponent. Create an XComponent and manage the lifecycle of the surface held by XComponent in a proper way. For details, see Creating an XComponent and Managing the Surface Lifecycle.
2. Check whether the XComponent node exists in the UI tree and RS tree, whether the width and height of the node are normal, and whether attributes such as visibility are normal. For details, see Image Rendering Information Query Using Hidumper.
3. Check whether the features of the upper-layer link are normal, for example, the camera preview, decoder frame output, and OpenGL processing.

#### Analysis on the Image Flickering Problem

**Symptom**

During page switching, the image rendered by **XComponent** flickers.

**Possible causes**

**XComponent** is destroyed and recreated, or the attributes of **XComponent** change.

**Solution**

Check whether the information about the **XComponent** node in the UI tree and RS tree changes, for example, the ID, width, height, background color, and transparency attributes. For details, see [Image Rendering Information Query Using Hidumper](#section18599934133515).

#### Analysis on the Screen Tearing Problem

**Symptom**

The buffer is obtained from the **NativeWindow** corresponding to **XComponent** and is drawn. After the buffer is displayed, the screen is blurred or screen tearing occurs.

**Possible causes**

When [OH_NativeWindow_NativeWindowRequestBuffer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h#oh_nativewindow_nativewindowrequestbuffer) is used to obtain the buffer, a fence file descriptor (**fenceFd**) is returned. **fenceFd** is a file descriptor created by the consumer process and indicates whether the consumer has finished consuming the buffer. The producer can start filling the buffer only after the consumer has finished consuming the buffer. Otherwise, problems such as screen blur and screen tearing may occur.

**Solution**

After calling [OH_NativeWindow_NativeWindowRequestBuffer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h#oh_nativewindow_nativewindowrequestbuffer), wait until the value of **fenceFd** is **-1** (indicating that the consumer has finished consuming the buffer) and then write the produced content to the buffer. For details, see [NativeWindow Development (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-window-guidelines).

#### Analysis on the Frame Freezing Problem

**Symptom**

The buffer is obtained from the **NativeWindow** corresponding to **XComponent** and then drawn. Frame freezing occurs during continuous rendering.

**Possible causes**

1. The time for the producer to fill the buffer is too long, that is, the production speed is lower than the consumption speed. As a result, frame freezing occurs.
2. To ensure that complex drawing effects from different sources can be drawn, synthesized, and displayed at the same time, the Render Service depends on VSync to implement a globally unified signal receiving and sending mechanism. If no NativeVsync is requested when OH_NativeWindow_NativeWindowFlushBuffer() is used to submit buffers, the drawing frame rate of the app will be out of sync with the system frame rate, resulting in frame freezing.

**Solution**

1. Increase the production speed of the producer, for example, by using hardware decoding or optimizing post-processing algorithms.
2. Apply for VSync when submitting buffers. For details, see NativeVSync Development (C/C++).

#### Analysis on Rendering Memory Leakage

**Symptom**

When [OH_NativeImage_AcquireNativeWindowBuffer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-image-h#oh_nativeimage_acquirenativewindowbuffer) is used to obtain a buffer and [OH_NativeImage_ReleaseNativeWindowBuffer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-image-h#oh_nativeimage_releasenativewindowbuffer) is used to return the buffer after consumption, memory leakage still occurs.

**Possible causes**

1. OH_NativeImage_ReleaseNativeWindowBuffer() decreases the reference count only when the operation is successful. If the return value is not processed, memory leakage occurs.
2. After OH_NativeWindow_NativeObjectReference() is used to increase the reference count of the buffer, the reference count is not decreased accordingly. As a result, the buffer cannot be released.

**Solution**

1. When the return value of OH_NativeImage_ReleaseNativeWindowBuffer() is not NATIVE_ERROR_OK, OH_NativeWindow_NativeObjectUnreference() is called to decrease the reference count by one.
2. Ensure that OH_NativeWindow_NativeObjectUnreference() is called to decrease the reference count by one when all branches return.
