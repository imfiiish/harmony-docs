---
title: "Package Parsing Error Codes (HarmonyOS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-harmonyoserror-0000001651912985
fileName: agc-help-harmonyoserror-0000001651912985
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App"
updated: "2025-12-19 09:28:08"
---
# Package Parsing Error Codes (HarmonyOS)

| Error Code | Description |
| --- | --- |
| [4](#section41711618142212) | Failed to parse the package due to an unknown error. |
| [5](#section136994103916) | The package is invalid because the default widget does not meet the requirements. |
| [6](#section6553743182616) | The package is invalid because the preload module is missing. |
| [7](#section1871213181318) | The package is invalid because the size of a single module exceeds 2 MB. |
| [8](#section7164134210176) | The size of the package exceeds 10 MB. |
| [9](#section148217589452) | The package is invalid because the package it depends on is missing. |
| [10](#section2086842812912) | This atomic service uses the FA model. For each device type under this model, non-**entry** modules are not allowed. |
| [11](#section547210454590) | This atomic service has multiple **entry** packages for a device type, but only one **entry** package is allowed. |
| [12](#section107311321314) | The device types **default** and **phone** coexist. |
| [13](#section18620175313118) | The widgets and snapshots in the package do not meet the requirements. |
| [991](#section522814356119) | Invalid package. |
| [992](#section442713131409) | The value of **bundleName** parsed from the package is different from that set when the app was created, or the names of involved HAPs are not the same. |
| [993](#section411361491513) | Invalid profile. |
| [994](#section55571444111815) | The package does not exist. |
| [995](#section28731916131914) | The package you uploaded is not a HarmonyOS package with the file name extension **.app**. |
| [996](#section451313022017) | Failed to parse the package due to an unknown error. |
| [997](#section1540918345214) | The value of **bundleName** does not match the app. |
| [998](#section119539282225) | The uploaded package does not support the selected devices. |
| [999](#section1070911435820) | The profile type used by the uploaded HarmonyOS app package is incorrect. |
| [1000](#section398483472215) | The profile used by the uploaded HarmonyOS app package has expired. |
| [1001](#section978083841415) | The profile used by the uploaded HarmonyOS app package does not match the certificate. |
| [1002](#section19581135113242) | The certificate used by the uploaded HarmonyOS app package has expired. |
| [1003](#section10481327162515) | The certificate used by the uploaded HarmonyOS app package has not taken effect. |
| [1004](#section171765268175) | An app with the same value of **bundleName** has been created. |
| [1005](#section18930122814159) | The certificate is invalid. |
| [1006](#section198611418596) | The HAP is too large. |
| [1007](#section1952518372219) | The version number of the submitted HarmonyOS app is earlier than the version number of **shell.apk** in the package. |
| [1008](#section18456115412192) | The associated Android app is incorrect. |
| [1009](#section987716513309) | Either **appId** or **packageName** of the Android app bound to the atomic service is missing. |
| [1010](#section173771558696) | The package is not an atomic service package. |
| [1011](#section155891636152314) | The package is not a HarmonyOS app package. |
| [1012](#section29751125115) | The HAPs in the package are of different types. |
| [1014](#section10817404215) | The HAP has not been signed. |
| [1015](#section1861774891113) | The compressed package format failed the security check. |
| [1021](#section1085811317811) | The API version of the uploaded test package is earlier than 10. |
| [1023](#section175895334146) | Custom encryption is not supported. |
| [1026](#section2411121513314) | The package type does not match the app type. |
| [7011](#section2358106152115) | The **shell.apk** file is missing. |
| [7012](#section1052452141510) | Failed to read **shell.apk**. |
| [7013](#section7101234183312) | The permission list in **shell.apk** exceeds the upper limit. |
| [7014](#section9225124218158) | The permissions configured in the package are inconsistent with those requested by the profile. |
| [7015](#section181164618193) | The package cannot be released. |
| [7017](#section154421017114817) | The version of the profile in the package does not meet requirements. |
| [7021](#section17113329141212) | System error. |
| [7022](#section1936943132217) | The package cannot be released on AppGallery. |
| [7023](#section198231451111115) | The package cannot be released on AppGallery. |
| [7024](#section18589194601117) | The package cannot be released on AppGallery. |
| [9999](#section182629567266) | API call validation failed for your atomic service. |
| [205389875](#section17549193542712) | The uploaded CSR file is invalid. |

#### Error code 4: Failed to parse the package due to an unknown error

This problem is caused by an unknown error during package parsing. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 5: The package is invalid because the default widget does not meet the requirements

Each atomic service must have only one default widget per device type, and this default widget can only be placed in the **entry** package.

Check whether the **isDefault** field set for each device type in your package meets the following specifications. If not, modify the setting as required and re-package the atomic service.

- For an atomic service adopting the stage model: There must be only one isDefault whose value is set to true in src/main/resources/base/profile/form_config.json of the entry package, and isDefault in src/main/resources/base/profile/form_config.json of other modules must be set to false.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.67940513900108458239632705926153:50001231000000:2800:59FDD7FCD99180736FA9826777503A004C4236A5C84BC4BFD0B3682AE756F82B.png)
- For an atomic service adopting the FA model: There must be only one isDefault whose value is set to true in the src/main/config.json file of any module.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.28844406576625840314466614235242:50001231000000:2800:BE922A1EE9A71B900896C128C9A0D610C02F0079F7DD765360D3287E6C2351EA.png)
- If there is no isDefault in the mentioned files, the default widget has not been created. In this case, create a default widget by right-clicking any file under entry and choosing New > Service Widget from the shortcut menu.

#### Error code 6: The package is invalid because the preload module is missing

This error occurs because the package lacks the preload module. Add the preload module and upload the package again. For details, please refer to [Preloading](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-preparing-for-loading).

#### Error code 7: The package is invalid because the size of a single module exceeds 2 MB

For an atomic service that adopts the stage model, its package must meet the following requirements:

- The size of each module of any type in your APP package cannot exceed 2 MB.
- The total size of a module and the Harmony Shared Packages (HSPs) it depends on via the dependency mechanism is 2 MB at most.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.87941849606509894212709253438083:50001231000000:2800:DA8B9CE8B9D13993AC2461149AFDD013C8879E210527605EC31B70FC8061FD23.png)
  **If an HSP is required by both an entry package and subpackages, it is only counted in the size of the entry package and not again in the subpackages.** For example, if an atomic service contains an **entry** package and subpackage 1, the **entry** package depends on HSP 1 and HSP 2, and subpackage 1 depends on HSP 1 and HSP 3, then the size of the **entry** package = **entry** package itself + HSP 1 + HSP 2, and the size of subpackage 1 = subpackage 1 itself + HSP 3.

Check whether your atomic service package meets the preceding requirements. If not, delete invalid resources, re-package the atomic service, and upload the new package.

#### Error code 8: The size of the package exceeds 10 MB

Check whether your package meets either of the following requirements:

- For an atomic service adopting the FA model: The size of each HAP is 10 MB at most.
- For an atomic service adopting the stage model: The total size of all modules for a device type of an atomic service is 10 MB at most.

If your package fails to meet the requirement, delete invalid resources, re-package the atomic service, and upload the new package.

#### Error code 9: The package is invalid because the package it depends on is missing

This error occurs because a dependency is configured for the atomic service, but AppGallery Connect cannot find the package that your package depends on. Add the missing package and upload your package again.

#### Error code 10: This atomic service uses the FA model. For a device type under this model, non-entry modules are not allowed

For an atomic service adopting the FA model, there can be only one **entry** package for a device type of the atomic service. Therefore, delete non-**entry** modules and upload the package again.

#### Error code 11: This atomic service has multiple entry packages for a device type, but only one entry package is allowed

Only one **entry** package is allowed for a device type of an atomic service. Delete unnecessary **entry** packages and try again.

#### Error code 12: The device types default and phone coexist

This error occurs because the **deviceTypes** field is set to **default** and **phone** at the same time in the **module.json5** file for a module in the package. Delete **default** and upload the package again.

#### Error code 13: The widgets and snapshots in the package do not meet the requirements

For an atomic service with API version 11 or later, if its package contains widgets, the package must also contain snapshots of the same dimensions as the widgets, and the numbers of widgets and snapshots must be the same. For example, if the package contains three widgets whose dimensions are 1 x 2, 2 x 2, and 2 x 4, three snapshots whose dimensions are 1 x 2, 2 x 2, and 2 x 4 must be also provided.

This error will occur if the preceding requirements are not met. In this case, go to the **EntryCard** directory where the snapshots are stored, make modifications, and upload the package again. For details about how to create an atomic service widget, please refer to [Creating an Atomic Service Widget](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-create-page).

#### Error code 991: Invalid package

The possible cause is that the package has not been signed. Ensure that a signature file is used in compiling your app package, and you have signed it correctly. Also, avoid unpacking the package and then manually re-packing it, as this may result in an invalid signature.

#### Error code 992: The value of bundleName parsed from the package is different from that set when the app was created, or the names of involved HAPs are not the same

Locate and rectify the fault, and then try again. The possible causes are as follows:

- The value of bundleName contained in your package is inconsistent with that in AppGallery Connect.
  - For the stage model: Ensure that the value of bundleName in the AppScope/app.json5 file of the project is the same as the package name displayed on the App information page of AppGallery Connect.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.74583953281816413860241091951976:50001231000000:2800:FDD2FEA74226E056CC73E390E26E5480F8EDC96852949303354EEC0A26E26754.png)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.80641383814676377601883963367225:50001231000000:2800:3954BEAD85A78EB242417C1027434FAD93230349A901EA242A0A49E275C95306.png)
  - For the FA model: Ensure that the value of bundleName in the src/main/config.json file of each HAP in the project is the same as the package name displayed on the App information page of AppGallery Connect.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.12966225016876324227023502915036:50001231000000:2800:07CDE0D49326EA920A2195398C1CBC408C8A6BC7939A8160A685E3DBE3DA7C1B.png)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.26870159529139713426367524655165:50001231000000:2800:684A2D9D3EEA7A053C01AC666602E2B6659547B3FDCE498BFE0B7310F9A66F67.png)
- The names of different HAPs in the package are different. This problem occurs only in projects that adopt the FA model.
  Ensure that the value of **bundleName** in the **src/main/config.json** file of each HAP is the same.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.91968416819576441995297569381684:50001231000000:2800:F2FBE0A27EB1E948F1B839939540AEA21134E75F3A8FA7DCAE901FAE790F153F.png)

#### Error code 993: Invalid profile

The possible causes are as follows:

- Cause 1: The profile used by the package has been deleted. That is, no profile of the app is displayed on the Certificates, app IDs, and profiles > Profiles page. You need to request a release profile again and upload the package again after modification.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172806.98257030524982066418298419295547:50001231000000:2800:24592C7B6E9144639C507A7020DEE47C22BA5242CFE4561A9B9C1E1FBD8E15F5.png)
- Cause 2: The release profile in the package does not belong to the app to be released. This is usually because the profile of another app is downloaded or used.
  For example, if the profile for HarmonyA is downloaded and added to the package of HarmonyB, an error will occur when you upload the package of HarmonyB for release.

- Cause 3: The profile used by the package is invalid.
  1. Go to Certificates, app IDs, and profiles > Profiles, find your app profile, and check whether the profile is invalid.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.08028676243947999572865438747259:50001231000000:2800:A8E22F69BDDD48D8C33DD938193D74C4004174A44EC813DD5680EA565219306F.png)
  2. If the profile is invalid, click View in the Operation column to check the status of the certificate to which the profile belongs.
    - If the certificate has been deleted, the profile becomes invalid. Delete the invalid profile, request a new release certificate and a new release profile, and upload the package again.
      ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.63774673673720441634152219123307:50001231000000:2800:8B1B850DE914674E43C9687C971CF43FB2D1C34B9D3B4E98280871F1F828B28A.png)
    - If the certificate has expired, the profile becomes invalid. Delete the certificate and profile, request a new release certificate and a new release profile, and upload the package again.
      ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.09450787574654521850620292844452:50001231000000:2800:73203F9E915C92343E9C757A0ECFEA7FFAF9EC0DF202F05FCB2DEF38F3105E8F.png)
- Cause 4: The package is automatically signed. Use the release profile to manually sign the package.

#### Error code 994: The package does not exist

This problem is caused by a package download error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 995: The package you uploaded is not a HarmonyOS package with the file name extension .app

This error indicates that an incorrect type of package has been uploaded. The file name extension must be .app for a HarmonyOS app or atomic service package. Re-upload the package after making modifications.

#### Error code 996: Failed to parse the package due to an unknown error

This problem is caused by an unknown error during package parsing. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 997: The value of bundleName does not match the app

This error indicates that the value of

bundleName

declared in your package is inconsistent with that in AppGallery Connect. Locate and rectify the fault, and try again.

- For the stage model: Ensure that the value of bundleName in the AppScope/app.json5 file of the project is the same as the package name displayed on the App information page of AppGallery Connect.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.05204885376799044165200834917841:50001231000000:2800:DD252AFCD84B16180C33265FAC921C71C715E069286A3A6B35E16397586A1B0D.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.20138856367008859086156249791221:50001231000000:2800:E036D7EF33F0DAF239F5B43675F317A307A91C62F2D873D0483F0BC27BD50DE2.png)
- For the FA model: Ensure that the value of bundleName in the src/main/config.json file of each HAP in the project is the same as the package name displayed on the App information page of AppGallery Connect.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.99440017219667839677146064933996:50001231000000:2800:20F3DE228A29BEA3F7C2CBCDCF5C81B1882C2EA16C43864AC5C9D0F0F6E5F523.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.12799784073084938780285666205275:50001231000000:2800:010DE8E5C6CB67619E00E1A15B25A822F0A5ED35752C34FE3BBD22B2656AA18B.png)

#### Error code 998: The uploaded package does not support the selected devices

This error indicates that the package you uploaded does not support the devices selected in AppGallery Connect for the app. Change the device types declared in the package, or change the supported device types on the **App information** page of AppGallery Connect.

#### Error code 999: The profile type used by the uploaded HarmonyOS app package is incorrect

The possible cause is that your package is using a debug certificate and a debug profile. To formally release your app on AppGallery, use a [release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releasecert-0000001946273961) and a [release profile](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releaseprofile-0000001914714796). Replace the certificate and profile with correct ones and upload the package again.

#### Error code 1000: The profile used by the uploaded HarmonyOS app package has expired

This error indicates that the release profile you have requested in AppGallery Connect has expired. Request a new profile and use it to recompile the package.

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Profiles.
3. Find the release profile that has expired and click Delete.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.44594789989622201517522332062167:50001231000000:2800:B79CFC236D07DE5DBCE15B23EB53C51052F92F4BD26FA443B021786B29DEBBF9.png)
4. Request a new release profile.
5. In DevEco Studio, configure new signing information to compile a new package.
6. Upload the new package to AppGallery Connect.

#### Error code 1001: The profile used by the uploaded HarmonyOS app package does not match the certificate

This error occurs when the release certificate contained in the HarmonyOS app package is different from that in the release profile. Ensure that the release certificate that you use to package your app in DevEco Studio is the same as that used for requesting a release profile.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.78994901814681291270066708641322:50001231000000:2800:531A7EA47A5529687CB05AD7CA281A214A8211BC768B467FE5B77F4BF274D37E.png)

#### Error code 1002: The certificate used by the uploaded HarmonyOS app package has expired

This error indicates that the release certificate you requested in AppGallery Connect has expired. Request a new certificate and profile and use them to recompile the package.

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates, select the expired certificate, and click Revoke.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.57615238472972720701759397549943:50001231000000:2800:4D974205A187E412DA4E1A8AB93F569C27039E379707BC1BD34BE4B4AB754338.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.52443078310752362454940921544624:50001231000000:2800:DDAB4362DE4A893AF2347A6CFA5B97E757AAEB57D9FF504A8D96DAC1624B480F.png)
3. Request a new release certificate and a new release profile.
4. In DevEco Studio, configure new signing information to compile a new package.
5. Upload the new package to AppGallery Connect.

#### Error code 1003: The certificate used by the uploaded HarmonyOS app package has not taken effect

This error indicates that the certificate used by the package has not taken effect. Check whether the certificate is effective.

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates and download the certificate you are using.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.08792334089174043262623168742527:50001231000000:2800:BA765916DA54E1353A7D8A1BB30EA7E7FC0C2A7561399457D02053C43E685663.png)
3. Open the certificate and check its validity period.

#### Error code 1004: An app with the same value of bundleName has been created

This error indicates that the value of **bundleName** declared in your uploaded package has been used by another app. Change the value of **bundleName**. If you find any infringement or piracy, file a complaint by [submitting a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### Error code 1005: The certificate is invalid

The possible causes are as follows:

- Cause 1: The certificate used by the package has been deleted.
  Find your app profile on the **Certificates, app IDs, and profiles** > **Profiles** page, and click **View** in the **Operation** column to view the status of the certificate to which the profile belongs. If the certificate has been deleted, the profile also becomes invalid.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.48093989310780433901249330236853:50001231000000:2800:B1C89C5C026CF8DFF466269A16229561C668F48D4E5B31132D1E7364E27EB7AE.png)
  Delete the invalid profile, request [a new release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releasecert-0000001946273961) and [a new release profile](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releaseprofile-0000001914714796), and upload the package again.
- Cause 2: The certificate used by the package has been revoked.
  1. Go to Certificates, app IDs, and profiles > Profiles, find your app profile, and check whether the profile has been revoked. If the status is Revoked, click **View** in the **Operation** column and record the name of the certificate associated with the profile.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.73114593614720114215365817784775:50001231000000:2800:AD0742806FE9B73EF2A86BA273851F54B1ED584011B445919E11F1C0B376FA58.png)
  2. Go to Certificates, app IDs, and profiles > Certificates, find the certificate associated with the profile, and view the certificate status. A revoked certificate causes the associated profile to be revoked as well.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.77393493332325710942995813366231:50001231000000:2800:2B5DF535319C7F3CCEE65EA747427BC405189EB6FE22A5A82B4B662463D501B1.png)
  3. Delete the certificate and profile that have been revoked, request a new release certificate and a new release profile, and upload the package again.

#### Error code 1006: The HAP is too large

This error indicates that the size of an HAP in the package does not meet requirements. Re-upload the package after making modifications. The requirements are as follows:

- The maximum size of an HAP is 4 GB for mobile phones, tablets, and PCs/2-in-1 devices, 2 GB for smart watches and Vision devices, and 20 MB for sports watches.
- For a HarmonyOS app package that supports only one device type, the size of an HAP cannot exceed the upper limit supported by that device type. For example, if a HarmonyOS app package supports only sports watches, the size of the HAP cannot exceed 20 MB.
- For a HarmonyOS app package that supports multiple device types, if an HAP in the APP package supports a single device type, the size of the HAP cannot exceed the upper limit supported by that device type. If an HAP in the APP package supports multiple device types, the size of the HAP cannot exceed the smallest upper limit supported by these device types.

#### Error code 1007: The version number of the submitted HarmonyOS app is earlier than the version number of shell.apk in the package

The HarmonyOS package version of the HarmonyOS app (hybrid) cannot be earlier than the version number of **shell.apk** in the package. Otherwise, the package upload will fail. Re-upload the package after making modifications.

#### Error code 1008: The associated Android app is incorrect

This error occurs because the ID of the Android app bound to the package is different from that of the Android app bound when the profile was requested in AppGallery Connect. Re-upload the package after making modifications.

#### Error code 1009: Either appId or packageName of the Android app bound to the atomic service is missing

When an atomic service is bound to an Android app, the **appId** and **packageName** fields of the Android app must exist at the same time. Re-upload the package after making modifications.

#### Error code 1010: The package is not an atomic service package

This error indicates that an incorrect type of package has been uploaded. You need to upload an atomic service package, instead of a HarmonyOS app package.

Perform the following operation for troubleshooting:

- When the SDK API version is earlier than 9: Check whether the installationFree field in src/main/config.json of each module is set to true.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172807.58643825440258997825254576456357:50001231000000:2800:7645CB84A18B63F5C66403571C6918ABEAEEB9039898BD7BBC47D0029D86EC92.png)
- When the SDK API version is 9 or later:
  - For the FA model: Check whether the installationFree field in src/main/config.json of each module is set to true.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.63941162558252923993088150978767:50001231000000:2800:B54581C8D06CBDEC02875E3B413751DCBA72405D2C0A4080683CD7FCA1136F0E.png)
  - For the stage model: Check whether the bundleType field in AppScope/app.json5 is set to atomicService. (If bundleType does not exist in the file, then the app is regarded as an app by default.)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.87050651641028094509668590854900:50001231000000:2800:56D0A3C6EAA9339DA3A779501973F660628FB605B739CAE8CFAC7ED74305E27E.png)

#### Error code 1011: The package is not a HarmonyOS app package

This error indicates that an incorrect type of package has been uploaded. You need to upload a HarmonyOS app package, instead of an atomic service package.

Perform the following operation for troubleshooting:

- When the SDK API version is earlier than 9: Check whether the installationFree field in src/main/config.json of each module is set to false.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.07640383434918243889392115584545:50001231000000:2800:2B11B371A0DF402C7A020AA815BD8F5BAFDF52261663ACE73D4AF303CE1C646B.png)
- When the SDK API version is 9 or later:
  - For the FA model: Check whether the installationFree field in src/main/config.json of each module is set to false.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.74731845146484190666278416871008:50001231000000:2800:5A5904235C95DFD95E5125DF7E15D999E1CCA849538CE6D5F1CB8382E518D25F.png)
  - For the stage model: Check whether the bundleType field in AppScope/app.json5 is set to app. (If bundleType does not exist in the file, then the app is regarded as an app by default.)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.21175956392755889980970920894396:50001231000000:2800:EB6B14844A7355DCB7A010015EB3BC0414DA05CC2744E8F2AE1D86116B7230D2.png)

#### Error code 1012: The HAPs in the package are of different types

This error implies that the types of HAPs in your uploaded package are inconsistent.

The types of HAPs in a package must be consistent, either all installation-free (for an atomic service) or all non-installation-free (for a HarmonyOS app).

Perform the following operation for troubleshooting:

- When the SDK API version is earlier than 9: Check whether the value of installationFree in the src/main/config.json file of each module is consistent. For a HarmonyOS app, the value should be false; for an atomic service, the value should be true.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.31151416947255230975203124157161:50001231000000:2800:3F37D1888C661F3490CE5180ED2123D7A43246666B4DE0BB862548620E84977C.png)
- When the SDK API version is 9 or later:
  - For the FA model: Check whether the value of installationFree in src/main/config.json of each module is consistent. For a HarmonyOS app, the value should be false; for an atomic service, the value should be true.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.00621611617198307560366202908065:50001231000000:2800:CCD95F4BBE58D873CAD3C4B100C09BA99AC67A1A9FCA6394608846E01B6FA481.png)
  - For the stage model: The app project type depends on the value of bundleType in the AppScope/app.json5 file (app for a HarmonyOS app and atomicService for an atomic service). Therefore, for the stage model, the HAP type inconsistency problem does not exist.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.42861855598023837157578154077605:50001231000000:2800:C72BDA1C94F7E6F79DA6917CC5AE0F8E1B00F3D02D0A7D327BE868B6DDCBA311.png)

#### Error code 1014: The HAP has not been signed

This error occurs because the HAP has not been signed. Ensure that a signature file is used during the compilation.

#### Error code 1015: The compressed package format failed the security check

This error occurs because the format of the compressed package does not pass the security check. Verify your package and upload it again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 1021: The API version of the uploaded test package is earlier than 10

This error occurs because the API version of the uploaded test package is earlier than 10, while only the test package whose API version is 10 or later is supported. Re-upload the package after making modifications.

To release a test version of your HarmonyOS app whose API version is earlier than 10, go to **Release app** > **Version information** > **Open testing** and [configure and release a version for open testing](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-betatest-introduction-0000001071477284).

#### Error code 1023: Custom encryption is not supported

This error occurs because the custom encryption capability that is not available yet is used. Check whether the **encrypt.json** file exists in the root directory of your project. If so, delete the file and upload your package again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/) to Huawei technical support.

#### Error code 1026: The package type does not match the app type

This error occurs because the uploaded package type does not match the app type you have set.

For mini games, **is_hmos_minigame** in **metadata** under **module** in the **module.json5** file must be set to **true**.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.94282193735759201959183046840487:50001231000000:2800:67C3EE4646979999DDACEE64417F6BF008989E1FF006EBC7D2C64AE3F1C55B25.png)

#### Error code 7011: The shell.apk file is missing

This error occurs because **shell.apk** is missing in the HarmonyOS app (hybrid) package. Re-upload the package after making modifications.

#### Error code 7012: Failed to read shell.apk

This error occurs because **shell.apk** in the HarmonyOS app (hybrid) package fails to be read due to an unknown error. Verify your package and upload it again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/) to Huawei technical support.

#### Error code 7013: The permission list in shell.apk exceeds the upper limit

The error occurs because the permission list in **shell.apk** of the HarmonyOS app (hybrid) package exceeds the upper limit of 20,000 lines. Re-upload the package after making modifications.

#### Error code 7014: The permissions configured in the package are inconsistent with those requested by the profile

This error occurs because the permissions configured in the package are inconsistent with those requested by the profile.

Check the permissions requested by the profile and those declared in your package's configuration file. Ensure that the permissions requested by the profile include all the permissions configured in your package. That is, the permissions in your package are a subset of those requested by the profile.

#### Error code 7015: The package cannot be released

This error occurs because you have submitted a trusted application (TA) package that contains a **.sec** file. However, TAs cannot be released through AppGallery Connect currently.

#### Error code 7017: The version of the profile in the package does not meet requirements

For apps or atomic services that use API version 9 or later, AppGallery Connect will issue a profile of a new version, and the profile you have requested will also be automatically updated to the new version. Apps or atomic services that use profiles of earlier versions cannot be released.

This error occurs if the version of the profile in the package does not meet the requirements. In this case, go to **Certificates, app IDs, and profiles** > **Profiles** to download the new profile, and upload the package again.

#### Error code 7021: System error

System error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 7022: The package cannot be released on AppGallery

In-house apps cannot be released on AppGallery. Please check your package type. For other questions, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/) to Huawei technical support.

#### Error code 7023: The package cannot be released on AppGallery

Enterprise MDM apps cannot be released on AppGallery. Please check your package type. For other questions, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/) to Huawei technical support.

#### Error code 7024: The package cannot be released on AppGallery

Enterprise apps cannot be released on AppGallery. Please check your package type. For other questions, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/) to Huawei technical support.

#### Error code 9999: API call validation failed for your atomic service

This error occurs when your atomic service calls APIs that are not part of the allowed atomic service APIs. If your atomic service is developed using API version 11 or later, it can only call [atomic service APIs](https://developer.huawei.com/consumer/en/doc/atomic-references/atomic-apis-intro). Check whether your atomic service package calls non-atomic service APIs. If so, modify your package and upload it again.

#### Error code 205389875: The uploaded CSR file is invalid

Check whether the **-keyalg** parameter is set to **EC** when [generating a certificate signing request (CSR)](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-building-app#section6103553181714). If not, generate another CSR file and upload it again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/) to Huawei technical support.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251219172808.13386100811971052614220240088959:50001231000000:2800:7822542ED3F03F37A0C6185F88551A580045C170AB870860084E7D9D0EF7C324.png)
