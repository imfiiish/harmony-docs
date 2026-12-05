---
title: "New and Enhanced Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-601
fileName: os-new-feature-601
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities"
updated: "2026-09-14 03:12:07"
---
# New and Enhanced Features

#### Key Features of 6.0.1(21) Release

#### Ability Kit

Adds C API support for setting whether the child process uses an independent UID. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h#oh_ability_childprocessconfigs_setisolationuid))

#### ArkUI

Adds definitions for transition effects during content switching to image type definitions. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-common#contenttransitioneffect21))

#### ArkWeb

- Adds an overloaded prefetchPage API for the WebView component, supporting custom prefetch options. (API Reference)
- Adds support for a callback to the Web component events, which is triggered when the safe browsing check is complete. (API Reference)

#### Media Library Kit

Adds the information about the context of exiting the PhotoPicker. It can be used during the subsequent launch of the PhotoPicker to restore the state from the previous exit. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#contextrecoveryinfo21))

#### 6.0.1(21) Beta1

#### Ability Kit

- Adds support for obtaining the application version number through C APIs. (API Reference)
- Adds the completionHandler property to the callback for launching UIExtensionAbility, which is used to return the callback result of launching the ability component of a specified type. (API Reference)
- Adds support for setting the scheduling phase of startup tasks to the application startup framework. (Development Guidelines)
- Adds support for passing the operation class (completionHandler) to the optional parameter OpenLinkOptions of openLink, which is used to process the result of launching the application. (API Reference)
- Adds support for clearing the application cache to the bundle management module. (API Reference)
- Adds C API support for obtaining the list of resource information about components capable of opening files of specific types. (API Reference)

#### Agent Framework Kit

Adds support for capsule buttons with icons and titles displayed in a vertical structure. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hmaf-function-component#buttontype))

#### ArkGraphics 2D

Adds line height scaling base enums, allowing setting the line height using the font size or glyph height as the scaling base. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#lineheightstyle21))

#### ArkUI

- Adds support for obtaining the size of the image in the styled string through the image object description. (API Reference)
- Adds support for setting the color of the component scrollbar to RichEditor. (API Reference)
- Adds support for triggering node property updates in the current frame to FrameNode. (ArkTS API Reference, C API Reference, and C API Guide)
- Adds support for registering basic event callbacks of target nodes through C APIs. (API Reference)
- Enhances the SVG parsing and processing capabilities of the Image component, including improved SVG usability, extended affine transformation capabilities, expanded parsing capabilities, and enhanced display effects. (API Reference)
- Adds capabilities related to animation controllers. (API Reference)
- Adds support for initiating synchronous and asynchronous loading of image resources and returning the loading results. (API Reference)
- Adds support for setting the vertical alignment of the text content area within the Text component, ensuring correct display of the alignment when the height of the text content area is greater than the component height. (API Reference)
- Enhances the enumeration items of the C API attribute style set ArkUI_NodeAttributeType (API Reference):
  - Adds the attribute values .value[2].?i32 (indicating the alignment mode) and .value[3].?i32 (indicating the layout direction) to the background image position attribute NODE_BACKGROUND_IMAGE_POSITION.
  - Adds the attribute values .value[3]?.i32 (indicating the layout direction of the overlay) and .object (indicating the node tree of the overlay) to the overlay attribute NODE_OVERLAY.
  - Adds the attribute NODE_WIDTH_LAYOUTPOLICY = 105 for setting the component width layout policy.
  - Adds the attribute NODE_HEIGHT_LAYOUTPOLICY = 106 for setting the component height layout policy.
  - Adds the attribute NODE_POSITION_EDGES = 107 for setting the position of the component relative to the boundaries of the container content area.
  - Adds the attribute NODE_PIXEL_ROUND = 109 for setting the pixel rounding policy of the component.
  - Adds the attribute NODE_TEXT_CONTENT_ALIGN = 1036 for setting the vertical alignment mode of the text content area.
  - Adds the attribute NODE_IMAGE_SOURCE_SIZE = 4013 for setting the image decoding size.
  - Adds the attribute NODE_IMAGE_IMAGE_MATRIX = 4014 for setting the image transformation matrix attribute.
  - Adds the attribute NODE_IMAGE_MATCH_TEXT_DIRECTION = 4015 for setting whether the image follows the system language direction.
  - Adds the attribute NODE_IMAGE_COPY_OPTION = 4016 for setting the image copy mode.
  - Adds the attribute NODE_IMAGE_ENABLE_ANALYZER = 4017 for setting whether the component supports AI analysis.
  - Adds the attribute NODE_IMAGE_DYNAMIC_RANGE_MODE = 4018 for defining the dynamic range attribute for image display.
  - Adds the attribute NODE_IMAGE_HDR_BRIGHTNESS = 4019 for defining the brightness attribute of the image in HDR mode.
  - Adds the attribute NODE_IMAGE_ORIENTATION = 4020 for setting the display orientation of the image content.
  - Adds the attribute NODE_IMAGE_SUPPORT_SVG2 = 4021 for setting whether to enable the SVG parsing capability, which allows you to set the scope of SVG parsing functionality support.
  - Adds the attribute NODE_IMAGE_CONTENT_TRANSITION = 4022 for setting the transition effect when the image changes.
  - Adds the attribute NODE_SLIDER_BLOCK_LINEAR_GRADIENT_COLOR for defining the color of the slider.
  - Adds the attribute NODE_SLIDER_TRACK_LINEAR_GRADIENT_COLOR for defining the background color of the slider track.
  - Adds the attribute NODE_SLIDER_SELECTED_LINEAR_GRADIENT_COLOR for defining the color of the selected part of the slider track.
- Adds a swipe action menu manager for ListItem, allowing expanding and collapsing the swipe action menu of a specified ListItem. (ArkTS API Reference and C API Reference)
- Enhances the lifecycle callback events of the general APIs for the scrollable component, adding:
  - onWillStartDragging, triggered when the scrollable component starts to be dragged (API Reference)
  - onDidStopDragging, triggered when the scrollable component stops being dragged (API Reference)
  - onWillStartFling, triggered when the scrollable component is about to initiate a fling animation (API Reference)
  - onDidStopFling, triggered when the fling animation of the scrollable component ends (API Reference)
  - OnDidStopDraggingCallback, triggered when the scrollable component stops being dragged (API Reference)
- Enhances the onShown (page display event) capability of NavDestination, adding support for describing the trigger cause of onShown events through VisibilityChangeReason. (API Reference)
- Adds support for the content modifier for the CheckboxGroup component. (API Reference)
- Adds support for setting the maximum cache count of HSP resource manager objects to UIContext. (API Reference)
- Adds support for setting the ratio of the window content layout (excluding decorations such as borders and title bars) to the window management module. (API Reference)
- Adds support for setting the watermark image of windows under the application process to the window management module. (API Reference)

#### ArkWeb

- Adds support for setting whether to enable the forced zoom functionality for the Web component. (API Reference)
- Enhances the capabilities of WebView:
  - Adds an overloaded customizeSchemes API that allows setting whether to skip the initialization of WebEngine within the API. (API Reference)
  - Adds support for setting (API Reference) and querying (API Reference) the automatic preconnection state of the Web kernel.
  - Adds support for setting (API Reference) and querying (API Reference) the site isolation mode.
  - Adds support for setting the timeout interval for used sockets to stay idle within ArkWeb Kit. (API Reference)
- Adds the onMenuShow and onMenuHide event callbacks to the extension items in the custom menu of the Web component. (API Reference)
- Enhances the enumeration properties of the Web component:
  - Adds the TEXT enum to WebElementType (web element information), indicating that the web element is a text or an editable area. (API Reference)
  - Adds the RIGHT_CLICK enum to WebResponseType (menu response type), indicating that the menu is triggered by a right-click. (API Reference)

#### Asset Store Kit

Optimizes the rules for the deletion timing of key assets. Since API version 21, non-group data stored in ASSET is cleared when the application is uninstalled, and group data is adjusted to be cleared only when all applications in the group are uninstalled. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-store-kit-overview#constraints))

#### Audio Kit

- Enhances audio monitoring capabilities, adding support for setting the reverb mode of the audio monitor (API Reference), obtaining the current reverb mode of the audio monitor (API Reference), setting the equalizer type of the audio monitor (API Reference), and obtaining the current equalizer type of the audio monitor (API Reference).
- Adds support for querying whether the intelligent noise reduction feature is enabled for the audio stream of the specified source type. (ArkTS API Reference and C API Reference)

#### Background Tasks Kit

- Adds an API under the same name for applying for continuous tasks, which now supports concurrent applications for multiple continuous tasks. (Development Guidelines and API Reference)
- Adds a corresponding API for updating the continuous tasks applied for via the aforementioned API. (API Reference)
- Adds support for canceling a specific continuous task by its ID. (API Reference)

#### Basic Services Kit

- System time: Adds support for retrieving the status of the automatic time setting switch. (API Reference)
- Device information: Adds constant definitions for the device CPU chip model (chipType) and device restart count (bootCount). (API Reference)
- Upload and download: Adds support for setting the display mode (visibility) of tasks to the custom information of the notification bar. (API Reference)
- Pasteboard: Adds support for the application to actively notify the pasteboard to obtain all delayed data when the application using the delayed copy feature exits. (Development Guidelines and API Reference)

#### Camera Kit

- Adds support for setting the photo quality prioritization strategy. (API Reference)

#### Cloud Foundation Kit

Adds support for displaying objects in the query result set in random order to the cloud database module. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-database-query#random-query) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cloudfoundation-clouddatabase#orderbyrandom))

#### Connectivity Kit

Adds support for obtaining the real MAC address of the device through C APIs. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#oh_wifi_getdevicemacaddress))

#### Crypto Architecture Kit

Adds support for enabling the hardware entropy source capability. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#enablehardwareentropy21))

#### Device Security Kit

Adds support for invoking the system-level privacy protection overlay to mask the sensitive content in windows. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-dlpantipeep) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-dlpantipeep-api#setantipeepmasklayer))

#### Enterprise Space Kit

In workspace management service scenarios, adds support for: setting the inaccessibility of background user data for system service processes, obtaining the status of background user data inaccessibility for system service processes, obtaining the list of system service processes that cannot access background user data, adding entries to the list of system service processes that cannot access background user data, and deleting entries from the list of system service processes that cannot access background user data. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-spacemanager-guide) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager))

#### Game Controller Kit

This new kit enables games to adapt to controller peripherals (for example, game controllers). It addresses player control issues and ensures a smooth user experience. Game developers can implement functions such as monitoring controller online/offline events and listening for button and axis events by integrating this service. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/game-controller-introduction) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/game-controller-api))

#### Game Service Kit

Adds support for mini-game capabilities, including mini-game login and mini-game payment. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-minigame) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer))

#### IME Kit

Adds support for obtaining the offset area of the input method soft keyboard relative to the system panel in the current state (for example, folded or unfolded) of a specified screen. ([Development Guidelines – Step 2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide#related-files) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#getsystempanelcurrentinsets21))

#### Input Kit

- Adds support for recognizing the shortcut keys for media play/pause (KEYCODE_MEDIA_PLAY_PAUSE), next track (KEYCODE_MEDIA_NEXT), and previous track (KEYCODE_MEDIA_PREVIOUS) in the key event consumption settings of the global shortcut module. (API Reference)
- Adds the following C APIs:
  - API for obtaining the ID of a key event (API Reference)
  - API for adding (API Reference) and removing (API Reference) the hook functions for key event interception
  - API for re-dispatching key events (API Reference)

#### Localization Kit

Adds support for obtaining the system language using the **param get persist.global.language** command of the param tool in developer mode. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-system-language-region))

#### Location Kit

Adds support for determining whether a specified BSSID exists in the latest WLAN scan results. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanageriswlanbssidmatched21))

#### Map Kit

- Adds support for changing the stacking order of the My Location layer relative to overlays. (Development Guidelines and API Reference)
- Adds support for setting the map zoom level and map coordinate system type on the POI details page of map applications. (API Reference)
- Adds support for setting the map coordinate system type in route planning scenarios. (API Reference)
- Adds support for setting start point information and the map coordinate system type in navigation scenarios. (API Reference)
- Adds support for the public transit type in route planning or navigation scenarios. (API Reference)

#### MDM Kit

- Adds support for using appIdentifier as the input parameter instead of appId where appIds parameter is required in application management (API Reference) and package management (API Reference) APIs for enterprise applications. Search for "appIds" in the corresponding module's API reference for details.
- Adds the following configurable features that can be disabled/enabled (API Reference):
  - Application cloning capability (appClone)
  - External storage capability (externalStorageCard)
  - Random MAC address capability for Wi-Fi connections (randomMac)
- Adds support for the application running allowlist. Applications added to the allowlist can run under specified users, while applications not in the allowlist cannot run under specified users. (API Reference)
  Adjusts the application running blocklist policy: if the application running allowlist (**addallowedRunningBundles**) is not empty, applications can no longer be added to the application running blocklist through the API. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanageradddisallowedrunningbundlessync))

#### Media Kit

- Adds the MD_KEY_ORIGINAL_WIDTH (video original width) and MD_KEY_ORIGINAL_HEIGHT (video original height) enums to the media information description. (API Reference)
- Adds support for setting the player's media source through C APIs. (API Reference)

#### NearLink Kit

Adds support for obtaining the list of paired devices. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-manager#getpaireddevices))

#### Online Authentication Kit

Adds support for service switching to custom authentication methods for FIDO. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-fido-api#uafmessage))

#### PDF Kit

Adds a keyword search API that enables you to search PDF documents and obtain context, keyword positions, and other information. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#searchkey))

#### Remote Communication Kit

- Adds support for sending simple HTTP form data in the order of the key list. (Development Guidelines and API Reference)
- Adds support for sending HTTP multipart form data in the order of the key list. (Development Guidelines and API Reference)
- Adds C APIs that support the feature of listening for response status codes. (API Reference)

#### Scenario Fusion Kit

Adds support for the follow component API, enabling developers to display the service account follow component on application pages and allowing users to follow the corresponding service account by tapping the follow button. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/scenario-fusion-api-followcomponent) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice#showfollowcomponent))

#### Share Kit

Adds support for host applications to configure the target application list. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-app-sharing-mode))

#### Spatial Recon Kit

Adds Spatial Recon Kit, which integrates capabilities such as rendering and computation of 3D Gaussian Splatting (3DGS) models, supporting loading and rendering of 3DGS models and special effects including retro style, comic style, and pixel style for 3DGS rendering. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/spatial-recon-introduction) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-api))

#### Speech Kit

- Adds support for the reading control to remember the last playback position for resuming playback next time. (API Reference and API Reference)
- Adds support for configuring whether to display the playback speed button and the next article button in the floating window of the reading control. (API Reference)

#### Telephony Kit

Adds support for subscribing to extended call status change events. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-observer#observeroncallstatechangeex21))

#### UI Design Kit

Adds a customizable area at the top of the title bar for **HdsNavigation**. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlebarcontentoptions))
