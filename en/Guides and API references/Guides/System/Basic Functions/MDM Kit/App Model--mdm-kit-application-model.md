---
title: "App Model"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-application-model
fileName: mdm-kit-application-model
lang: en
section: "Guides and API references > Guides > System > Basic Functions > MDM Kit"
updated: "2026-12-02 11:52:46"
---
# App Model

#### Overview

An app model is the abstraction of capabilities required by an app. It provides components and mechanisms required for running the app. By adhering to a unified model, you can streamline app development, making it more efficient and straightforward.

#### About EnterpriseAdminExtensionAbility

The [EnterpriseAdminExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-term#enterpriseadminextensionability) component is a mandatory component of an [MDM app](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-term#mdm-app). When developing an MDM app, you need to define an [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability) component of the [EnterpriseAdminExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability) type to activate the MDM app. Once activated, this component exists as an independent background process.

#### Process Model

The process model of an MDM app inherits from that of a regular app. Building on the regular app model, an MDM app includes an additional independent **EnterpriseAdmin** process. When the **EnterpriseAdminExtensionAbility** component of the MDM app is activated, the **EnterpriseAdmin** process is created. As the background process of the device administrator app, the **EnterpriseAdmin** process is used to receive callbacks for events such as MDM app activation and deactivation. The lifecycle of the **EnterpriseAdmin** process is independent of the main process and is managed by the system instead. The way the **EnterpriseAdmin** process lifecycle is [managed](#enterpriseadminextensionability-capability-differences-after-activation) varies based on how the **EnterpriseAdminExtensionAbility** component is activated.

**Figure 1** MDM app process model

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/6hQ0itSEQZ-bsbDQQlMmvw/en-us_image_0000002800109900.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3EC22A01F622273351673EA8299B6DDD76C299A1D083D45996B44E4DFAD499C)

#### EnterpriseAdmin Process Lifecycle

After activation, the Admin component runs in an independent process and supports system state change callbacks. It resides in a process separate from the app's main process, and its startup and shutdown are managed by the [EDM](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-term#enterprise-device-manager-edm) service. The Admin process can continue running even when the app is in the background.

**Figure 2** MDM app in foreground and activated state

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/jOUcw-X7T3iYsQJsERSFig/en-us_image_0000002828549795.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA03CADAFBDADDC3EDE13DE2D363D83651067185CDB0315562C3584E346B0252)

**Figure 3** MDM app foreground process and EnterpriseAdmin process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/3ORWoX_ZSOWk3nzTRUQpng/en-us_image_0000002828669723.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA85F731373D9649F7F4AB8BA517C0EA030E043AE6FE155AE73DE856863644AA)

**Figure 4** EnterpriseAdmin process running when the MDM app main process is stopped

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/oiFetQMrRl6GM2G1O9s9Ng/en-us_image_0000002800269838.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A4E906BE7BD4B091019CBFA9518E312C066FBBA1606DFBCE3783721A14F888D)

**Figure 5** EnterpriseAdmin process supporting system event callbacks

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/VvFoqDPXSaSrF31qAeQB1g/en-us_image_0000002800109902.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=58D9B324F5F50BF2EBD670D40BDD2560133D65DFDF7DE876E6C63670F5600B75)

- **onAdminEnabled**: called when the **EnterpriseAdminExtensionAbility** component of the MDM app is activated.
- **onAdminDisabled**: called when the **EnterpriseAdminExtensionAbility** component of the MDM app is deactivated.
- **onAppStart**: called when an app is started. The callback contains the app bundle name and can be received only after the **MANAGED_EVENT_APP_START** event is registered using the [adminManager.subscribeManagedEventSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagersubscribemanagedeventsync) API.
- **onAppStop**: called when an app is stopped. The callback contains the app bundle name and can be received only after the **MANAGED_EVENT_APP_STOP** event is registered using the [adminManager.subscribeManagedEventSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagersubscribemanagedeventsync) API.
- **onBundleAdded**: called when an app is installed. The callback contains the app bundle name and account ID, and can be received only after the **MANAGED_EVENT_BUNDLE_ADDED** event is registered using the [adminManager.subscribeManagedEventSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagersubscribemanagedeventsync) API.
- **onBundleRemoved**: called when an app is uninstalled. The callback contains the app bundle name and account ID, and can be received only after the **MANAGED_EVENT_BUNDLE_REMOVED** event is registered using the [adminManager.subscribeManagedEventSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagersubscribemanagedeventsync) API.
- For more event callbacks, see [ManagedEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#managedevent).

#### EnterpriseAdminExtensionAbility Capability Differences After Activation

The capabilities of the **EnterpriseAdminExtensionAbility** component vary depending on the activation API used, which can be [adminManager.enableDeviceAdmin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagerenabledeviceadmin23), and [adminManager.startAdminProvision](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagerstartadminprovision15). For details, see the following table.

| Feature | SDA | DA | BDA |
| --- | --- | --- | --- |
| Uninstallation prevention | Users are not allowed to uninstall the app. | By default, users can uninstall the app. | Uninstallation is prohibited. |
| MDM Management API Call Permission | Supports all public management APIs | Supports all public management APIs | Supports APIs that can be called after applying for the **ohos.permission.PERSONAL_MANAGE_RESTRICTIONS** permission |
| Number of supported roles | Up to 1 | Up to 10 | No limit |

1. A BDA cannot coexist with other Admin roles.
2. A maximum of 10 SDAs and DAs can coexist in total. An SDA can manage other DA apps (activate/deactivate), whereas a DA can only manage the device and cannot manage other DA apps. When an MDM app is activated as an SDA, it has the capability to manage other DAs. It can activate other DA apps by calling the [adminManager.enableDeviceAdmin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagerenabledeviceadmin23) API, or deactivate other DA apps by calling the [adminManager.disableDeviceAdmin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager#adminmanagerdisabledeviceadmin23) API.

#### Authorization Principles of Management APIs

The **EnterpriseAdminExtensionAbility** component of an MDM app can take effect only after being authorized by the enterprise. Specifically, the enterprise needs to call the MDM Kit API to activate this component. Before this operation, the component is only in the declared state and does not have actual capabilities. After the component is activated, any process of the MDM app can call the MDM management APIs.

#### API Permission Verification Mechanism

MDM management APIs verify access permissions via [ACL authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-concepts-in-the-permission-mechanism) and also verify the activation status and activation type of the **EnterpriseAdminExtensionAbility** component. The preceding three conditions must be met when the MDM app invokes the MDM management APIs. Otherwise, the error code [9200001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager#section9200001-deviceadmin-not-enabled), [201](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied), or [9200002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager#section9200002-permission-denied) is displayed.

**Figure 6** EDM verification logic

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/VySV2pQhTMaLOzVzD0f19Q/en-us_image_0000002828549797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=A450ED4956CD450E78461F8E2EB9E99D9FF583CFE10044D1F7B93E211CEFB8B3)
