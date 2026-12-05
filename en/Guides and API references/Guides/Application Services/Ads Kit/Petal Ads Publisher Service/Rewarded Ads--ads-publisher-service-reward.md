---
title: "Rewarded Ads"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-reward
fileName: ads-publisher-service-reward
lang: en
section: "Guides and API references > Guides > Application Services > Ads Kit > Petal Ads Publisher Service"
updated: "2026-12-02 11:48:57"
---
# Rewarded Ads

#### Use Cases

Rewarded ads are full-screen video ads that users can watch in exchange for in-app rewards.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/bbTpRIAbT4OgfAwXFacjjg/en-us_image_0000002828550175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C7EB1E543EAACC64B0BDFB194499DA19F36BF15779262AB16AB4D3430AB9A62)

#### Constraints

This ad format supports phones, tablets, and PCs/2-in-1 devices.

For a PC/2-in-1 device, ensure that the Intelligent Promotion Service version on the device is 8.4.80.300 or later. You can check the version by going to **Settings** > **Apps & services** > **More apps**.

#### API Description

| API | Description |
| --- | --- |
| [loadAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadad)(adParam: AdRequestParams, adOptions: AdOptions, listener: AdLoadListener): void | Requests an ad for a single ad unit. It uses **AdRequestParams** and **AdOptions** for setting ad request parameters and **AdLoadListener** for listening for ad request callbacks. |
| [showAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#advertisingshowad)(ad: Advertisement, options: AdDisplayOptions, context?: common.UIAbilityContext): void | Displays ads. It uses **AdDisplayOptions** to set ad display parameters. Note: To ensure that ads can be correctly displayed, this API must be used together with the ad request API. |

#### Development Procedure

#### Requesting an Ad

1. Import required modules.
  ```
  import { abilityAccessCtrl, common, PermissionRequestResult } from '@kit.AbilityKit';
  import { advertising, identifier } from '@kit.AdsKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Obtain the OAID.
  To push ads to users more precisely, add the **oaid** attribute to [AdRequestParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adrequestparams).
  Follow the [description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/oaid-service) to obtain the OAID.
  When using the test ad unit provided in the following example, you must obtain the OAID.
3. Request an ad for a single ad unit.
  Create an **AdLoader** object, use the [loadAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#loadad) method of **AdLoader** to request the ad, and use [AdLoadListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adloadlistener) to track the ad loading status.
  The following table describes the key parameters for requesting an ad.
  | Parameter | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | adType | number | No | Type of the requested ad. The value is **7** for rewarded ads. If this parameter is left empty, the native ad type is used by default. |
  | adId | string | Yes | Ad unit ID. - For ad debugging purposes, you can use the test ad unit ID **j2mh81xmqs**. - For official ad delivery, you need to apply for a formal ad unit ID. Before app release, go to [Petal Ads Publisher Service](https://developer.huawei.com/consumer/en/monetize), click **Start now**, and sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) to apply for a formal ad unit. For details, please refer to [Adding/Enabling an Ad Unit](https://developer.huawei.com/consumer/en/doc/monetize/addunit-0000001051321846). |
  | oaid | string | No | OAID, which is used for personalized ad delivery. If this parameter is left empty, personalized ads cannot be obtained. |
  The sample code is as follows:
  ```
  @Entry
  @Component
  struct Index {
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    build() {
      Column() {
        Button('LoadAd')
          .onClick(async () => {
            await this.loadAd();
          })
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
    }
  
    private async loadAd(): Promise<void> {
      // Ad request callback listener.
      const adLoadListener: advertising.AdLoadListener = {
        // Called when the ad request fails.
        onAdLoadFailure: (errorCode: number, errorMsg: string) => {
          hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
        },
        // Called when the ad request is successful.
        onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
          hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
          // ...
        }
      };
      // Ad request parameters.
      const adRequestParams: advertising.AdRequestParams = {
        // 'j14rx3xtac' is a dedicated test ad unit ID. Before releasing your app, replace the test ad unit ID with the formal one.
        adId: 'j14rx3xtac',
        // Rewarded ad.
        adType: 7,
        // OAID.
        oaid: await requestOAID(this.context)
      };
      // Ad configuration parameters, which can be set based on the project requirements.
      const adOptions: advertising.AdOptions = {};
      // Create an AdLoader ad object.
      const adLoader: advertising.AdLoader = new advertising.AdLoader(this.context);
      try {
        // Call the API for requesting ads.
        adLoader.loadAd(adRequestParams, adOptions, adLoadListener);
      } catch (e) {
        hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${e.code}, message is ${e.message}`);
      }
    }
  }
  
  async function requestOAID(context: Context): Promise<string | undefined> {
    // Request user permission for Activity tracking for this app.
    let isPermissionGranted: boolean = false;
    try {
      const atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
      const result: PermissionRequestResult =
        await atManager.requestPermissionsFromUser(context, ['ohos.permission.APP_TRACKING_CONSENT']);
      isPermissionGranted = result.authResults[0] === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    } catch (err) {
      hilog.error(0x0000, 'testTag', `Failed to request permission. Code is ${err.code}, message is ${err.message}`);
    }
    if (isPermissionGranted) {
      hilog.info(0x0000, 'testTag', 'Succeeded in requesting permission');
      try {
        const oaid = await identifier.getOAID();
        hilog.info(0x0000, 'testTag', 'Succeeded in getting OAID');
        return oaid;
      } catch (err) {
        hilog.error(0x0000, 'testTag', `Failed to get OAID. Code is ${err.code}, message is ${err.message}`);
      }
    } else {
      hilog.error(0x0000, 'testTag', 'Failed to request permission. User rejected');
    }
    return undefined;
  }
  ```

#### Subscribing to an Event

1. Import required modules.
  ```
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Subscribe to an event.
  Subscribe to the **com.huawei.hms.pps.action.PPS_REWARD_STATUS_CHANGED** event to track changes on the rewarded ad page and receive reward information.
  After subscribing to the common event, you can obtain the status changes of the rewarded ad page and the reward information from **parameters** of [CommonEventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventdata).
  - Use reward_ad_status as the key to obtain the status changes of the rewarded ad page. The following table lists the involved page status changes.
    | Page Status Change | Description |
    | --- | --- |
    | onAdOpen | An ad is opened. |
    | onAdClick | An ad is clicked. |
    | onAdClose | An ad is closed. |
    | onAdReward | A user earns a reward from the ad. |
    | onVideoPlayBegin | The ad video playback starts. |
    | onVideoPlayEnd | The ad video playback ends. |
  - Use reward_ad_data as the key to obtain the reward information, including:
    - rewardType: name of the reward item.
    - rewardAmount: quantity of the reward item.
  The sample code is as follows:
  ```
  const KEY_REWARD_DATA = 'reward_ad_data';
  const KEY_REWARD_STATUS = 'reward_ad_status';
  
  export class RewardAdStatusHandler {
    // Used to save the created subscriber object for subsequent subscription and unsubscription.
    private subscriber: commonEventManager.CommonEventSubscriber | null = null;
  
    // Subscription method, which must be called each time before an ad is displayed.
    public registerPPSReceiver(): void {
      if (this.subscriber) {
        this.unRegisterPPSReceiver();
      }
      // Subscriber information.
      const subscribeInfo: commonEventManager.CommonEventSubscribeInfo = {
        events: ['com.huawei.hms.pps.action.PPS_REWARD_STATUS_CHANGED'],
        // Setting publisherBundleName to com.huawei.hms.adsservice indicates that the subscriber accepts and processes only events from this specific package.
        // If publisherBundleName is not explicitly declared, the subscriber may receive forged events from other package names, resulting in security issues or misleading.
        publisherBundleName: 'com.huawei.hms.adsservice'
      };
      // Callback for subscriber creation.
      commonEventManager.createSubscriber(subscribeInfo, (err: BusinessError, commonEventSubscriber:
        commonEventManager.CommonEventSubscriber) => {
        if (err) {
          hilog.error(0x0000, 'testTag', `Failed to create subscriber. Code is ${err.code}, message is ${err.message}`);
          return;
        }
        hilog.info(0x0000, 'testTag', 'Succeeded in creating subscriber');
        this.subscriber = commonEventSubscriber;
        // Callback for common event subscription.
        commonEventManager.subscribe(this.subscriber, (err: BusinessError, commonEventSubscriber:
          commonEventManager.CommonEventData) => {
          if (err) {
            hilog.error(0x0000, 'testTag', `Failed to subscribe. Code is ${err.code}, message is ${err.message}`);
          } else {
            hilog.info(0x0000, 'testTag', 'Succeeded in subscribing data');
            const status: string = commonEventSubscriber?.parameters?.[KEY_REWARD_STATUS];
            switch (status) {
              case 'onAdOpen':
                hilog.info(0x0000, 'testTag', 'Status is onAdOpen');
                break;
              case 'onAdClick':
                hilog.info(0x0000, 'testTag', 'Status is onAdClick');
                break;
              case 'onAdClose':
                hilog.info(0x0000, 'testTag', 'Status is onAdClose');
                this.unRegisterPPSReceiver();
                break;
              case 'onAdReward':
                const rewardData: Record<string, string | number> = commonEventSubscriber?.parameters?.[KEY_REWARD_DATA];
                const rewardType: string = rewardData?.rewardType as string;
                const rewardAmount: number = rewardData?.rewardAmount as number;
                hilog.info(0x0000, 'testTag', `Status is onAdReward. Type is ${rewardType}, Amount is ${rewardAmount}`);
                break;
              case 'onVideoPlayBegin':
                hilog.info(0x0000, 'testTag', 'Status is onVideoPlayBegin');
                break;
              case 'onVideoPlayEnd':
                hilog.info(0x0000, 'testTag', 'Status is onVideoPlayEnd');
                break;
              default:
                break;
            }
          }
        });
      });
    }
  
    // Cancel the subscription.
    public unRegisterPPSReceiver(): void {
      commonEventManager.unsubscribe(this.subscriber, (err: BusinessError) => {
        if (err) {
          hilog.error(0x0000, 'testTag', `Failed to unsubscribe. Code is ${err.code}, message is ${err.message}`);
        } else {
          hilog.info(0x0000, 'testTag', 'Succeeded in unsubscribing');
          this.subscriber = null;
        }
      });
    }
  }
  ```

#### Displaying an Ad

1. Import required modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { advertising } from '@kit.AdsKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  // File created during event subscription.
  import { RewardAdStatusHandler } from './RewardAdStatusHandler';
  ```
2. Display the ad.
  Call the [showAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#advertisingshowad) method to display an ad. The **ads** parameter indicates the ad information returned from the [ad request](#requesting-an-ad). Before displaying an ad, register a listener defined in [event subscription](#subscribing-to-an-event).
  The sample code is as follows:
  ```
  @Entry
  @Component
  struct Index {
    private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    build() {
      // ...
    }
  
    private async loadAd(): Promise<void> {
      // Ad request callback listener.
      const adLoadListener: advertising.AdLoadListener = {
        // Called when the ad request fails.
        onAdLoadFailure: (errorCode: number, errorMsg: string) => {
          hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
        },
        // Called when the ad request is successful.
        onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
          hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
          try {
            // Register a rewarded ad status listener.
            new RewardAdStatusHandler().registerPPSReceiver();
            // Ad display parameters, which can be set based on the project requirements.
            const adDisplayOptions: advertising.AdDisplayOptions = {
              // Whether to mute the ad.
              mute: true,
              // ...
            };
            // Here, ads[0] refers to the first ad that has been obtained. You can choose the ad to display based on the project requirements.
            advertising.showAd(ads[0], adDisplayOptions, this.context);
          } catch (e) {
            hilog.error(0x0000, 'testTag', `Failed to show ad. Code is ${e.code}, message is ${e.message}`);
          }
        }
      };
      // ...
    }
  }
  ```

#### Validating Server-Side Verification Callbacks for Rewarded Ads

A server-side verification callback is a URL request, with specified query parameters, sent by Petal Ads to notify the media app server that a user should be rewarded for interacting with a rewarded video ad. This mechanism provides an effective way for protection against spoofing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/hx3ycsdaTIyP6bMiuPFFGA/en-us_image_0000002828670105.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=31CA1B3A88F8F404516E1791D376E3DCD485612A7918B96FAE1B3D36ED55F1AE)

#### What You Need to Know About Rewarding a User

- When rewarding users, balance user experience with reward verification. Server-side callbacks may be delayed. We recommend that the client immediately reward the user, and then verify all rewards upon receiving the server-side callback. This approach ensures the eligibility of granted rewards while providing a good user experience.
- For some apps, where reward eligibility is critically important, delays in granting rewards are acceptable. In this case, the recommended approach is to wait until the server-side verification callback is completed before granting rewards to users.

#### Validating Server-Side Verification Callbacks

Callbacks are available only after your app has been released on AppGallery for more than 12 hours.

1. Configure reward information for a rewarded ad.
  Sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en), go to **My apps**, click **Add ad unit**, select **Rewarded**, and click **Next**. On the page that is displayed, set the reward type and quantity, click **Advanced settings**, and set the server-side verification URL, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/qURMv-LmQOeurm3_zQg40A/en-us_image_0000002800270214.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=21E65AF15551EE511A89BE811323AE50AEAB6B7E3B84465F3129C1DE7E71D654)
2. (Optional) Set **customData** and **userId**.
  You can set **customData** and **userId** before [displaying an ad in step 2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-reward#displaying-an-ad). The sample code is as follows:
  ```
  import { advertising } from '@kit.AdsKit';
  
  // Ad display parameters, which can be set based on the project requirements.
  const adDisplayOptions: advertising.AdDisplayOptions = {
    // Whether to mute the ad.
    mute: true,
    // Set custom data.
    customData: 'CUSTOM_DATA',
    // Set a custom user ID.
    userId: '1234567'
  };
  ```
  If **customData** and **userId** are not set, reward grant events can still be reported, but the two parameters will not be present in the server-side callback. If you want to set **customData** and **userId**, set them before showing the ad and ensure that the URL-encoded values of both parameters do not exceed 1024 characters. Failing to meet these requirements can affect the server-side verification.
3. Obtain the content to be verified.
  After a user watches a rewarded ad, the Petal Ads server sends the parameters to be verified as well as **keyId** and **sign** to the [verification URL in step 1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-reward#validating-server-side-verification-callbacks), for example, **https://[www.example.com/feedback](http://www.example.com/feedback)**. Request example:
  ```
  {
      "adId" : "j14rx3xtac",
      "data" : "CUSTOM_DATA",
      "keyId" : "12345678",
      "rewardAmount" : "10",
      "rewardName" : "Gold coin",
      "newSign" : "OA33u6mypnhE4hbmF32N/ibYi1uXt72nDDyYMwjDI6JXVVFKePZYo4F7Fuk2MaG......",
      "uniqueId" : "3361626337333932313435313430373438383561376265636130393939313166",
      "userId" : "1234567"
  }
  ```
  The following table describes the query parameters for server-side verification callbacks.
  | Parameter | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | adId | String | Yes | ID of a rewarded video ad unit. |
  | data | String | No | Custom data string. |
  | keyId | String | Yes | Key used to verify callbacks. |
  | rewardAmount | String | No | Reward quantity. |
  | rewardName | String | No | Reward item. |
  | sign | String | Yes | Callback signature. |
  | newSign | String | Yes | Callback signature of the new version. |
  | uniqueId | String | Yes | Hexadecimal identifier generated for each reward grant event. |
  | userId | String | No | User ID. |
  | eventType | String | No | Event type. |
4. Encapsulate the content to be verified.
  The format of content to be verified (excluding **sign** and **keyId**) is as follows:
  adId={adId}&data={data}&rewardAmount={rewardAmount}&rewardName={rewardName}&uniqueId={uniqueId}&userId={userId}
  In the format, parameter values are enclosed in {} and the parameter sequence cannot be changed. If a parameter is null or left empty, do not add it to the URL. Then, use SHA-256 to calculate a hash value for **paramContentData**. The sample code is as follows:
  ```
  String adId = request.getParameter("adId");
  String data = request.getParameter("data");
  // ...
  String userId = request.getParameter("userId");
  String param = "adId=" + adId + "&data=" + data + "&rewardAmount=" + rewardAmount + "&rewardName=" + rewardName + "&uniqueId=" + uniqueId + "&userId=" + userId;
  // The value of sha256Value is in lowercase.
  String sha256Value = Sha256Util.digest(param);
  byte[] paramContentData = sha256Value.getBytes(Charset.forName("UTF-8"));
  ```
  You can calculate the hash value by referring to the following utility class:
  ```
  public static String digest(String message) {
    if (TextUtils.isEmpty(message)) {
      return "";
    }
    byte[] content = message.getBytes(StandardCharsets.UTF_8);
    return bytesToHexString(digest(content));
  }
  
  public static byte[] digest(byte[] data) {
    try {
      MessageDigest md = MessageDigest.getInstance("SHA-256");
      return md.digest(data);
    } catch (NoSuchAlgorithmException e) {
      LOGGER.error("sha256 NoSuchAlgorithmException");
    }
    return new byte[]{};
  }
  
  public static String bytesToHexString(byte[] bytes) {
    if (null == bytes) {
      return "";
    }
    StringBuilder sb = new StringBuilder();
    for (int i = 0; i < bytes.length; i++) {
      String hex = Integer.toHexString(0xFF & bytes[i]);
      if (hex.length() == 1) {
        sb.append('0');
      }
      sb.append(hex);
    }
    return sb.toString();
  }
  ```
5. Obtain the public key list.
  a. Sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) and click **Account** to view your account information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/oCSQZWOORF6xO1hV0gtMng/en-us_image_0000002800110282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=164C4EF9EA3731ACE9BA752AFBCEFC8E56632742D62AF26288D6025056C3C7F4)
  Click **Obtain key**. In the dialog box that is displayed, obtain the publisher ID and key.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/o0OVQEwkRRSbQxd5YzNl4Q/en-us_image_0000002828550177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FA8B4F73D4946DB7DE265260ACE0370AE94B20CA1855BC5F4C605359C643819)
  b. Use the API URL of the site to which the release location of your app belongs, to obtain the public key list. The API URLs of different sites are as follows:
  - Chinese mainland: https://ppscrowd-drcn.op.hicloud.com/action-lib-track/publickeys
  Generate an HMAC-SHA256 signature of the body using the key, set the signature in **Authorization**, and set the publisher ID and **Authorization** in the header. The sample code is as follows:
  ```
  String data = "";
  String url = "https://ppscrowd-dre.op.dbankcloud.com/action-lib-track/publickeys";
  String authorization = "Digest validTime=\"{0}\", response=\"{1}\"";
  // Publisher ID.
  String userId = "YOUR_PUBLISHER_ID";
  // Key.
  String key = "YOUR_KEY";
  
  HttpClient httpclient = HttpClients.createDefault();
  HttpGet request = new HttpGet();
  try {
      // Use the key to generate an HMAC-SHA256 signature of the body, and set the signature in Authorization.
      String validTime = String.valueOf(System.currentTimeMillis());
      String body = validTime + ":/publickeys";
      byte[] keyBytes = Base64.decodeBase64(key);
      byte[] bodyBytes = body.getBytes(Charsets.UTF_8);
  
      Mac mac = Mac.getInstance("HmacSHA256");
      SecretKey secretKey = new SecretKeySpec(keyBytes, "HmacSHA256");
      mac.init(secretKey);
      byte[] signatureBytes = mac.doFinal(bodyBytes);
  
      String signature = (signatureBytes == null) ? null : Hex.encodeHexString(signatureBytes);
      authorization = MessageFormat.format(authorization, validTime, signature);
      // Set the publisher ID and Authorization in the header.
      request.setURI(new URI(url));
      request.setHeader("userId", userId);
      request.setHeader("Authorization", authorization);
      HttpResponse response = httpclient.execute(request);
      data = EntityUtils.toString(response.getEntity());
  } catch (Exception e) {
      System.out.println(e.getMessage());
  }
  ```
  The data message body is returned (**publicKey** has been anonymized):
  ```
  {
      "keys": [
          {
              "keyId":"12345678",
              "publicKey":"LS0tLS1*******************************************************"
          },
          {
              "keyId": "22345678",
              "publicKey":"LS0tLS1*******************************************************"
          }
      ]
  }
  ```
  Response structure:
  | Parameter | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | keys | List<key> | Yes | Public key list. |
  - key structure:
  | Parameter | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | keyId | String | Yes | Key ID. |
  | publicKey | String | Yes | Public key. |
6. Perform verification.
  a. Use **keyId** to find the Base64-encoded public key from the public key list.
  b. Use **paramContentData**, **publicKey**, **newSign**, and **SHA256withRSA/PSS** as input parameters to perform verification.
  The sample code is as follows:
  ```
  public static boolean verify(byte[] data, String publicKey, String newSign, String signatureAlgorithm) {
      try {
          byte[] keyBytes = base64Decode(publicKey);
          X509EncodedKeySpec keySpec = new X509EncodedKeySpec(keyBytes);
          KeyFactory keyFactory = KeyFactory.getInstance("RSA");
          PublicKey publicK = keyFactory.generatePublic(keySpec);
          Signature signature = Signature.getInstance(signatureAlgorithm);
          signature.initVerify(publicK);
          signature.update(data);
          return signature.verify(base64Decode(newSign));
      } catch (InvalidKeyException | SignatureException | UnsupportedEncodingException | InvalidKeySpecException | NoSuchAlgorithmException e) {
          return false;
      }
  }
  
  private static byte[] base64Decode(String encoded) throws UnsupportedEncodingException {
      return Base64.decodeBase64(encoded.getBytes("UTF-8"));
  }
  ```

#### Testing a Rewarded Ad

When testing rewarded ads, use test ad unit IDs, which are used only for debugging and cannot be used for ad monetization. Before app release, go to [Petal Ads Publisher Service](https://developer.huawei.com/consumer/en/monetize), click **Start now**, sign in to [Petal Publisher Center](https://developer.huawei.com/consumer/en/service/ads/publisher/html/index.html?lang=en) to apply for a formal ad unit, and replace the test ad unit ID with the formal one. For details, please refer to [Adding/Enabling an Ad Unit](https://developer.huawei.com/consumer/en/doc/monetize/addunit-0000001051321846).

The following table lists the dedicated ad unit IDs for rewarded ad testing.

| Ad Format | Test Ad Unit ID | Display Format | Aspect Ratio | Promotion Type |
| --- | --- | --- | --- | --- |
| Rewarded ad | j14rx3xtac | Image | 16:9 | App download |
| Rewarded ad | j2mh81xmqs | Video | 9:16 | Web page promotion |
