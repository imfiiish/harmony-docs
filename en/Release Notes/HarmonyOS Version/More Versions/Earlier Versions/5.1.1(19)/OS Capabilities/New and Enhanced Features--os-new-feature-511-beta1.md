---
title: "New and Enhanced Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-511-beta1
fileName: os-new-feature-511-beta1
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities"
updated: "2026-09-14 03:12:08"
---
# New and Enhanced Features

#### ArkUI

- Enhances the dialog box capabilities as follows:
  - Provides dialog box enhancement APIs on the native side, including the APIs for display order, border width, and border color customization. (API Reference)
  - Enables the swipe-to-dismiss gesture for ComponentContent under OverlayManager. (API Reference)
  - Allows for setting transition effects for both the dialog box content and mask display. (API Reference)
  - Provides control on whether a dialog box can gain focus. (API Reference)

- Adds the XComponent API for obtaining an XComponent node instance on the native side, and registering the lifecycle callbacks for the surface held by the XComponent and the callbacks for component events, such as touch, mouse, and key events. (API Reference)
- Adds the LazyVGridLayout component to implement lazy-loading grid layouts. (API Reference)
- Adds to the Tabs component the API for setting the maximum number of child components to cache and the caching mode. (API Reference)
- Adds to the List component the API for enabling the layout to start from the end. (API Reference)
- Provides Swiper component enhancement APIs on the native side, including the APIs for creating and setting styles for digit-style navigation indicators and navigation arrows. (API Reference)
- Adds the APIs for setting the spacing between the dots in the dot-style navigation indicator and the position of the navigation indicator relative to the bottom edge of the Swiper component. (API Reference)
- Adds to the Navigation component the API for updating the array of route page information in the current navigation stack to the specified content and performing route transitions. (API Reference)
- Adds the onNewParam callback, which is triggered when an existing NavDestination page in the stack moves to the top using the singleton approach. (API Reference)
- Adds the APIs for setting paragraph spacing for styled strings and the RichEditor component. (API Reference – Styled String, API Reference – RichEditor)
- Adds the API for setting the expected frame rate for a keyframe animation. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds the APIs for obtaining the status of the NumLock, CapsLock, and ScrollLock keys during key events. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds the API for requesting a delay before returning the processing result for a drag and drop operation. (API Reference)
- Adds support for listening for the onActionStart event of the Pan gesture and obtaining information about the gesture event. (API Reference)
- Adds the NODE_BACKGROUND_IMAGE_RESIZABLE_WITH_SLICE property, which enables background images to resize during stretching. (API Reference)
- Adds the API for setting a new parent window for a child window on PCs/2-in-1 devices. (API Reference)
- Adds an enumeration for display modes of screen content, which is passed in the screen instance. (API Reference)

#### Performance Analysis Kit

- Adds a set of APIs for enhancing the tracing and logging capabilities of HiTraceMeter. (Development Guidelines)
- Adds the --trace_level parameter for HiTrace commands, allowing users to set the threshold for trace output levels. (Development Guidelines)

#### Camera Kit

Adds support for querying and using the camera's macro capabilities. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-macro))

#### Core Speech Kit

Adds to the **textToSpeech** module the API for downloading supported languages and timbres. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-texttospeech#texttospeechdownloadvoice))

#### Device Security Kit

Adds support for obtaining fraudulent application information. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-selectfraudapp), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-antifraudpicker-api#selectfraudapp))

#### Enterprise Data Guard Kit

- Adds support for opening files in user data directories in write-only mode. (API Reference)
- Allows applications to set tags for files to facilitate identification and classification of files. (API Reference)

#### Graphics Accelerate Kit

Adds support for applications to download resource packages using their own downloaders. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-back-self), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#appdownloadstatus))

#### Health Service Kit

Adds support for wearables. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-app-dev))

#### Map Kit

- Adds support for controlling the visibility of the marker text. (Development Guidelines, API Reference)
- Adds two map logo alignment modes: TOP_CENTER and BOTTOM_CENTER. (API Reference)
- Adds support for transit route planning. (Development Guidelines, API Reference)
- Adds support for switching map scale units between metric and imperial. (Development Guidelines, API Reference)
- Adds indoor map functionality, including indoor map activation and floor selection. (Development Guidelines, API Reference)

#### MDM Kit

Adds support for setting Wi-Fi blocklist and trustlists. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-wifimanager#wifimanageraddallowedwifilist19))

#### Pen kit

Adds support for listening for stylus double-tap and squeeze events. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-stylusinteraction))

#### Scan Kit

Adds support for barcode image generation on 2-in-1 devices. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-introduction#supported-devices))

#### Vision Kit

Adds support for returning error codes for card recognition sessions terminated prior to completion. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-card-recognition#cardrecognition))

#### UI Design Kit

Adds support for registering and loading custom symbols. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-custom-symbol-res-register), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-symbolregister))

#### Others

Since 5.1.1(19) Release, application development for TVs is supported. In addition to the general foundational capabilities, the kits that provide support for TVs include, but are not limited to the following:

AppGallery Kit, CANN Kit, Cloud Foundation Kit, Game Service Kit, IAP Kit, NearLink Kit, Push Kit, Remote Communication Kit, Scan Kit, Scenario Fusion Kit, Service Collaboration Kit, Share Kit, UI Design Kit, XEngine Kit
