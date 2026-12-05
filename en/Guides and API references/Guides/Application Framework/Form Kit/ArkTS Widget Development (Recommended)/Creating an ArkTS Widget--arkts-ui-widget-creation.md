---
title: "Creating an ArkTS Widget"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation
fileName: arkts-ui-widget-creation
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended)"
updated: "2026-12-02 11:49:56"
---
# Creating an ArkTS Widget

You can create an ArkTS widget package in either of the following ways:

Method 1: Create a shared package. For details, see [Creating a Shared Package](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation#method-1-creating-a-shared-package). The widget UI and application code are in the same module, and the final compilation product is in the same HAP.

Method 2: Create a standalone package. For details, see [Creating a Standalone Package](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation#method-2-creating-a-standalone-package). The widget UI and application code are in different modules, and the final compilation products are in separate widget and application packages. The initial APIs of this module are supported since API version 20.

After an ArkTS widget is created, you can preview the widget in real time during development. For details, see [Previewing a Service Widget](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-service-widget#section18171652015).

#### Method 1: Creating a Shared Package

#### Procedure

**1. Create a project.**

In DevEco Studio, create an application or atomic service project. Both types of projects support widget creation. For details about how to create a project, see [Creating a Project](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-create-new-project).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/Mdu8uru-TXyeaDsxLhlRjg/en-us_image_0000002800109682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=0708AF89C0DFAFACC80D9723A629D7E68F67B71AE3E36420E74C586D32ECEE04)

The UI may be different in DevEco Studio of a different version.

**2. Create a widget.**

In an existing application project, right-click to create an ArkTS widget. The procedure is as follows:

- Right-click the **entry** directory and choose **New** > **Service Widget** > **Dynamic Widget** from the shortcut menu. In a project using the stage model of API version 10 or later, you can directly create dynamic widgets or static widgets through the **Service Widget** menu. After a widget is created, you can modify the widget type by setting the **isDynamic** parameter in the [form_config.json file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file) of the widget. If **isDynamic** is left empty or set to **true**, the widget is a [dynamic widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#dynamic-widget). If **isDynamic** is set to **false**, the widget is a [static widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#static-widget). After the static widget and dynamic widget are switched, the user interaction implementation needs to be modified. For details, see [Dynamic Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#dynamic-widget) and [Static Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#static-widget) in ArkTS widget overview.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/IEXPNVhWTsSjMQVLKMF24g/en-us_image_0000002828549575.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=9ED692092AA5ACA883A3C51E16DC36718BDCFB0D11E974E48BA13DC4E898E43F)
- Select a template and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/daf6_BkKR_-rk9DWzVeZ1w/en-us_image_0000002828669503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=A886A306E72F27F316598FBC9126709B11A72BACE8C8E135353139A106A50D03)
- Set **Language** to **ArkTS**, **Support dimension** to the desired widget size, and **Default dimension** to the default widget dimension. Then click **Finish** to create an ArkTS widget. You can refer to or modify the widget dimension in the [form_config.json](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file) file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/zBcD3YbNTAiz9-IuCUUiOQ/en-us_image_0000002800269620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A27E31B983E920A24230881F19D3D14811F1B209B3E3B5E349BD778B3655BB3)
  You are advised to name the widget based on the actual scenario. After an ArkTS widget is created, the following widget-related files are automatically added to the project directory: **EntryFormAbility.ets** (widget lifecycle management file), **WidgetCard.ets** (widget page file), and **form_config.json** (widget configuration file). You can enter the widget configuration information and click **Finish**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/xO1ieiQrQfywO9pM_E7lfg/en-us_image_0000002800109684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE8949E7C7A57D782280BDF5BDCC2C3285B1F8DEB81B249DBC970052770B7BBB)

#### Project Structure

**Figure 1** ArkTS widget project directory and related modules

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/427VbM67SFuMh8nWrHl72Q/en-us_image_0000002828549577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA5B4D4EAAFC7DF336799DD5ADD811D7DCD7DF49E5A9E14C5398E04D9C7FBF5F)

- [FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability): provides lifecycle callbacks invoked when a widget is created, destroyed, or updated.
- [FormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-formextensioncontext): provides context for FormExtensionAbilities. You can use the APIs of this module to start FormExtensionAbilities.
- [formProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider): provides capabilities such as obtaining widget information, updating widgets, and setting the widget update time.
- [formInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo): provides types and enums related to the widget information and state.
- [formBindingData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata): provides APIs for widget data binding. You can use the APIs to create a **FormBindingData** object and obtain related information.
- [Page layout (WidgetCard.ets)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-page-overview): provides the widget UI development capability based on ArkUI.
  - [General capabilities of ArkTS widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-page-overview#page-capabilities-supported-by-arkts-widgets): provide components, attributes, and APIs that can be used in ArkTS widgets.
  - [Capabilities exclusive to ArkTS widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-event-overview): include the **postCardAction** API used for interaction between the widget internal and the provider application and can be called only in the widget.
- [Widget configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration): includes FormExtensionAbility configuration and widget configuration.
  - Configure the FormExtensionAbility information under **extensionAbilities** in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file).
  - Configure **WidgetCard.ets** in the [form_config.json](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file) file under the **resources/base/profile/** directory.

#### Method 2: Creating a Standalone Package

#### Procedure

**1. Create a project.**

In DevEco Studio, create an application or atomic service project. Both types of projects support widget creation. For details about how to create a project, see [Creating a Project](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-create-new-project).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/QKE7KnpQT0yDwrmhXpbJCA/en-us_image_0000002800109682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0B3CA81630AA52C85754D33FCD22D6E94FBBB65115DE09056D8921FDAC43618)

The UI may be different in DevEco Studio of a different version.

**2. Create a widget.**

- Right-click the **entry** directory and choose **New** > **Service Widget** > **Dynamic Widget(Standalone)** from the shortcut menu. On the **Service Widget** menu, you can directly select **Dynamic Widget(standalone)** or **Static Widget(standalone)** to create a standalone package. After a widget is created, you can modify the widget type by setting the **isDynamic** parameter in the [form_config.json file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#fields-in-configuration-file) of the widget. If **isDynamic** is left empty or set to **true**, the widget is a [dynamic widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#dynamic-widget). If **isDynamic** is set to **false**, the widget is a [static widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#static-widget). After the static widget and dynamic widget are switched, the user interaction implementation needs to be modified. For details, see [Dynamic Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#dynamic-widget) and [Static Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#static-widget) in ArkTS widget overview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/U2e0hDC8TryE_nT9EVM_Ng/en-us_image_0000002828669505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=4320B288E09B640FCBF247B684191FBFF0558BE3590BD970178EB78220E507D6)

- Select a template and click **Next**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/uyx3IrY4QfOzwzotVVBixw/en-us_image_0000002828669503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AC502F5F2B81883DB2C73BB15EED3667FE1B92317C70E2386AAE56E76F10316)

- You can enter the widget configuration information and click **Finish**. After the widget is created, the entry package contains the application and widget backend capabilities, and the library package contains the widget UI capabilities. In the module.json5 configuration file of the entry module, the formWidgetModule field must be associated with the library module; conversely, the formExtensionModule field in the module.json5 of the library module must be linked to the entry module. This mutual association ensures the widget package and application bundle are properly connected. After the creation is complete, the configuration file is automatically generated and configured. You can also configure the file according to [widget configuration files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/SCdnYkXDTiq4-KANci5AbA/en-us_image_0000002800269622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=72EE7ADEBD9E6D3AE022E71A63E102FBD9EF0B707141A8E4D96CE3FB12B94ACC)

#### Project Structure

If a widget is created using a standalone widget package or a shared widget package, the project structure is different but the generated files are the same. For details about the files, see [Project Structure in a Shared Package](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-creation#project-structure).

**Figure 2** Project directory of a standalone widget package

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/TIPdmViXShyh5TFJOtYXNQ/en-us_image_0000002800109686.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=95D3A79963A0B41470F00086BB56D15955052A9161A4D758D84988CE545881AF)

The application package and widget package in a standalone widget package are two independent modules. Therefore, you need to ensure that the application package and widget package installed at the same time have the same version number.
