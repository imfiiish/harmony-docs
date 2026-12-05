---
title: "ArkUI_NativeModule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule
fileName: capi-arkui-nativemodule
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Modules"
updated: "2026-12-02 11:56:19"
---
# ArkUI_NativeModule

#### Overview

Provides the APIs for accessing and managing page interaction of ArkUI on the native side. It is applicable to scenarios where the NDK is used to build UIs, process input events, bind gestures, execute animations, and manage node trees.

Provides the basic input event APIs of ArkUI on the native side. For details, see [Binding Basic Input Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-bind-input-events).

Provides drag and drop APIs of ArkUI on the native side. For details, see [Drag Event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-drag-event).

Provides the general key event APIs of ArkUI on the native side. For details, see [Binding Basic Input Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-bind-input-events#key-event).

Provides ArkUI APIs for registering gesture callbacks on the native side. For details, see [Binding Gesture Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-bind-gesture-events).

Provides ArkUI animation callbacks for native-side implementations. For details, see [Animation Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-use-animation).

Provides the UI APIs of ArkUI on the native side, such as UI component creation and destruction, tree node operations, attribute setting, and event listening. For details, see [Integrating with ArkTS Pages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-access-the-arkts-page).

The preceding APIs are applicable to scenarios where ArkTS pages are integrated on the native side and input events, drag operations, gestures, animations, and UI nodes are processed and managed. They help you implement ArkUI page interaction and component tree management in native modules.

**Since**: 12

#### Files

| Name | Description |
| --- | --- |
| [common_attributes.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h) | Defines the types of common attributes and events of **NativeModule**. |
| [common_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-type-h) | Defines the common types of ArkUI native APIs. |
| [embedded_component.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-embedded-component-h) | Defines the structs and APIs of the **EmbeddedComponent** component. |
| [image.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h) | Defines **Image** node types for **NativeNode** APIs. |
| [image_animator.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-animator-h) | Defines **ImageAnimator** node types for **NativeNode** APIs. |
| [layout.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-layout-h) | Defines layout-related enumerations and APIs. |
| [custom_attributes.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-node-attributes-custom-attributes-h) | Defines measurement, layout, and drawing event types for custom components in **NativeNode** APIs. These types are used to register and handle measurement, layout, and drawing events for the content layer, foreground layer, and floating layer. |
| [grid.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-grid-h) | Defines the enumerations and APIs related to the **Grid** component. |
| [list.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-list-h) | Defines the enumerations and APIs related to the **List** component. |
| [list_item.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-list-item-h) | Defines the enumerations and APIs related to the swipe actions of the **ListItem** component. |
| [navigation_router.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-navigation-router-h) | Defines the enumerations and APIs related to the **Navigation** or **Router** component. |
| [scroll.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scroll-h) | Defines the enumerations related to the **Scroll** component. |
| [swiper.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-swiper-h) | Defines the enumerations and APIs related to the **Swiper** component. |
| [water_flow.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-water-flow-h) | Defines the enumerations and APIs related to the **WaterFlow** component. |
| [drag_and_drop.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drag-and-drop-h) | Declares the APIs of **NativeDrag**. |
| [drawable_descriptor.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawable-descriptor-h) | Declares the APIs of **NativeDrawableDescriptor**. |
| [native_animate.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-animate-h) | Declares a set of animation APIs of ArkUI on the native side. |
| [native_dialog.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-dialog-h) | Declares a set of custom dialog box APIs of ArkUI on the native side. |
| [native_gesture.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-gesture-h) | Declares the APIs of **NativeGesture**. |
| [native_interface.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-h) | Declares a unified entry for the **NativeModule** APIs. |
| [native_interface_focus.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-focus-h) | Declares the APIs for focus management, mainly used for actively transferring focus, controlling the default focus transfer behavior, and controlling the focus activation state. |
| [native_key_event.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-key-event-h) | Declares the APIs of **NativeKeyEvent**. |
| [native_material.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h) | Provides immersive material types and API declarations for ArkUI on the native side. |
| [native_node.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h) | Declares the APIs of **NativeNode**. |
| [native_node_napi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-napi-h) | Declares the APIs used to convert FrameNodes on the ArkTS side into **ArkUI_NodeHandle**. |
| [native_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h) | Defines the common types for **NativeModule**. |
| [native_type_visual.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h) | Defines the visual types for **NativeModule**. |
| [text.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-h) | Defines the enumerations and APIs related to text, which are used to configure text styles, control the marquee effect, implement text entity recognition, and manage text controllers. It is applicable to scenarios where you need to customize the text display effect, implement dynamic text interaction, recognize special entities (such as addresses and phone numbers) in text, and precisely control the font weight of text. Through these configuration APIs, you can flexibly control the display effect and interaction behavior of text components, improving user experience. |
| [text_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-common-h) | Defines common enumerations and APIs for text components, covering capabilities such as text alignment, decoration line styling, copy and paste, overflow handling, line break policy configuration, and menu customization. It is applicable to scenarios such as text input boxes and text display, helping you flexibly control text styles and interaction behaviors and simplifying development. |
| [text_input.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-input-h) | Defines the enumerations related to **TextInput**. It supports multiple input types (including the text, number, password, email address, and phone number), custom styles for the clear button, settings for autofilling content types, and selection of input box styles. It is suitable for scenarios that require user interaction, such as login and registration, form filling, and search input. It helps you quickly implement single-line text input features that meet service requirements. |
| [text_area.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-area-h) | Defines the enumerations related to **TextArea**. The **TextArea** component is used to receive multi-line text input. The enumerated values are used to specify different input types, which affect the validation rules of the input content. For example, the input types can be basic input, digits only, phone number, email address, and verification code. You can select an appropriate enumerated value based on the form type. The system will automatically provide the corresponding content validation, optimizing user input experience and ensuring the correctness of the data format. |
| [image_span.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-span-h) | Defines the enumerations related to **ImageSpan**, which is used to embed images in rich text and control the alignment mode between images and text. It supports multiple alignment modes and is applicable to mixed arrangement of images and text. This allows for precise alignment between images and text, enhancing the display effect of rich text. |
| [progress.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-progress-h) | Defines the enumerations and APIs related to **Progress**. It supports multiple types of progress bars, such as linear, ring, circular, and capsule. It also allows for customization of linear progress bar styles (smooth animation, scan effect, width, and corner radius). This is applicable to scenarios where task progress and loading status need to be displayed, helping you quickly implement diverse progress display and interactive feedback. |
| [rich_editor.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rich-editor-h) | Defines enumerations and APIs related to **RichEditor**. |
| [custom_span.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-custom-span-h) | Defines the structs and APIs related to **CustomSpan** to implement precise size measurement, layout, and drawing effect of custom spans. It allows you to implement features such as mixed arrangement of images and texts, emoticon embedding, and custom tags in scenarios such as rich text editors, chat applications, and document applications. It provides flexible custom span drawing capabilities, helping you improve development efficiency and achieve richer text layout effects. |
| [picker.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picker-h) | Defines **Picker** node types for **NativeNode** APIs. |
| [button.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-button-h) | Defines **Button** node types for **NativeNode** APIs. |
| [checkbox.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-checkbox-h) | Defines **Checkbox** node types for **NativeNode** APIs. |
| [slider.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-slider-h) | Defines **Slider** node types for **NativeNode** APIs. |
| [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h) | Declares styled string APIs of ArkUI on the native side. |
| [xcomponent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-xcomponent-h) | Defines the enumerations of the **XComponent** component. |
| [error_code.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h) | Enumerates error codes of ArkUI native APIs. |
