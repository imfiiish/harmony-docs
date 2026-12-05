---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-map
fileName: errorcode-map
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs"
updated: "2026-12-02 11:55:07"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1002600001 Internal System Error

**Message**

System internal error.

**Description**

An internal system error occurs.

**Possible causes**

An unknown error occurred.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600002 App Failed to Connect to Map Kit

**Message**

Failed to connect to the Map Kit server.

**Description**

The app fails to connect to Map Kit.

**Possible causes**

1. The device network is abnormal.
2. Map Kit is not connected during auto signing.

**Solution**

1. Check the network status of the device. Go to **Settings** > **Mobile network** > **Manage data usage** > **Network access**, tap the four dots in the upper right corner, find Map Kit among displayed system programs, and enable the network access permission for the app.
2. Clear the old certificate configuration, perform auto signing again, and configure **client_id** and the certificate fingerprint. Since HarmonyOS 5.0.2(14), refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-config-agc) for the configuration.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/ClHjIUfJR8CSu-JXKhk6XA/en-us_image_0000002800112370.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=C25207B73D1CC4C57E8EC0D06DD61D7AAF791443A82E499F61FFB7BDDA97EDAC)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/tvPBPFbjQBaqixS6VE8gNw/en-us_image_0000002828552263.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=055284B6236009618EB8A372A899F9610F2341C97F7EBD9B5A401DB8444330F1)
3. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600003 App Identity Verification Failed

**Message**

App authentication failed.

**Description**

The app identity verification failed.

**Possible causes**

1. **client_id** configured in the **module.json5** file of the project is different from that in AppGallery Connect.
2. The public key fingerprint in AppGallery Connect is empty or incorrect.
3. Identity verification timed out due to poor device network connection.
4. The public key fingerprint has not taken effect yet after configuration.
5. Map Kit has not been enabled before the profile is configured.
6. The debug certificate in AppGallery Connect does not match the local certificate due to multiple auto signing configurations.

**Solution**

1. Ensure that **client_id** configured in the **module.json5** file of the project is the same as that in AppGallery Connect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Y_KgZgabQdaCSnlNLBhpSQ/en-us_image_0000002828672197.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=8042792DF294EC7FF3342B841FBB6057DB7FD0F470A5CE7648B538FEB1D5B9E4)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/nHKhYcpARPWvreolOqxOQQ/en-us_image_0000002800272308.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=69A0AC156397E50A95DE7FE4A2DE5C7346471E7463ECD215CF7BE941F1B31C6E)
2. Regenerate the public key fingerprint ([automatically](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-signature-info-0000001628566748#section958212134217) or [manually](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-signature-info-0000001628566748#section2049119231438)), and then [configure the public key fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933) in AppGallery Connect.
3. Verify that the device network status is normal and try again.
4. Adjust the system time of the device forward by one day.
5. [Enable Map Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-config-agc#enabling-map-kit), [apply for a new debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-debugprofile-0000001914423102), and [manually sign the app](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
6. If the automatic signing certificates do not match, use one of the following methods to resolve the issue:
  Method 1: Use the locally generated CSR signature to generate a new debug certificate in AppGallery Connect, and then use the new debug certificate to generate a new fingerprint certificate.
  By default, the generated CSR file is stored in the path shown in the following figure, where the masked portion represents the user name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/j-5XA0HMTzOZPrcL-Z32fA/en-us_image_0000002800112372.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=566B0AAE359B041A17E1FFDA9D099D436619A7255AB85224ABD2CDA1F3AB9C93)
  Generate a debug certificate in AppGallery Connect using the generated CSR file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/XlVxmkjqRGWgufLOuqCFDQ/en-us_image_0000002828552265.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=591389C03E69AA78E78DB8E9C31F3808C79860DC2241FC7BF11D508AE1A6DFB2)
  Add a public key fingerprint and select the newly generated debug certificate. (Note: The map may not be displayed immediately after the configuration due to the authentication cache. To resolve this, try to clear the cache or adjust the device's system time one day later.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/EsaBtdDPTFGpcdwh3mG5OA/en-us_image_0000002828672199.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=45798C767E9159BCB935F07CC57A2DA9276E333CB7F2714F4D84EF1F30D7ECFF)
  Method 2: Delete the local automatic signing certificate and the debug certificate in AppGallery Connect, and regenerate a new auto-signature. A new debug certificate will be generated automatically. Then use the new debug certificate to generate a public key fingerprint.
  Delete the **signingConfigs** parameter from the **build-profile.json5** file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/1msPhGtWSPaXAS5_T7Rt_Q/en-us_image_0000002800272310.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=3703F8681497E41126B15AE3F3D3ABA98B27DFB22D4F81BCD886D0A518FF7D30)
  Delete all content from the **config** folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/o-Lb61nZQru0S4oCov638g/en-us_image_0000002800112374.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=11D9ADFC25D6F6C88CB971DF6401E25263FDFD5673C3FFB4C9CCCE65F2208A0B)
  Delete the debug certificate generated by automatic signing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/k2M_sjNYRaO2lD3eKtSztg/en-us_image_0000002828552267.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=56FC863013ADB2CA8B62BFC1FB40546A5191FBA8861EA72014FEDCB6037F8915)
  After existing certificates are deleted, generate a new automatic signature. The debug certificate is created synchronously. Then, use the new debug certificate to generate a new fingerprint. (Note: The map may not be displayed immediately after the configuration due to the authentication cache. To resolve this, try to clear the cache or adjust the device's system time one day later.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/-sw4xDnAT52TKLuzHWhU_w/en-us_image_0000002828672201.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=120C0A35A14A86AA51CEE0DCEFB3905B10793BBD039214F4C74347384BD71D49)
7. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600004 Map Kit Not Enabled for the App

**Message**

The Map permission is not enabled.

**Description**

Map Kit has not been enabled for the app.

**Possible causes**

1. Map Kit has not been enabled for the app.
2. **client_id** is not configured.

**Solution**

1. [Enable Map Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-config-agc#enabling-map-kit).
2. Configure **client_id**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/g40h_hznQ7OxApDR5MOYYA/en-us_image_0000002800272312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130637Z&HW-CC-Expire=31536000000&HW-CC-Sign=F945FE7CA9EB8545665C9A77BEA41898EF3F390DE32463AC052637B195DEE91F)
3. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600005 Network Unavailable

**Message**

The network is unavailable.

**Description**

The network is unavailable.

**Possible causes**

The network is unavailable.

**Solution**

Verify the network and try again, or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600006 API Call Quota Used Up

**Message**

The API call times exceed the quota.

**Description**

The API call quota is used up.

**Possible causes**

The API call quota is used up.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600007 API QPS Quota Used Up

**Message**

The API QPS exceeds the quota.

**Description**

The API QPS quota is used up.

**Possible causes**

The API QPS quota is used up.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600008 API in Arrears

**Message**

The API is in arrears.

**Description**

The API is in arrears.

**Possible causes**

The API is in arrears.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600009 No Pay-as-you-go Plan Subscribed for the API

**Message**

The API has not subscribed to any pay-as-you-go package.

**Description**

You have not subscribed to any pay-as-you-go plan for the API.

**Possible causes**

You have not subscribed to any pay-as-you-go plan.

**Solution**

[Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600010 Server Busy

**Message**

The server is busy. Please wait and try again.

**Description**

The server is busy.

**Possible causes**

The server is busy.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600011 Server Error

**Message**

Server error.

**Description**

An internal system error occurs.

**Possible causes**

1. There is a server error.
2. The network is unavailable.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600012 Country/Region Code Error

**Message**

The country code is not supported.

**Description**

The input country/region code is incorrect.

**Possible causes**

The country/region code is not supported.

**Solution**

Change the country/region code.

#### 1002600013 Unknown Routing Location

**Message**

The current routing location is unknown. Try again later.

**Description**

The current routing location is unknown.

**Possible causes**

Failed to obtain the routing location of the current device.

**Solution**

1. Verify that the device network connection is normal.
2. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600014 Failed to Start the Map App

**Message**

Failed to start the map app.

**Description**

The map app failed to be started.

**Possible causes**

The map app is not installed on the device, and the map download details page in AppGallery failed to be opened.

**Solution**

1. Search for and download the map app from AppGallery.
2. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600015 Heatmap ID Already Exists

**Message**

The heatmap ID already exists.

**Description**

The heatmap ID already exists.

**Possible causes**

The heatmap ID already exists.

**Solution**

Try another ID. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600017 The App Does Not Have Permission to Use the Map Signal Prediction Function

**Message**

The app lacks permission for the map signal prediction capability.

**Description**

The app does not have permission to use the map signal prediction function.

**Possible causes**

The app does not have permission to use the map signal prediction function.

**Solution**

Try to [enable the signal prediction capability](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-map-signal-line#enabling-the-signal-prediction-capability).

#### 1002600018 signalId in the Signal Line Already Exists

**Message**

signalId in the signal route already exists.

**Description**

**signalId** in the signal line already exists.

**Possible causes**

**signalId** in the signal line already exists.

**Solution**

Change the value of **signalId**. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600019 Route Length Exceeds the Maximum Limit of 200 km

**Message**

The route length exceeds the maximum limit of 200 km.

**Description**

The route length exceeds the maximum limit of 200 km.

**Possible causes**

The route length exceeds the maximum limit of 200 km.

**Solution**

Reduce the route length. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600020 Invalid Carrier

**Message**

Invalid carrier.

**Description**

Invalid carrier.

**Possible causes**

SIM card not found.

**Solution**

Verify the SIM card. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002600021 Unpredictable Route Signal

**Message**

The route signal is unpredictable.

**Description**

The route signal is unpredictable.

**Possible causes**

The line result cannot be predicted based on the passed longitude and latitude.

**Solution**

Verify the passed longitude and latitude data and call the [signal line](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addsignalline) API again.

#### 1002600999 Unknown Error

**Message**

Unknown error.

**Description**

An internal system error occurs.

**Possible causes**

An unknown error occurred.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002601001 Object to Be Operated Does Not Exist

**Message**

The object to be operated does not exist.

**Description**

The object to be operated on does not exist.

**Possible causes**

The object to be operated on does not exist.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002601002 Custom Map Style File Does Not Exist

**Message**

The custom map style file does not exist.

**Description**

The custom map style file does not exist.

**Possible causes**

1. The custom map style file does not exist.
2. The device network is unavailable.

**Solution**

1. Verify that the style ID exists in [Petal Maps Studio](https://developer.petalmaps.com/console/studio/).
2. Verify that the device network connection is normal.
3. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002601004 Incorrect Style Content Format

**Message**

The style content format is incorrect.

**Description**

The style content format is incorrect.

**Possible causes**

The style content format is incorrect.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002601005 Failed to Generate a Custom Component Icon

**Message**

Failed to generate the icon of the custom component.

**Description**

Failed to generate an icon for the custom component.

**Possible causes**

Failed to generate an icon for the custom component.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002602001 Departure Place or Destination Having No Home Country or Service Error

**Message**

The start and end points do not have home countries, or a service error occurred.

**Description**

The departure place or destination does not have country affiliation, or a service error occurs.

**Possible causes**

Invalid parameter.

**Solution**

Verify the departure place and destination and try again, or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1002602002 Cross-Region Route Planning Not Supported

**Message**

Cross-region route planning is not supported.

**Description**

Cross-region route planning is not supported.

**Possible causes**

Invalid parameter.

**Solution**

Ensure that the input departure place and destination are in the same region.

#### 1002602003 Number of Departure Places or Destinations Exceeds 100

**Message**

The number of start points or end points exceed 100.

**Description**

The number of departure places or destinations exceeds 100.

**Possible causes**

Invalid parameter.

**Solution**

Ensure that the number of departure places or destinations in the input parameter does not exceed the upper limit.

#### 1002602004 Linear Distance Between Two Points Exceeds the Upper Limit

**Message**

The linear distance between the start point and end point exceeds the upper limit.

**Description**

The linear distance between two points exceeds the upper limit.

**Possible causes**

Invalid parameter.

**Solution**

Check the input parameter and ensure that the linear distance between two points does not exceed the upper limit.

#### 1002602005 Departure Place, Destination, or Waypoint Does Not Support Navigation

**Message**

The start point, end point, or waypoint does not support navigation.

**Description**

The departure place, destination, or waypoint does not support navigation.

**Possible causes**

Invalid parameter.

**Solution**

Verify the input parameters.

#### 1002602006 Request Points Are Mapped to the Same Point on the Road

**Message**

The request point is mapped to the same point on the road.

**Description**

The request points are mapped to the same point on the road.

**Possible causes**

Invalid parameter.

**Solution**

Verify the input parameters.

#### 1002603001 Empty Result

**Message**

Zero result.

**Description**

An empty result is returned.

**Possible causes**

Invalid parameter.

**Solution**

Verify the input parameters.

#### 1022100001 Map Controller to Be Operated Does Not Exist

**Message**

The map controller to be operated does not exist.

**Description**

The map controller to be operated on does not exist.

**Possible causes**

The map controller to be operated on does not exist.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).
