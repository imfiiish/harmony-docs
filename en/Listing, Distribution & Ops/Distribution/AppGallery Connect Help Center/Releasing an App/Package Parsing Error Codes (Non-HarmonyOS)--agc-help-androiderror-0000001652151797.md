---
title: "Package Parsing Error Codes (Non-HarmonyOS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-androiderror-0000001652151797
fileName: agc-help-androiderror-0000001652151797
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App"
updated: "2026-01-13 12:04:31"
---
# Package Parsing Error Codes (Non-HarmonyOS)

| Error Code | Description |
| --- | --- |
| [6](#section10198101115314) | The selected package contains modules that include dynamic functions. You are advised to integrate the Dynamic Ability SDK or configure the modules to be downloaded upon app installation. |
| [7](#section7821513144416) | The **fusing** parameter in the package is not set to **true**, which will affect app distribution. |
| [8](#section25141544115112) | The package uses the Play Asset Delivery function, which is not supported currently. |
| [9](#section7315172911571) | Failed to download the package. |
| [9](#section5553113763612) | Parsing timed out. |
| [10](#section85435101364) | The AAB package is empty. |
| [11](#section121139338404) | The package format is incorrect, or the bundletool fails to parse the package. |
| [12](#section5557142613421) | Failed to parse or compress the package. |
| [13](#section1177934134919) | Failed to resign the APK. |
| [14](#section6770439104915) | The app signature is deleted unexpectedly. |
| [15](#section19202747154919) | Failed to call the required service. |
| [16](#section1749954194916) | Failed to upload the APK. |
| [17](#section20233204495018) | Failed to process the file. |
| [18](#section117227516505) | System error. |
| [19](#section285412532412) | The package download size exceeds 150 MB. |
| [20](#section826718291048) | Server error. |
| [31](#section134201550202010) | Failed to parse the package. |
| [32](#section74205295312) | Invalid APK format. |
| [33](#section952312544325) | The V2 signature cannot be found. |
| [34](#section376301853610) | Invalid ZIP format. |
| [35](#section17970545184018) | The target file cannot be found. |
| [36](#section94119417453) | Invalid Android SDK version. |
| [37](#section16027260493) | Invalid certificate. |
| [38](#section19617183620529) | Failed to sign the package. |
| [50](#section7584142619547) | Failed to upload the file. |
| [96](#section987813281265) | Failed to read the SHA-256 certificate fingerprint. |
| [97](#section1983723316478) | Failed to parse the signature for the package. |
| [100](#section3616193214391) | Failed to parse the **AndroidManifest.xml** file in the package. |
| [107](#section18323219140) | The minimum EMUI API level is higher than the maximum EMUI API level supported by the system. |
| [108](#section1390201916143) | Incorrect EMUI API level. The maximum API level must be greater than the minimum API level. |
| [200](#section118457515717) | Missing field in RPK parsing. |
| [201](#section1192413520814) | The text size after RPK parsing exceeds the upper limit. |
| [202](#section18149330882) | Duplicate widget ID during RPK parsing. |
| [203](#section1126993720815) | The widget ID in the **manifest.json** file is invalid. |
| [204](#section2621141983) | The RPK is too large. |
| [205](#section4881814183315) | The quick game package exceeds the upper size limit. |
| [206](#section184971827173318) | The quick game does not meet the requirements for subpackages. |
| [207](#section437633673312) | The quick game's first subpackage exceeds the upper size limit. |
| [208](#section47604447330) | Failed to parse the RPK. |
| [209](#section16295650143312) | A subpackage of the quick app exceeds the upper size limit. |
| [210](#section956204652115) | The quick app package exceeds the upper size limit. |
| [211](#section4894165362111) | The quick app's first subpackage exceeds the upper size limit. |
| [212](#section22752536493) | HTML5 mini games cannot be released. |
| [400](#section20492152514910) | Failed to parse the AAB package. |
| [401](#section128281910171013) | Failed to parse the **AndroidManifest.xml** file in the AAB package. |
| [402](#section9372125492316) | Failed to parse **runSecureCmdRetPro** in the AAB package. |
| [500](#section9815922192419) | Failed to read the **AndroidManifest.xml** file. |
| [979](#section1131617457245) | The version number or version code parsed from the APK is incorrect. |
| [980](#section1923912062516) | The app name contains more than 64 characters. |
| [981](#section5404111519264) | The package does not contain the **manifest.json** file. |
| [982](#section1664495713269) | Failed to parse the **manifest.json** file in the package. |
| [985](#section366021211270) | The number of records parsed from the **manifest.json** file in the package exceeds the upper limit. |
| [986](#section46042033122720) | Each line in the **manifest.json** file parsed from the package is too long. |
| [987](#section1644148102716) | The **manifest.json** file does not exist in the package. |
| [988](#section88373370283) | Failed to pass the security check of the compressed package format. |
| [989](#section1218820192919) | Garbled characters parsed from the version code in the package. |
| [990](#section1498715561305) | Invalid package name. |
| [994](#section1219642512100) | The package does not exist. |
| [995](#section84891867319) | The package format is not supported. |
| [996](#section1596111510116) | Failed to parse the package due to an unknown error. |
| [997](#section15560231131116) | The name of the uploaded package is different from that of the current app package. |
| [998](#section2639185001216) | The app does not support this device type. |
| [1002](#section16349511172218) | The package encoding format is incorrect. |
| [1003](#section4779181762310) | The **sdkVersion** field is empty. |
| [1004](#section217165522910) | The **targetSdkVersion** field is empty. |
| [1005](#section1354005011303) | The **application** field is empty. |
| [1006](#section11285307311) | The number of text lines in **apkInfo** exceeds the upper limit. |
| [1007](#section12181222332) | The number of records in the permission list in **apkInfo** exceeds the upper limit. |
| [1010](#section194421232113411) | Failed to read the HMS Core SDK. |
| [1011](#section746816367377) | The HMS Core SDK cannot be found in the package. |
| [1015](#section4763105984017) | Failed to read the manifest file. |
| [1016](#section65043615423) | The **maxSdkVersion** field is empty. |
| [1017](#section1457074512471) | The **usesLibrary** field is empty. |
| [1018](#section226011568477) | The **usesFeature** field is empty. |
| [9001](#section780512195516) | The name of the uploaded package is different from that of the current app package. |
| [9002](#section14612552179) | The package name is already in use. |
| [9003](#section197215414564) | The size of the AAB package exceeds the upper limit. |
| [9004](#section8117961185) | The package name has been used by another type of app. |
| [9005](#section751061921815) | The package name already exists. |
| [9006](#section55651301181) | The package name has been used by another person for a released app. |
| [9007](#section370515572302) | The package name is already in use. |
| [9008](#section738212582418) | The package name is already in use. |
| [9009](#section15253114653216) | Failed to call APIs of HUAWEI Developers. |
| [9010](#section94161631144219) | The package name is already in use. |
| [9011](#section1834445112519) | Invalid distribution rule. |
| [23001](#section7928115210138) | The package download address is not in the supported domain name list. |
| [23002](#section4897219203) | Failed to query the domain name list. |

#### Error code 6: The selected package contains modules that include dynamic function downloads. You are advised to integrate the Dynamic Ability SDK or configure the modules to be downloaded upon app installation

If you plan to support dynamic function downloads after your app is released, integrate the [Dynamic Ability SDK](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-dynamicability-introduction-0000001057944549) into your app. If your app does not need to support this function, configure to download modules upon app installation. Upload the package again after modification. For details, please refer to [AAB Package Test Guide](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-appsigning-aabtest-0000001059321484).

#### Error code 7: The fusing parameter in the package is not set to true, which will affect app distribution

If you set **onDemand** to **false**, which means the app features will be downloaded together with the base app, you must set **fusing** to **true** to ensure that **universal.apk** can run properly. Upload the package again after modification. For details, please refer to [AAB Package Test Guide](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-appsigning-aabtest-0000001059321484).

#### Error code 8: The package uses the Play Asset Delivery function, which is not supported currently

AppGallery does not support Play Asset Delivery. Therefore, disable Play Asset Delivery for the package and upload the package again.

#### Error code 9: Failed to download the package

This problem is caused by an unknown error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 9: Parsing timed out

This problem is caused by a system error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 10: The AAB package is empty

This error occurs because the AAB package is empty. Upload the package again after modification.

#### Error code 11: The package format is incorrect, or the bundletool fails to parse the package

The possible cause is that the package format is invalid or the package fails to be parsed using the bundletool. You are advised to submit another AAB package.

#### Error code 12: Failed to parse or compress the package

This error occurs because the .xapk file fails to be parsed or compressed. Confirm that the uploaded APK package and its expansion files are correct and upload them again.

If this problem persists, the format of the uploaded package may be incorrect. You are advised to select an APK and its expansion files in the correct format and upload them again.

#### Error code 13: Failed to resign the APK

This problem occurs due to an environment error that causes the APK to fail to be resigned. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 14: The app signature is deleted unexpectedly

This problem occurs because the app signature is deleted due to a system error. Manually delete the app signature file from the package and upload the package again.

#### Error code 15: Failed to call the required service

This problem is caused by an error in calling the required service. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 16: Failed to upload the APK

This error occurs because the APK fails to be uploaded. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 17: Failed to process the file

This problem is caused by an environment error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 18: System error

This problem may be caused by a system error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 19: The package download size exceeds 150 MB

After you upload an AAB package, AppGallery Connect will compile the AAB package to generate an APKS file and calculate the download size of the APKS file. This error indicates that the download size of the APKS file exceeds 150 MB, which is the upper limit. Upload the package again after modification.

#### Error code 20: Server error

This problem may be caused by a server error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 31: Failed to parse the package

This error occurs because AppGallery Connect fails to call the SDK to parse the package for telematics devices. Verify your package and upload it again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 32: Invalid APK format

This error indicates that the format of the uploaded APK is invalid. Upload the package again after modification.

#### Error code 33: The V2 signature cannot be found

This error occurs because the system cannot find the V2 signature. As a result, the package fails to be parsed. The smart cockpit APK must have a V2 signature. Upload the package again after modification.

#### Error code 34: Invalid ZIP format

This error occurs when the package fails to be parsed because of the invalid ZIP format. Check whether the ZIP package is damaged or incomplete. If so, modify the package and upload it again.

#### Error code 35: The target file cannot be found

This error occurs because AppGallery Connect cannot find the target file in the package. Verify you package and upload it again.

#### Error code 36: Invalid Android SDK version

This error occurs because the Android SDK version in the package does not meet the requirements. Upload the package again after modification.

#### Error code 37: Invalid certificate

This error occurs because the certificate in the package is invalid. Replace the certificate with a valid one and upload the package again.

#### Error code 38: Failed to sign the package

This error occurs because AppGallery Connect fails to sign the package. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 50: Failed to upload the file

This error occurs because of the file upload failure during the signing of the smart cockpit package. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 96: Failed to read the SHA-256 certificate fingerprint

This error occurs because the fingerprint value of the SHA-256 certificate is empty. Upload the package again after modification.

#### Error code 97: Failed to parse the signature for the package.

This error occurs because of an IOException during package signature parsing. Verify your package and upload it again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 100: Failed to parse the AndroidManifest.xml file in the package

This error occurs because of an IOException during **AndroidManifest.xml** file parsing. Verify your package and upload it again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 107: The minimum EMUI API level is higher than the maximum EMUI API level supported by the system

This error occurs because the value of **huawei.emui_minSdk** in the **AndroidManifest.xml** file exceeds the maximum EMUI API level supported (which is specified by **max.emui.api.level**, with a default value **25**). Change the value of **huawei.emui_minSdk** and upload the package again.

#### Error code 108: Incorrect EMUI API level. The maximum API level must be greater than the minimum API level

The value of **huawei.emui_maxSdk** in the **AndroidManifest.xml** file must be greater than that of **huawei.emui_minSdk**. Change the values of **huawei.emui_minSdk** and **huawei.emui_maxSdk**, and upload the package again.

#### Error code 200: Missing field in RPK parsing

This error occurs because the **PACKAGE**, **NAME**, **VERSION_CODE**, or **ICON** field in the **manifest.json** file is missing. Upload the package again after modification.

#### Error code 201: The text size after RPK parsing exceeds the upper limit

This error occurs because the text size after RPK parsing exceeds the upper limit of 50,000 characters. Upload the package again after modification.

#### Error code 202: Duplicate widget ID during RPK parsing

This error occurs because two duplicate widget IDs exist in the RPK. Upload the package again after modification.

#### Error code 203: The widget ID in the manifest.json file is invalid

The widget ID in the **manifest.json** file must be a string of a maximum of 255 characters consisting of only letters and digits. Verify that the widget ID complies with the specifications and upload the package again after modification.

#### Error code 204: The RPK is too large

This error occurs because the RPK size exceeds 20 MB, which is the upper limit. Upload the package again after modification.

#### Error code 205: The quick game package exceeds the upper size limit

The entire quick game package cannot exceed 30 MB. Modify the package and upload it again.

#### Error code 206: The quick game failed to meet the requirements for subpackages

This error occurs because the requirements for subpackages are not met. Configure the subpackages by referring to [Loading by Subpackage](https://developer.huawei.com/consumer/en/doc/quickApp-Guides/quickgame-subpackage-0000001159658271), and upload the package again.

#### Error code 207: The quick game's first subpackage exceeds the upper size limit

The first subpackage of a quick game cannot exceed 4 MB. Upload the package again after modification.

#### Error code 208: Failed to parse the RPK

[Submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/) to Huawei technical support.

#### Error code 209: A subpackage of the quick app exceeds the upper size limit

Each subpackage of a quick app cannot exceed 2 MB. Upload the package again after modification.

#### Error code 210: The quick app package exceeds the upper size limit

The entire quick app package cannot exceed 20 MB. Modify the package and upload it again.

#### Error code 211: The quick app's first subpackage exceeds the upper size limit

The first subpackage of a quick app cannot exceed 2 MB. Upload the package again after modification.

#### Error code 212: HTML5 mini games cannot be released

HTML5 mini games cannot be released. Change the game type and upload the package again.

#### Error code 400: Failed to parse the AAB package

The possible cause is that AppGallery Connect cannot read the package because the package has been damaged. Verify your package and upload it again.

#### Error code 401: Failed to parse the AndroidManifest.xml file in the AAB package

This error occurs because the **AndroidManifest.xml** file is not in the standard XML format. Upload the package again after modification.

#### Error code 402: Failed to parse runSecureCmdRetPro in the AAB package

This error occurs because AppGallery Connect cannot parse the package due to abnormal execution of the security command. Upload the package again.

#### Error code 500: Failed to read the AndroidManifest.xml file

This error occurs because AppGallery Connect cannot read the **AndroidManifest.xml** file. Verify the **AndroidManifest.xml** file and upload the package again.

#### Error code 979: The version number or version code parsed from the APK is incorrect

Modify your package based on the following possible causes and upload it again:

- The APK does not contain the version number or version code.
- The version number exceeds the upper limit of 255 characters.
- The version code contains not only digits.

#### Error code 980: The app name contains more than 64 characters

This error occurs because the app name contained in your package exceeds 64 characters. Upload the package again after modification.

#### Error code 981: The package does not contain the manifest.json file

Add the **manifest.json** file and upload the package again.

#### Error code 982: Failed to parse the manifest.json file in the package

This error occurs because AppGallery Connect fails to read the **manifest.json** file. Verify the **manifest.json** file and upload the package again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 985: The number of records parsed from the manifest.json file in the package exceeds the upper limit

This error occurs because the number of lines in the **manifest.json** file exceeds the upper limit 100,000. Upload the package again after modification.

#### Error code 986: Each line in the manifest.json file parsed from the package is too long

This error occurs because the number of characters in each line of the **manifest.json** file exceeds the upper limit 100,000. Upload the package again after modification.

#### Error code 987: The manifest.json file does not exist in the package

This problem occurs probably because the **manifest.json** file fails to be uploaded due to a system error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 988: Failed to pass the security check of the compressed package format

This error occurs because the format of the compressed package does not pass the security check. Verify your package and upload it again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 989: Garbled characters parsed from the version code in the package

This error occurs probably because the encoding format of the version number in the package is incorrect. For example, the version number contains Chinese characters or Unicode characters. Upload the package again after modification.

#### Error code 990: Invalid package name

This error occurs because the package name does not meet requirements. Upload the package again after modification based on the following rules:

- The package name cannot be empty.
- The package name can contain only letters, digits, underscores (_), and periods (.).

#### Error code 994: The package does not exist

This problem is caused by a package download error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 995: The package format is not supported

This error occurs because the app does not support the type of the package you uploaded. Ensure that the package of an APK, RPK, and App Bundle app is in .apk, .rpk, and .aab format, respectively.

#### Error code 996: Failed to parse the package due to an unknown error

This problem is caused by an unknown error during package parsing. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 997: The name of the uploaded package is different from that of the current app package

This error indicates that the package name contained in your package is inconsistent with that of the app for which you have uploaded a package to AppGallery Connect.

- If the package name contained in your package is correct, create an app with the same package name in AppGallery Connect.
- If the package name in AppGallery Connect is correct, change the package name contained in your package.

Upload the package again after modification.

#### Error code 998: The app does not support this device type

This error occurs because the device type configured in the uploaded package is inconsistent with that selected in AppGallery Connect. Change the device type configured in the package and upload the package again.

#### Error code 1002: The package encoding format is incorrect

This error occurs because garbled characters exist during package parsing. Ensure that your package encoding format is correct and upload the package again.

#### Error code 1003: The sdkVersion field is empty

This error occurs because the **sdkVersion** field is empty. Upload the package again after modification.

#### Error code 1004: The targetSdkVersion field is empty

This error occurs because the **targetSdkVersion** field is empty. Upload the package again after modification.

#### Error code 1005: The application field is empty

This error occurs because the **application** field is empty. Upload the package again after modification.

#### Error code 1006: The number of text lines in apkInfo exceeds the upper limit

This error occurs because the text in **apkInfo** in the parsing result exceeds the upper limit of 655,360 lines. Upload the package again after modification.

#### Error code 1007: The number of records in the permission list in apkInfo exceeds the upper limit

This error occurs because the permission list in **apkInfo** in the parsing result exceeds the upper limit of 20,000 lines. Upload the package again after modification.

#### Error code 1010: Failed to read the HMS Core SDK

This error occurs because the HMS Core SDK fails to be read due to an IOException. Verify your package and upload it again. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 1011: The HMS Core SDK cannot be found in the package

This error occurs because the HMS Core SDK cannot be found in the package. Ensure that the HMS Core SDK is correctly integrated into the package and upload the package again.

#### Error code 1015: Failed to read the manifest file

This error occurs because of an IOException, which causes the **AndroidManifest.xml** file to fail to be read. Verify your package and upload it again.

#### Error code 1016: The maxSdkVersion field is empty

This error occurs because the **maxSdkVersion** field is empty. Upload the package again after modification.

#### Error code 1017: The usesLibrary field is empty

This error occurs because the **usesLibrary** field is empty. Upload the package again after modification.

#### Error code 1018: The usesFeature field is empty

This error occurs because the **usesFeature** field is empty. Upload the package again after modification.

#### Error code 9001: The name of the uploaded package is different from that of the current app package

This error indicates that the package name contained in your package is inconsistent with that of the app for which you have uploaded a package to AppGallery Connect.

- If the package name contained in your package is correct, create an app with the same package name in AppGallery Connect.
- If the package name in AppGallery Connect is correct, change the package name contained in your package.

Upload the package again after modification.

#### Error code 9002: The package name is already in use

This error occurs because the current package name is in use. Use another name.

#### Error code 9003: The size of the AAB package exceeds the upper limit

This error occurs because the size of the AAB package you uploaded exceeds the upper limit of 1024 MB. Upload the package again after modification.

#### Error code 9004: The package name has been used by another type of app

This error occurs because the current package name is used by a HarmonyOS app or a Windows app. Use another name.

#### Error code 9005: The package name already exists

This error occurs because an app with the same package name already exists. Check whether your app has already been released on AppGallery or is under review. If so, wait for the review process to be completed or remove your app.

#### Error code 9006: The package name has been used by another person for a released app

This error occurs because the package name has been used by another person for a released app. If you find any infringement or piracy, file a complaint by [submitting a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### Error code 9007: The package name is already in use

This error occurs because the package name has been used by another developer. File a complaint by [submitting a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### Error code 9008: The package name is already in use

This error occurs because the package name has been used by another developer. File a complaint by [submitting a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### Error code 9009: Failed to call APIs of HUAWEI Developers

The possible cause is that APIs of HUAWEI Developers fail to be called due to a system error. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.

#### Error code 9010: The package name is already in use

This error occurs because the package name has been used by another developer. File a complaint by [submitting a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### Error code 9011: Invalid distribution rule

This error occurs because of the invalid format of the distribution rule tag in the package. Modify the tag format and upload the package again.

#### Error code 23001: The package download address is not in the supported domain name list

This error occurs because the download address you entered for the Windows app package is not in the supported domain name list. Contact Huawei operations personnel (agconnect@huawei.com) to add your package download address to the support list.

#### Error code 23002: Failed to query the domain name list

This error occurs because the system fails to query the list of domain names that support the recording of Windows app package download addresses. Try again later. If the problem persists, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) to Huawei technical support.
