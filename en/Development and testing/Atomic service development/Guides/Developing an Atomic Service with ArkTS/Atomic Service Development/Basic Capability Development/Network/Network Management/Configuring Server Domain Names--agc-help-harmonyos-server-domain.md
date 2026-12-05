---
title: "Configuring Server Domain Names"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/agc-help-harmonyos-server-domain
fileName: agc-help-harmonyos-server-domain
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Network > Network Management"
updated: "2026-11-19 02:50:30"
---
# Configuring Server Domain Names

To standardize the range of domain names for accessing your atomic service, improve review and release efficiency, and enhance platform compliance and security, you are encouraged to request open-to-use server domain names before releasing your atomic service. Users will access your atomic service based on the configured domain names. This ensures a safe network environment and enhances user trust and satisfaction. With the domain name management capability, a global blocklist of domain names can be added periodically and automatically, ensuring smooth network functioning and secure data transmission.

The domain name management capability will be rolled out alongside ROM upgrades. To avoid impacting the use of released atomic services, you are advised to configure server domain names in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). If you have not configured a domain name for your atomic service in AppGallery Connect, the Internet access requested by your atomic service will be intercepted. As a result, user experience will be impacted.

#### Prerequisites

- Your developer account has passed identity verification, and is registered in the Chinese mainland.
- Only atomic services with API version 11 or later support the server domain name configuration.

#### Quota Limit

You can modify server domain names up to 50 times for each atomic service by default each calendar month. Each time a modification is made, the remaining quota decreases by one.

If such quota fails to meet your actual needs, send an email to Huawei's operations team for adjustment. After receiving your email, Huawei's operations personnel will arrange a support specialist for you within 1 to 3 working days. Your email should comply with the following format:

- Email address: atomicservice@huawei.com
- Email subject: [Server domain name configuration]-[Atomic service name]-[App ID]-[Developer ID]. For details about how to query an app ID, please refer to Viewing App Basic Information.
- Email body: Please describe the reason for requesting an adjustment to the quota limit.

#### Configuring Server Domain Names

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/v4dPeuheRtmjW2TJkFXiGg/en-us_image_0000002505422064.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AC426B9356860D72BBDCC7DB57E05C6B8D3E4BFF60BA3E828B87A749812DCFB)
2. Select the atomic service for which you want to configure a server domain name from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/B4jopbrjS3KYb18wlGyPPg/en-us_image_0000002567949442.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BE0BC2360FB14A8970E276D70F4760E12F1318D7D5ED894559448A827469960)
3. In the navigation pane on the left, choose Basic services > Domain names. The page for domain name configuration is displayed.
4. Click the Server domain names tab. You can configure domain names of the httpRequest, webSocket, download, and upload server types. Click Modify to start configuration.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/h1gNrPTeSKGZjd5fy-pCKw/en-us_image_0000002546040489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=26235F5B34946193436A99CA4419BE1A87D88A72DB6C1110C0CD0EDEF07AF699)
5. In the Configure server domain name dialog box, enter domain names you want to add in the corresponding text box based on the server type.
  A domain name can contain a maximum of 128 characters and consists of only uppercase letters, lowercase letters, digits, hyphens (-), and periods (.). Separate multiple domain names with a semicolon (;).
  - Only the HTTPS and WSS protocols are supported.
  - An IP address or localhost cannot be used as a domain name.
  - Domain names in the global blocklist cannot be used.
  - A maximum of 200 domain names can be configured for a single server.
  | Configuration Item | Description |
  | --- | --- |
  | Valid httpRequest domain name | Domain name of the httpRequest server, which starts with https://, and can be configured in either of the following ways: Configuring a portFor example, if the domain name is set to **https://myserver.com:8080**, requests can only be sent to that address. Sending a request to URLs like https://myserver.com and https://myserver.com:9091 will fail. Not configuring a portFor example, if the domain name is set to **https://myserver.com**, request URLs cannot contain a port number. Even sending a request to default port 443 (that is, https://myserver.com:443) will fail. |
  | Valid webSocket domain name | Domain name of the webSocket server, which starts with wss://, and does not require port configuration. By default, requests to all ports under the domain name are permitted. |
  | Valid download domain name | Domain name of the download server, which starts with https://, and can be configured in either of the following ways: Configuring a portFor example, if the domain name is set to **https://myserver.org:8080**, requests can only be sent to that address. Sending a request to URLs like https://myserver.org and https://myserver.download:9091 will fail. Not configuring a portFor example, if the domain name is set to **https://myserver.org**, request URLs cannot contain a port number. Even sending a request to default port 443 (that is, https://myserver.org:443) will fail. |
  | Valid upload domain name | Domain name of the upload server, which starts with https://, and can be configured in either of the following ways: Configuring a portFor example, if the domain name is set to **https://myserver.net:8080**, requests can only be sent to that address. Sending a request to URLs like https://myserver.net and https://myserver.net:9091 will fail. Not configuring a portFor example, if the domain name is set to **https://myserver.net**, request URLs cannot contain a port number. Even sending a request to default port 443 (that is, https://myserver.net:443) will fail. |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/oJHqnUZbR_iS9NlM51Ov5g/en-us_image_0000002252808873.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC0F6E155FC4E1A8E8F191FEB59159D4EAE15D189071D685EBF7188BBFAA28F0)
6. During domain name configuration, if the message "Invalid domain names exist." is displayed, you can click Learn more next to the message to view the error details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/gtm0VQEnTfi3BiCIfToTwQ/en-us_image_0000002046421457.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A99B93B59B6551933E74840AB621729934EDF9050D6561E29F2BC9D515A0635)
7. Modify the domain name based on the error message displayed.
  The possible causes are as follows.
  | Cause | Solution |
  | --- | --- |
  | Invalid protocol header of the domain name. | Modify the protocol header to a valid one based on the type of the server domain name. An httpRequest, download, or upload domain name must start with https://.A webSocket domain name must start with wss://. |
  | An IP address cannot be used as a domain name. | Modify the domain name to a valid one. |
  | The local domain name **localhost** cannot be used. | Modify the domain name to a valid one. |
  | Invalid domain name format. A domain name can consist of only uppercase letters, lowercase letters, digits, hyphens (-), and periods (.). | Delete invalid characters from the domain name. |
  | The domain name contains a port number. | Delete the port number in the webSocket domain name. By default, requests to all ports under the domain name are permitted. |
  | The domain name exceeds 128 characters. | Make sure that the domain name contains a maximum of 128 characters. |
  | Unsupported domain name for security reasons. | The domain name is in the domain name blocklist and has been banned globally. Use a valid one. |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/JbH5LU0OTJOMmKmShZi_aw/en-us_image_0000002252814245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=B77AA24E3AC0A9E22148757DF908A6061855F848F5AFF9CFC8BF1B13B07E4FF2)
8. After configuring domain names as instructed, submit them for review. If the message "Submitted." is displayed, the domain names are added successfully. Click OK to return to the Server domain names tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/ycmPTsr5TVyiBHO0tIA41Q/en-us_image_0000001929309610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=391DC89F2DF68083718B64F9A18E3D21CE3E16EE6827639E19F83FB6197D6A2B)
9. You can see the configured domain names, number of configured domain names, and the maximum number of domain names you can configure for different server types on the Server domain names tab page.
  If you want to modify or delete an existing domain name, click **Modify**.
  The added or updated domain name will take effect 24 hours later.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/rfyGqeS3SdGftrn_v3xFCw/en-us_image_0000002225192772.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B014D388D81BD670DB5C0F8A23E854878DCA0103281F768CD218DE2842C026F)

#### Bypassing Domain Name Verification

During atomic service development, you can enable the **Waive restrictions for services under development** function on a HarmonyOS device to bypass domain name verification. To do so, take the following steps:

1. Go to Settings > About on your phone and keep tapping the build number until a message indicating that you have entered the developer mode is displayed.
2. Go to Settings > System and tap Developer options.
3. In the Apps area, enable the Waive restrictions for services under development function.

After the preceding operations, server domain names will not be verified when you run an atomic service version on a device if it has not been officially released.

After configuring server domain names, you are advised to disable this function and perform testing on the atomic service on various platforms to ensure that these server domain names are correctly configured.
