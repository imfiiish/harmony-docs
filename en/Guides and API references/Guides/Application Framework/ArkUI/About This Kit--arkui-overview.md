---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-overview
fileName: arkui-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI"
updated: "2026-12-02 11:49:42"
---
# About This Kit

ArkUI provides a comprehensive infrastructure for application UI development, including simple UI syntax, a diverse array of UI features (components, layouts, animations, and interaction events), and powerful preview tools.

#### Basic Concepts

- **UI**: user interface. You can design the application's UI into multiple functional pages using [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination). These pages are managed in a stack structure, and transitions between them, such as navigating to a new page or going back to the previous one, are handled by the navigation container [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation), enabling functional decoupling within the application.
- **Component**: the smallest unit for UI building and display, for example, a list, grid, button, radio button, progress indicator, and text. You build a UI that meets your needs through flexible combinations of components.

#### Two Development Paradigms

ArkUI comes with two development paradigms: [ArkTS-based declarative development paradigm](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-development-overview) (declarative development paradigm for short) and [JavaScript-compatible web-like development paradigm](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-overview) (web-like development paradigm for short). You can choose whichever development paradigm that aligns with your practice.

- **Declarative development paradigm**: uses the [ArkTS language](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/arkts-get-started), which extends TypeScript with declarative UI syntax, to provide UI drawing capabilities from three dimensions: components, animations, and state management.
- **Web-like development paradigm**: uses the classical three-stage programming model, in which HML is used for building layouts, CSS for defining styles, and JavaScript for adding processing logic. This development paradigm has a low learning curve for frontend web developers, allowing them to quickly transform existing web applications into ArkUI applications.

The declarative development paradigm is a better choice for building new application UIs for the following reasons:

- **Higher development efficiency**: In the declarative development paradigm, the programming mode used is closer to natural semantics. You can intuitively describe the UI without caring about how the framework implements UI drawing and rendering, leading to simplified and efficient development.
- **Higher application performance**: As shown below, the two development paradigms share the UI backend engine and language runtime. However, the declarative development paradigm does not require the JavaScript framework for managing the page DOM. As such, it has more streamlined rendering and update links and less memory usage.
- **Future proof**: The declarative development paradigm will continue to develop as the preferred development paradigm, providing increasingly diverse and powerful capabilities.
  **Figure 1** ArkUI framework
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/hqpDuyFlSo2aMV_7-PFGYg/en-us_image_0000002800268632.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=B152A1E4C6C8FDFB1B44BC47CC76FB91B24A7C9A8DC0AA3CD99B1616F18807DB)

#### Development Paradigm Support by Application Type

Depending on the selected [application model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/stage-model-development-overview) (stage model or FA model) and page form (normal pages of an app or service, or widgets), the supported UI development paradigms vary. For details, see the table below.

**Table 1** Supported development paradigms

| Application Model | Page Form | Supported Development Paradigm |
| --- | --- | --- |
| Stage model (recommended) | Application or service page | Declarative development paradigm (recommended) |
| Stage model (recommended) | Widget | Declarative development paradigm (recommended) Web-like development paradigm |
| FA model | Application or service page | Declarative development paradigm Web-like development paradigm |
| FA model | Widget | Web-like development paradigm |

#### Layered API Architecture and Selection Guidelines

- **Declarative development paradigm**: Built on ArkTS, this paradigm automatically renders UIs by declaring UI structure and state. You define "what the UI should be" rather than managing updates manually. This paradigm is suitable for complex applications and team collaboration scenarios, offering advantages such as high development efficiency, good performance, and easy maintainability.
  **Recommended for**: new projects and applications requiring rapid development with sustained maintainability.
- **Customization capabilities**: ArkUI supports multi-layer customization capabilities, including custom composition, custom extensions through [modifiers](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-modifier), custom node types ([FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode), [RenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode), and [BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode)), and custom rendering. You can choose different levels of customization based on your service requirements.
  **Recommended for**: specialized UI requirements, low-level rendering control, and deep system integration.
- **NDK development**: The ArkUI framework offers NDK APIs for building UIs with C/C++, including component creation, UI tree control, attribute configuration, and event handling. For details, see [NDK API Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-build-ui-overview).
  **Recommended for**: performance-critical applications, fine-grained UI control, and integration with existing C/C++ libraries.

#### Supported Emulators

This kit supports the Emulator, but there are some differences in feature support between real devices and the Emulator:

- For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification#section1227613205203).
- Other differences: The following functions and components are not supported by the Emulator:
  | Component | Supported or Not |
  | --- | --- |
  | [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) | enableAnalyzer is not supported. |
  | [Image Analysis Types](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-image-common) | Image AI analysis is not supported (for example, **ImageAnalyzerController**). |
  | [@ohos.arkui.drawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-drawabledescriptor) | HDR features are not supported (for example, **setHdrComposition**). |
  | [OH_ArkUI_TextDataDetectorConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-textdatadetectorconfig) | No |
  | [EmbeddedComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component) | No |
  | [@ohos.pluginComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-plugincomponent) | No |
  | [toolbar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-toolbar#toolbar) | No |
  | [@Preview Decorator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-previewer#preview-decorator) | No |
  | [AbilityBase_Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-abilitybase-want) | No |
  | [ArkUI_EmbeddedComponentOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-embeddedcomponentoption) | No |
  | [ArkUI_SelectedDragPreviewStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textselecteddragpreviewstyle) | No |
  | [embedded_component.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-embedded-component-h) | No |
  | [ArkUI_NodeAttributeType (EmbeddedComponent Attribute)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-embeddedcomponent) | No |
  | [restoreId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-restoreid#restoreid) | No |
