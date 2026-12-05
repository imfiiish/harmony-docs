---
title: "Package Parsing Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-package-errorcode-0000002312513009
fileName: agc-help-package-errorcode-0000002312513009
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Appendixes"
updated: "2025-12-22 03:58:11"
---
# Package Parsing Error Codes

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
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.28480350430942943003492515493017:50001231000000:2800:D83E1CEB8D00F86E53F0EE6F73524103F2E543DC263193D0E147072134AECB10.png)
- For an atomic service adopting the FA model: There must be only one isDefault whose value is set to true in the src/main/config.json file of any module.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.93177866367968330343197940280822:50001231000000:2800:4971F69D2DD2D77BD8AD2D3963C1E92A30C9C5107B4C62E90104238857CA91ED.png)
- If there is no isDefault in the mentioned files, the default widget has not been created. In this case, create a default widget by right-clicking any file under entry and choosing New > Service Widget from the shortcut menu.

#### Error code 6: The package is invalid because the preload module is missing

This error occurs because the package lacks the preload module. Add the preload module and upload the package again. For details, please refer to [Preloading](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-preparing-for-loading).

#### Error code 7: The package is invalid because the size of a single module exceeds 2 MB

For an atomic service that adopts the stage model, its package must meet the following requirements:

- The size of each module of any type in your APP package cannot exceed 2 MB.
- The total size of a module and the Harmony Shared Packages (HSPs) it depends on via the dependency mechanism is 2 MB at most.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.72836016100109754577179440226329:50001231000000:2800:01DCCC7CE4EEBD91DA01B071C46DEF966E408C7471D5A5E29DDE1B3431987EA6.png)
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
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.44570421488012139192314191031939:50001231000000:2800:0666CAB457337237BE24F3C6FEA325D9D736FE5A26B0391A9FEB60C0F8F59F13.png)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.10541119409394468375579424272172:50001231000000:2800:CC0BA8B859E87445D28C64E5BDC122301576576B4E9C073C866BAC7962EFED15.png)
  - For the FA model: Ensure that the value of bundleName in the src/main/config.json file of each HAP in the project is the same as the package name displayed on the App information page of AppGallery Connect.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.91838034847389872615004038336889:50001231000000:2800:4611F1B320342CBC11B947B65F746BA0B72D14F08B0D82EB74376F02113726F7.png)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.55626115541519123895620849355970:50001231000000:2800:DE5B64EE5394497059A8AFD9864EE455BBBD3194C7C26765F988EB00411F3EC7.png)
- The names of different HAPs in the package are different. This problem occurs only in projects that adopt the FA model.
  Ensure that the value of **bundleName** in the **src/main/config.json** file of each HAP is the same.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.60795074799858952353027982130230:50001231000000:2800:467966C7AD82056BE0EB9D662745578D7D88CBCD5E4F75F51F7DC7B24190A120.png)

#### Error code 993: Invalid profile

The possible causes are as follows:

- Cause 1: The profile used by the package has been deleted. That is, no profile of the app is displayed on the Certificates, app IDs, and profiles > Profiles page. You need to request a release profile again, modify the package, and re-upload it.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.22505724452201406009181088446016:50001231000000:2800:87844F02EB41465787F2CEDB589E2E397AF76C5F0ABE74169F147F87733A4F73.png)
- Cause 2: The release profile in the package does not belong to the app to be released. This is usually because the profile of another app is downloaded or used.
  For example, if the profile for HarmonyA is downloaded and added to the package of HarmonyB, an error will occur when you upload the package of HarmonyB for release.

- Cause 3: The profile used by the package is invalid.
  1. Go to Certificates, app IDs, and profiles > Profiles, find your app profile, and check whether the profile is invalid.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.28856050793031771255029119426263:50001231000000:2800:D74AA62BA69A3C15009DFBFDAD13DBA4D8907F19A04BCFB0797D70213FA05981.png)
  2. If the profile is invalid, click View in the Operation column to check the status of the certificate to which the profile belongs.
    - If the certificate has been deleted, the profile becomes invalid. Delete the invalid profile, request a new release certificate and a new release profile, and upload the package again.
      ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.84808294781445033538968569681507:50001231000000:2800:833059A21058D5368251A16F57B03CE64BB7B666E0548A08C9AD510D7C223A1A.png)
    - If the certificate has expired, the profile becomes invalid. Delete the certificate and profile, request a new release certificate and a new release profile, and upload the package again.
      ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115809.25359204905033765522011174045301:50001231000000:2800:6D27BB6477717006C62B94850FD9BF8A2E0B72AACA95476AC0C5CCD729D83EFF.png)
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
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.47566120690007198555956735512111:50001231000000:2800:3342635E2036F54EB034F75BCA0DEF1AAD63DA6CC6A63039307F135280F513FA.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.22370615503140383473025429776433:50001231000000:2800:1A62272CDAB4C1BAEC1F98DF57085571EBED01D8863B3AF716530A81BAF4A3D9.png)
- For the FA model: Ensure that the value of bundleName in the src/main/config.json file of each HAP in the project is the same as the package name displayed on the App information page of AppGallery Connect.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.19345152548234810059977786677803:50001231000000:2800:C4039B600B0A4F81E97A5E549AC3FEAA4204514D16429A76C66202261CBD6B90.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.95820162406028378396482592526281:50001231000000:2800:FBDF51535C0089565B81621027080E95208927A94CF95DCF44273DA11185C537.png)

#### Error code 998: The uploaded package does not support the selected devices

This error indicates that the package you uploaded does not support the devices selected in AppGallery Connect for the app. Change the device types declared in the package, or change the supported device types on the **App information** page of AppGallery Connect.

#### Error code 999: The profile type used by the uploaded HarmonyOS app package is incorrect

The possible cause is that your package is using a debug certificate and a debug profile. To formally release your app on AppGallery, use a release certificate and a release profile. Replace the certificate and profile with correct ones and upload the package again.

#### Error code 1000: The profile used by the uploaded HarmonyOS app package has expired

This error indicates that the release profile you have requested in AppGallery Connect has expired. Request a new profile and use it to recompile the package.

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Profiles.
3. Find the release profile that has expired and click Delete.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.38953394669082985722140996794129:50001231000000:2800:25A65D9149B6294A8B3BACE0E8F297AFF0495BB177BAED7F5BFB4615F6B224BB.png)
4. Request a new release profile.
5. In DevEco Studio, configure new signing information to compile a new package.
6. Upload the new package to AppGallery Connect.

#### Error code 1001: The profile used by the uploaded HarmonyOS app package does not match the certificate

This error occurs when the release certificate contained in the HarmonyOS app package is different from that in the release profile. Ensure that the release certificate that you use to package your app in DevEco Studio is the same as that used for requesting a release profile.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.03292738028304584777823557412127:50001231000000:2800:08EDB7C4FB8DC92298E50CB29675FAF4323245AC1BED994956B775257A340183.png)

#### Error code 1002: The certificate used by the uploaded HarmonyOS app package has expired

This error indicates that the release certificate you requested in AppGallery Connect has expired. Request a new certificate and profile and use them to recompile the package.

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates, select the expired certificate, and click Revoke.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.45664986927929750662220945551221:50001231000000:2800:A70BEC07DD09C520E222414AD6FF764E3C52EECBC416160298639356D99051FC.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.55391346728226179496519863703911:50001231000000:2800:DC182D15215F21C9A03DBB90347D7B88E2010000E404008A911E0C702245E136.png)
3. Request a new release certificate and a new release profile.
4. In DevEco Studio, configure new signing information to compile a new package.
5. Upload the new package to AppGallery Connect.

#### Error code 1003: The certificate used by the uploaded HarmonyOS app package has not taken effect

This error indicates that the certificate used by the package has not taken effect. Check whether the certificate is effective.

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Certificates and download the certificate you are using.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.01829048457549407406299462526034:50001231000000:2800:82F53BD7C7342E44851F3A7A31E6491DC85C6D310A09B1ECD9091A613384BF15.png)
3. Open the certificate and check its validity period.

#### Error code 1004: An app with the same value of bundleName has been created

This error indicates that the value of **bundleName** declared in your uploaded package has been used by another app. Change the value of **bundleName**. If you find any infringement or piracy, file a complaint by [submitting a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### Error code 1005: The certificate is invalid

The possible causes are as follows:

- Cause 1: The certificate used by the package has been deleted.
  Find your app profile on the **Certificates, app IDs, and profiles** > **Profiles** page, and click **View** in the **Operation** column to view the status of the certificate to which the profile belongs. If the certificate has been deleted, the profile also becomes invalid.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.15183887653221369137341479150776:50001231000000:2800:8257B6BF5301D19189733591F9956D77D0964EC2F455DEF221234CB96CDF652E.png)
  Delete the invalid profile, request [a new release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729) and [a new release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090), and upload the package again.
- Cause 2: The certificate used by the package has been revoked.
  1. Go to Certificates, app IDs, and profiles > Profiles, find your app profile, and check whether the profile has been revoked. If the status is Revoked, click View in the Operation column and record the name of the certificate associated with the profile.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.77695561474570428417835780127587:50001231000000:2800:8DABC6665C9EB805868FE76202E87147C12E9AB72C1571247C93AEEBDA5D9D5B.png)
  2. Go to Certificates, app IDs, and profiles > Certificates, find the certificate associated with the profile, and view the certificate status. A revoked certificate causes the associated profile to be revoked as well.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.17021866441874703658012079184982:50001231000000:2800:D796CDF5905CB806924276C4E560B67DD070993075E117A05C1DB1E2CFD3A324.png)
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
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.63093636312392536766389199141009:50001231000000:2800:0BA7800EB072A994B8DDE20A4385D1951117431734C330CD0294F54A6E65D2EB.png)
- When the SDK API version is 9 or later:
  - For the FA model: Check whether the installationFree field in src/main/config.json of each module is set to true.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.37745408010811525043325797542060:50001231000000:2800:DF122ACE0655D4DCB7E0193A16489DF1BDF71DBC55FE30C41AD57020AC41713F.png)
  - For the stage model: Check whether the bundleType field in AppScope/app.json5 is set to atomicService. (If bundleType does not exist in the file, then the app is regarded as an app by default.)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115810.06102176088079760714238939667261:50001231000000:2800:3CB8C6802E56FE4A7931E404153841096AF9A9A59256B9F97A9813586E24B95B.png)

#### Error code 1011: The package is not a HarmonyOS app package

This error indicates that an incorrect type of package has been uploaded. You need to upload a HarmonyOS app package, instead of an atomic service package.

Perform the following operation for troubleshooting:

- When the SDK API version is earlier than 9: Check whether the installationFree field in src/main/config.json of each module is set to false.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115811.63563231669784266089902601166925:50001231000000:2800:38F98E77D07875E5F79F6A8765FFCB2DEFC01CA696F94687E12C7890509607FB.png)
- When the SDK API version is 9 or later:
  - For the FA model: Check whether the installationFree field in src/main/config.json of each module is set to false.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115811.61135138685020147046320320190150:50001231000000:2800:23B13D9C1EE86FEDC5A58418AC4A86514E147C2E2578FAD8B2FDD05F8291B8DA.png)
  - For the stage model: Check whether the bundleType field in AppScope/app.json5 is set to app. (If bundleType does not exist in the file, then the app is regarded as an app by default.)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115811.04979024051455050496384794417069:50001231000000:2800:848EEDE625654F5BA5572966A87C6712FD8E9434BF2CFB6A51A2237C97804031.png)

#### Error code 1012: The HAPs in the package are of different types

This error implies that the types of HAPs in your uploaded package are inconsistent.

The types of HAPs in a package must be consistent, either all installation-free (for an atomic service) or all non-installation-free (for a HarmonyOS app).

Perform the following operation for troubleshooting:

- When the SDK API version is earlier than 9: Check whether the value of installationFree in the src/main/config.json file of each module is consistent. For a HarmonyOS app, the value should be false; for an atomic service, the value should be true.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115811.86124728800080017973864824456394:50001231000000:2800:95DFB98CE19C32FAB3FF56941EBFD85C6E196AC99986DD44CF05FD7BE7E2088D.png)
- When the SDK API version is 9 or later:
  - For the FA model: Check whether the value of installationFree in src/main/config.json of each module is consistent. For a HarmonyOS app, the value should be false; for an atomic service, the value should be true.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115811.61406834597544960195636159987001:50001231000000:2800:72C969324D9D6B7CC9A7948F1F568E51FC443FE219A80953F44856B347734493.png)
  - For the stage model: The app project type depends on the value of bundleType in the AppScope/app.json5 file (app for a HarmonyOS app and atomicService for an atomic service). Therefore, for the stage model, the HAP type inconsistency problem does not exist.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115811.06320649167278815177486700271756:50001231000000:2800:1F5F0622B974DE268CC25AFB4B89E0A7FFAAA84059D98A6B8712EABB3A83D85A.png)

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

This error occurs because the type of the uploaded package does not match the app type you have set.

For mini games, **is_hmos_minigame** in **metadata** under **module** in the **module.json5** file must be set to **true**.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115811.68587024562562177830026885929443:50001231000000:2800:0A5618F53BCEFB5BA5C662061D8EFCC8F44466C22CDDF2D57E9BA6401D8A056B.png)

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

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115811.72448388624860994235340945853512:50001231000000:2800:5AC0B79A170106C3D16A9A721BCABD7B56BFE294A519D99107A5C13E76CB01C4.png)
