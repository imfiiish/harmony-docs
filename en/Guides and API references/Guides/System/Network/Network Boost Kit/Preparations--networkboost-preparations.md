---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-preparations
fileName: networkboost-preparations
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit"
updated: "2026-12-02 11:52:41"
---
# Preparations

#### Requesting Permissions

#### Scenario

Before using Network Boost Kit capabilities, check whether you have obtained corresponding permissions for your app. If your app has not been granted some permissions, you need to declare these permissions.

Specifically, Network Boost Kit requires the following permissions:

**ohos.permission.GET_NETWORK_INFO**: allows your app to request device network information.

**ohos.permission.INTERNET**: allows your app to access the Internet.

**ohos.permission.LINKTURBO**: allows your app to use the multi-network concurrency capability for network acceleration. APIs related to network handover require this permission. Request it only when necessary.

You must manually configure the preceding permissions before using the kit. For details, please refer to [Procedure](#procedure).

The **ohos.permission.LINKTURBO** permission is a restricted ACL permission that requires special configuration and request. For details, please refer to [Configuring Signature Information](#configuring-signature-information) and [Requesting a Restricted ACL Permission](#requesting-a-restricted-acl-permission).

#### Procedure

Configure the required permissions in the **module.json5** file in **entry/src/main**. The sample code is as follows:

```
{
  "module": {
    "requestPermissions": [
      {
        "name": "ohos.permission.GET_NETWORK_INFO"
      },
      {
        "name": "ohos.permission.INTERNET"
      },
      {
        "name": "ohos.permission.LINKTURBO"
      }
    ]
  }
}
```

#### Preparations for C API Development

In addition to the aforementioned permission configuration, when using the C API, you also need to set the dynamic library path and header file path in **CMakeLists.txt**, and then link to them.

If the compilation target is **entry**, add the following commands:

```
target_include_directories(entry PUBLIC ${HMOS_SDK_NATIVE}/sysroot/usr/include)
target_link_directories(entry PUBLIC ${HMOS_SDK_NATIVE}/sysroot/usr/lib/aarch64-linux-ohos)
target_link_libraries(entry PUBLIC libnetwork_boost.so) # Link to **libnetwork_boost.so** and other depended SO files.
```

#### Configuring Signature Information

- In the debugging phase, you need to [request a debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual#section294112511046), [register a device](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937), and [request a debug profile file and add permission information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual#section201901445352) in AppGallery Connect, and then [configure a debug signature](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing). You can also use DevEco Studio to automatically sign your app. During the automatic signing process, DevEco Studio requests restricted permissions from AppGallery Connect. For details, please refer to [Signing Your App/Service Automatically](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-auto).
- In the release phase, for versions earlier than API version 26.0.0 Beta1, you need to [request a release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729), [request a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090), and then [configure signature information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section945904791115). For API version 26.0.0 Beta1 and later, the process has been simplified and you do not need to perform the preceding operations.

#### Requesting a Restricted ACL Permission

1. When [requesting a debug profile file and add permission information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual#section201901445352) or [requesting a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090), the fourth step is mandatory. Set **Permissions to request** to **Restricted ACL permissions** and click **Select**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/gJB3xq8qRl6TIxoe5pQt5Q/en-us_image_0000002800109866.png?HW-CC-KV=V1&HW-CC-Date=20261205T130438Z&HW-CC-Expire=31536000000&HW-CC-Sign=C46795E4311B0C5880A09928B77F0D98559F899F042D7A7C42C3A76EE1B585B9)
2. Enter **ohos.permission.LINKTURBO** in the search box, find and select the required permission, and click **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/HlxLgpcMQV2iTUwAs-6AVw/en-us_image_0000002828549761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130438Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D411C980792A6A48E369D60AB11A4DC997961910493F205C733403FA400D444)
3. Enter the request reason based on your actual service requirements and submit the request. The request will be replied within one working day. You can view the request status in the [interaction center](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/interactive).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/v0HPohIASX2fEHFIYNPF-w/en-us_image_0000002828669689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130438Z&HW-CC-Expire=31536000000&HW-CC-Sign=9436C02DA0B87C1D1315E9392E510B5045D2DC25AAD566B0659819D1D294E6D5)
4. After the permission request is approved, view the permission on the **Obtained** tab page. Select the permission and click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/ljhJL4muQ3Wkq-c-SCDGWw/en-us_image_0000002800269804.png?HW-CC-KV=V1&HW-CC-Date=20261205T130438Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DBBE895DD6B8D99F6D99F81C1CDB83BFE81FA9DA838B8601FF5576613EF82D8)
5. Select the permission and click **Add** to generate a new profile. Download the profile and use it to replace the old one by referring to [Signing Your App/Atomic Service Manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
6. Add the **ohos.permission.LINKTURBO** permission to the **requestPermissions** node in the **module.json5** file of the **entry** module in your project.

```
"requestPermissions": [{
  "name": "ohos.permission.LINKTURBO"
}]
```
