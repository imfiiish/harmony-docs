---
title: "Configuring Business Domain Names"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/agc-help-harmonyos-business-domain
fileName: agc-help-harmonyos-business-domain
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Web"
updated: "2026-11-19 02:50:22"
---
# Configuring Business Domain Names

To maintain the atomic service ecosystem, ensure compliant operations, improve release and review efficiency, and boost business success, you are encouraged to configure WebView business domain names before releasing your atomic service, facilitating smoother development. Users will access your atomic service based on the configured business domain names. This ensures a safe network environment and enhances user trust and satisfaction.

The domain name management capability will be rolled out alongside ROM upgrades. To avoid impacting the use of released atomic services, you are advised to configure business domain names in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). If you have not configured a domain name for your atomic service in AppGallery Connect, the Internet access requested by your atomic service will be intercepted. As a result, user experience will be impacted.

#### Prerequisites

- Your account is a verified enterprise developer account registered in the Chinese mainland.
- Only atomic services with API version 11 or later support the business domain name configuration.

#### Quota Limit

You can modify business domain names up to 50 times for each atomic service by default each calendar month. Each time a modification is made, the remaining quota decreases by one.

If such quota fails to meet your actual needs, send an email to Huawei's operations team for adjustment. After receiving your email, Huawei's operations personnel will arrange a support specialist for you within 1 to 3 working days. Your email should comply with the following format:

- Email address: atomicservice@huawei.com
- Email subject: [Business domain name configuration]-[Atomic service name]-[App ID]-[Developer ID]. For details about how to query an app ID, please refer to Viewing App Basic Information.
- Email body: Please describe the reason for requesting an adjustment to the quota limit.

#### Downloading the Configuration File

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/dpzahHRjQ5ikKlBoogHkxw/en-us_image_0000002505422684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2BF0949FEF92281A903421913FAAED6EABF2F1691B3B578102F9D0F6C1A3225)
2. Select the atomic service for which you want to configure a business domain name from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/SJ6y8Uw0S1qSpFdyhtjfCA/en-us_image_0000002598389071.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1EF11E90F6EAC84A45E4DD273C5FA1B30CF2C955893A8E9508257F0A844ACF0)
3. In the navigation pane on the left, choose Basic services > Domain names. The page for domain name configuration is displayed.
4. Click the Business domain names tab, and then click Download the configuration file.
  The configuration file is named in the APPID.txt format. For example, if the app ID of your atomic service is *XXX*, the name of the downloaded configuration file is *XXX*.txt.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/MPNXcFqtSomKUVP3CrYljw/en-us_image_0000002514563230.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=237E20ACF3CBDBBD4726F8A6778E7EA496A0865A3E402450E6CD6F7EF676254E)
5. Store the downloaded configuration file in the root directory of the domain name, for example, test.com.cn/*XXX*.txt. Ensure that the configuration file can be accessed successfully.

#### Configuring Business Domain Names

1. On the page for domain name configuration, click the Business domain names tab, and click Modify to start configuration.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/m_VuhhxUSZynlhQgBio7Mg/en-us_image_0000002218037510.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7F271C6D933A4725056450B37B1A81310A87D4895B9663490F6FCC5D62D9F54)
2. Configure business domain names in the Configure business domain name dialog box. Each line can have only one domain name configured.
  A business domain name must start with **https://**. It can contain a maximum of 128 characters and consists of only uppercase letters, lowercase letters, digits, hyphens (-), and periods (.).
  - A maximum of 100 business domain names can be configured for an app ID, and a maximum of 100 app IDs can be configured for a business domain name.
  - Only the HTTPS protocol is supported.
  - An IP address or localhost cannot be used as a domain name.
  - Domain names for an iframe need to be configured.
  - After the primary domain name is configured, all its subdomains can be accessed directly.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/HjdmVj21QG-KOrSWaDoCIQ/en-us_image_0000002231901781.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B9C81A759960A4D1CA93E85A047E520F17FA8786CC331294EF910BFFC7B8235)
3. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/aLwzXQxsTfyiif4ui8i_bQ/en-us_image_0000002208194385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E2C3E213121621A559E581838E5D71CAC2BC9FC691556C41004A5D8923C8F14) at the end of the last line to add a domain name. You can configure a maximum of 100 domain names. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/KHAHdeHHRG-6TxOnO2a6tA/en-us_image_0000002172708252.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=11A2E27F075B1E6EDA514983451E499D4BA384DB40537127F1B0AC016A52E52F) at the end of a line to delete a domain name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/X5kk0_tpRJG7xco53txYeg/en-us_image_0000002231903553.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=52F863EC5B3F60AD82205F99ABBBB53DDE63547DDC8C47BEC01C88216902891A)
4. During domain name configuration, if the message "Invalid domain names exist." is displayed, you can click Learn more next to the message to view the error details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/gqfncEPvRZm-fBmGPmzjQw/en-us_image_0000002196623564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=CABB7288892EE2D193D7E10336850A22278842BA3AEAB8C4F2798D002C8CCBE9)
5. Modify the domain name based on the error message displayed.
  The possible causes are as follows.
  | Cause | Solution |
  | --- | --- |
  | The configuration file is not stored in the root directory of the domain name. | Store the downloaded configuration file in the root directory of the domain name and ensure that the configuration file can be accessed successfully. |
  | Invalid protocol header of the domain name. | Configure a domain name starting with **https://**. |
  | An IP address cannot be used as a domain name. | Modify the domain name to a valid one. |
  | The local domain name **localhost** cannot be used. | Modify the domain name to a valid one. |
  | Invalid domain name format. A domain name consists of only uppercase letters, lowercase letters, digits, hyphens (-), and periods (.). | Delete invalid characters from the domain name. |
  | The domain name exceeds 128 characters. | Make sure that the domain name contains a maximum of 128 characters. |
  | Unsupported domain name for security reasons. | The domain name is in the domain name blocklist and has been banned globally. Use a valid one. |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/Sgy6JiHyTBieQeUdA7F9EQ/en-us_image_0000001929468978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=4237CCCEE81AB2C0BA324933CFCA3A0C4B23DB4C172C594AF41EAE7FEB968211)
6. After configuring domain names as instructed, submit them for review. If the message "Submitted." is displayed, the domain names are added successfully. Click OK to return to the Business domain names tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/sWFbfTvQRhK0NZT71rcKyQ/en-us_image_0000002010389512.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=92EC8141CD34CB0B558EDAD230BC27BFE568CEABBE24C28EB3DD69FE6FC37E69)
7. You can see the configured domain names, number of configured domain names, and the maximum number of domain names you can configure on the Business domain names tab page.
  If you want to modify or delete an existing domain name, click **Modify**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/Av6euFE5S9-XdrDHrFvfXQ/en-us_image_0000002219888474.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3F986930C56942A2E99C5729B23A3597F06C53BB97B54757F36F3CE7637C9CE)

#### Bypassing Domain Name Verification

During atomic service development, you can enable the **Waive restrictions for services under development** function on a HarmonyOS device to bypass WebView business name verification. To do so, take the following steps:

1. Go to Settings > About on your phone and keep tapping the build number until a message indicating that you have entered the developer mode is displayed.
2. Go to Settings > System and tap Developer options.
3. In the Apps area, enable the Waive restrictions for services under development function.

After the preceding operations, business domain names will not be verified when you run an atomic service version on a device if it has not been officially released.

After configuring business domain names, you are advised to disable this function and perform testing on the atomic service on various platforms to ensure that these business domain names are correctly configured.
