---
title: "@ohos.advertising (Ads Service Framework)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising
fileName: js-apis-advertising
lang: en
section: "Guides and API references > API references > Application Services > Ads Kit > ArkTS APIs"
updated: "2026-12-02 11:54:47"
---
# @ohos.advertising (Ads Service Framework)

The advertising module provides APIs for requesting and displaying ads.

**Note:**

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { advertising } from '@kit.AdsKit';
```

#### advertising.showAd

showAd(ad: Advertisement, options: AdDisplayOptions, context?: common.UIAbilityContext): void

Shows a full-screen ad.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| ad | [Advertisement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertisement#advertisement) | Yes | Ad object. |
| options | [AdDisplayOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#addisplayoptions) | Yes | Ad display parameters. |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | No | Context of the UIAbility. If not set, it is obtained from api: [@ohos.app.ability.common](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common). |

**Error codes**

For details about the following error codes, see [Ads Service Framework Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. |
| 21800001 | System internal error. |
| 21800004 | Failed to display the ad. |

**Note:**

1. To ensure that ads can be displayed correctly, this API must be used together with the ad request API.
2. This API only supports displaying rewarded ads and interstitial ads.

**Example**

For details about how to obtain the context, see [Acquisition of Context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#acquisition-of-context).

```
import { common } from '@kit.AbilityKit';
import { advertising } from '@kit.AdsKit';

function showAd(ad: advertising.Advertisement, context?: common.UIAbilityContext): void {
  // Ad display parameters. You can set the parameters based on the project requirements.
  const adDisplayOptions: advertising.AdDisplayOptions = {};
  // Show the ad.
  advertising.showAd(ad, adDisplayOptions, context);
}
```

#### advertising.getAdRequestBody12+

getAdRequestBody(adParams: AdRequestParams[], adOptions: AdOptions): Promise<string>

Obtains the body of an ad request. This API uses a promise to return the result (this API is only open to some pre-installed system applications).

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| adParams | [AdRequestParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adrequestparams)[] | Yes | Ad request parameters. **Note**: The adId parameter in the request body can be empty. |
| adOptions | [AdOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adoptions) | Yes | Ad configuration parameters. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the ad data of the string type. |

**Error codes**

For details about the following error codes, see [Ads Service Framework Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 21800001 | System internal error. |

**Example**

```
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function getAdRequestBody(adRequestParamsArray: advertising.AdRequestParams[]): Promise<void> {
  // Ad configuration options. You can set the options based on the project requirements.
  const adOptions: advertising.AdOptions = {};
  await advertising.getAdRequestBody(adRequestParamsArray, adOptions).then((data: string) => {
    hilog.info(0x0000, 'testTag', `Succeeded in getting ad request body. Data is ${data}`);
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', `Failed to get ad request body. Code is ${error.code}, message is ${error.message}`);
  });
}
```

#### advertising.parseAdResponse12+

parseAdResponse(adResponse: string, listener: MultiSlotsAdLoadListener, context: common.UIAbilityContext): void

Parses and processes the body of an ad response (this API is only open to some pre-installed system applications).

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| adResponse | string | Yes | Ad response body. |
| listener | [MultiSlotsAdLoadListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#multislotsadloadlistener) | Yes | Callback listener for requesting ads. |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | Context of the UIAbility. |

**Error codes**

For details about the following error codes, see [Ads Service Framework Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. |
| 21800001 | System internal error. |
| 21800005 | Failed to parse the ad response. |

**Example**

For details about how to obtain the context, see [Acquisition of Context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#acquisition-of-context).

```
import { common } from '@kit.AbilityKit';
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

function parseAdResponse(adResponse: string, context: common.UIAbilityContext): void {
  // Listen for the ad parsing callback.
  const multiSlotsAdLoaderListener: advertising.MultiSlotsAdLoadListener = {
    onAdLoadFailure: (errorCode: number, errorMsg: string) => {
      hilog.error(0x0000, 'testTag', `Failed to load multiSlots ad. Code is ${errorCode}, message is ${errorMsg}`);
    },
    onAdLoadSuccess: (ads: Map<string, Array<advertising.Advertisement>>) => {
      hilog.info(0x0000, 'testTag', 'Succeeded in loading multiSlots ad');
      // Save the parsed ad content for display.
      const returnAds: advertising.Advertisement[] = [];
      ads.forEach((adsArray) => returnAds.push(...adsArray));
    }
  };
  // Call the API to parse the response body.
  advertising.parseAdResponse(adResponse, multiSlotsAdLoaderListener, context);
}
```

#### advertising.registerWebAdInterface12+

registerWebAdInterface(controller: web_webview.WebviewController, context: common.UIAbilityContext): void

Injects an ad JavaScript object to the **Web** component (this API is only open to some pre-installed system applications).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controller | web_webview.[WebviewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller) | Yes | Web component controller. |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | Context of the UIAbility. |

**Error codes**

For details about the following error codes, see [Ads Service Framework Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. |
| 21800001 | System internal error. |

**Example**

```
import { common } from '@kit.AbilityKit';
import { advertising } from '@kit.AdsKit';
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct Index {
  private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  private webViewController: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Button('registerWebAdInterface')
        .onClick(() => {
          advertising.registerWebAdInterface(this.webViewController, this.context);
        })
      // ...

      Web({ src: 'https://www.example.com', controller: this.webViewController })
    }
    .width('100%')
    .height('100%')
  }
}
```

#### advertising.registerWebAdInterface16+

registerWebAdInterface(controller: web_webview.WebviewController, context: common.UIAbilityContext, needRefresh: boolean): void

Injects an ad JavaScript object to the **Web** component (this API is only open to some pre-installed system applications).

**Atomic service API**: This API can be used in atomic services since API version 16.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controller | web_webview.[WebviewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller) | Yes | Web component controller. |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | Context of the UIAbility. |
| needRefresh | boolean | Yes | Whether to refresh the page (true: yes; false: no). |

**Error codes**

For details about the following error codes, see [Ads Service Framework Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 21800001 | System internal error. |

**Example**

```
import { common } from '@kit.AbilityKit';
import { advertising } from '@kit.AdsKit';
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct Index {
  private context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  private webViewController: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      // ...
      Button('registerWebAdInterface')
        .onClick(() => {
          advertising.registerWebAdInterface(this.webViewController, this.context, true);
        })

      Web({ src: 'https://www.example.com', controller: this.webViewController })
    }
    .width('100%')
    .height('100%')
  }
}
```

#### advertising.deleteWebAdInterface16+

deleteWebAdInterface(controller: web_webview.WebviewController, needRefresh: boolean): void

Deletes the ad JavaScript object injected through **registerWebAdInterface** (this API is only open to some pre-installed system applications).

**Atomic service API**: This API can be used in atomic services since API version 16.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controller | web_webview.[WebviewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller) | Yes | Web component controller. |
| needRefresh | boolean | Yes | Whether to refresh the page (true: yes; false: no). |

**Error codes**

For details about the following error codes, see [Ads Service Framework Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: Mandatory parameters are left unspecified. |
| 21800001 | System internal error. |

**Example**

```
import { advertising } from '@kit.AdsKit';
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct Index {
  private webViewController: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Button('deleteWebAdInterface')
        .onClick(() => {
          advertising.deleteWebAdInterface(this.webViewController, true);
        })

      Web({ src: 'https://www.example.com', controller: this.webViewController })
    }
    .width('100%')
    .height('100%')
  }
}
```

#### AdLoader

Provides the APIs for loading ads.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

#### constructor

constructor(context: common.Context)

Constructor.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | common.[Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | Context of the ability or application. |

**Example**

For details about how to obtain the context, see [Acquisition of Various Contexts](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#acquisition-of-context).

```
import { common } from '@kit.AbilityKit';
import { advertising } from '@kit.AdsKit';
// ...

function createAdLoader(context: common.Context): void {
  const adLoader: advertising.AdLoader = new advertising.AdLoader(context);
}
```

#### loadAd

loadAd(adParam: AdRequestParams, adOptions: AdOptions, listener: AdLoadListener): void

Loads an ad.

**Atomic service API**: Since API version 12, this API is supported in atomic services.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| adParam | [AdRequestParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adrequestparams) | Yes | Advertising request parameters. |
| adOptions | [AdOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adoptions) | Yes | Advertising configuration parameters. |
| listener | [AdLoadListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adloadlistener) | Yes | Listener for advertising request callbacks. |

**Error codes**

For details about the following error codes, see [Ads Service Framework Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. Applicable version: 12+ |
| 21800001 | System internal error. |
| 21800003 | Failed to load the ad request. |

**Example**

For details about how to obtain the context, see [Acquisition of Various Contexts](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#acquisition-of-context).

```
import { common } from '@kit.AbilityKit';
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// ...
function loadAd(context: common.Context, adRequestParams: advertising.AdRequestParams): void {
  // Ad configuration options. You can set the options based on the project requirements.
  const adOptions: advertising.AdOptions = {};
  // Listener for the ad loading status.
  const adLoaderListener: advertising.AdLoadListener = {
    onAdLoadFailure: (errorCode: number, errorMsg: string) => {
      hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
    },
    onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
      hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
      // Save the requested ad content for display.
      const returnAds: advertising.Advertisement[] = ads;
    }
  };
  // Create an AdLoader object.
  const adLoader: advertising.AdLoader = new advertising.AdLoader(context);
  // Load the ad.
  adLoader.loadAd(adRequestParams, adOptions, adLoaderListener);
}
```

#### loadAdWithMultiSlots

loadAdWithMultiSlots(adParams: AdRequestParams[], adOptions: AdOptions, listener: MultiSlotsAdLoadListener): void

Loads multiple ads.

**Atomic service API**: Since API version 12, this API is supported in atomic services.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| adParams | [AdRequestParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adrequestparams)[] | Yes | Advertising request parameters. |
| adOptions | [AdOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#adoptions) | Yes | Advertising configuration parameters. |
| listener | [MultiSlotsAdLoadListener](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#multislotsadloadlistener) | Yes | Listener for advertising request callbacks. |

**Error codes**

For details about the following error codes, see [Ads Service Framework Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ads).

| Error Code ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. Applicable version: 12+ |
| 21800001 | System internal error. |
| 21800003 | Failed to load the ad request. |

**Example**

For details about how to obtain the context, see [Acquisition of Context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#acquisition-of-context).

```
import { common } from '@kit.AbilityKit';
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// ...
function loadAdWithMultiSlots(context: common.Context, adRequestParamsArray: advertising.AdRequestParams[]): void {
  // Ad configuration options. You can set the options based on the project requirements.
  const adOptions: advertising.AdOptions = {};
  // Listener for the ad loading status.
  const multiSlotsAdLoaderListener: advertising.MultiSlotsAdLoadListener = {
    onAdLoadFailure: (errorCode: number, errorMsg: string) => {
      hilog.error(0x0000, 'testTag', `Failed to load multiSlots ad. Code is ${errorCode}, message is ${errorMsg}`);
    },
    onAdLoadSuccess: (ads: Map<string, Array<advertising.Advertisement>>) => {
      hilog.info(0x0000, 'testTag', 'Succeeded in loading multiSlots ad');
      // Save the requested ad content for display.
      const returnAds: advertising.Advertisement[] = [];
      ads.forEach((adsArray) => returnAds.push(...adsArray));
    }
  };
  // Create an AdLoader object.
  const adLoader: advertising.AdLoader = new advertising.AdLoader(context);
  // Load the ad.
  adLoader.loadAdWithMultiSlots(adRequestParamsArray, adOptions, multiSlotsAdLoaderListener);
}
```

#### AdLoadListener

Enumerates the callbacks used for the request for loading an ad.

**Atomic service API**: Since API version 12, this API is supported in atomic services.

**System capability**: SystemCapability.Advertising.Ads

#### onAdLoadFailure

onAdLoadFailure(errorCode: number, errorMsg: string): void

Called when an ad request fails.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| errorCode | number | Yes | Error code for the ad request failure. |
| errorMsg | string | Yes | Error information for the ad request failure. |

**Example:**

```
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const adLoaderListener: advertising.AdLoadListener = {
  onAdLoadFailure: (errorCode: number, errorMsg: string) => {
    hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
  },
  onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
    hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
  }
}
```

#### onAdLoadSuccess

onAdLoadSuccess(ads: Array<Advertisement>): void

Called when an ad request is successful.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| ads | Array<[Advertisement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertisement#advertisement)> | Yes | Ad data. |

**Example**

```
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const adLoaderListener: advertising.AdLoadListener = {
  onAdLoadFailure: (errorCode: number, errorMsg: string) => {
    hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
  },
  onAdLoadSuccess: (ads: Array<advertising.Advertisement>) => {
    hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
  }
}
```

#### MultiSlotsAdLoadListener

Enumerates the callbacks used for the request for loading multiple ads.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

#### onAdLoadFailure

onAdLoadFailure(errorCode: number, errorMsg: string): void

Called when a request for loading multiple ads fails.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| errorCode | number | Yes | Error code for the ad request failure. |
| errorMsg | string | Yes | Error information for the ad request failure. |

**Example:**

```
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const multiSlotsAdLoadListener: advertising.MultiSlotsAdLoadListener = {
  onAdLoadFailure: (errorCode: number, errorMsg: string) => {
    hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
  },
  onAdLoadSuccess: (adsMap: Map<string, Array<advertising.Advertisement>>) => {
    hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
  }
}
```

#### onAdLoadSuccess

onAdLoadSuccess(adsMap: Map<string, Array<Advertisement>>): void

Called when a request for loading multiple ads is successful.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| adsMap | Map<string, Array<[Advertisement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertisement#advertisement)>> | Yes | Ad data, which is a mapping set that uses ad slot IDs as keys and stores the requested ad content. |

**Example**

```
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const multiSlotsAdLoadListener: advertising.MultiSlotsAdLoadListener = {
  onAdLoadFailure: (errorCode: number, errorMsg: string) => {
    hilog.error(0x0000, 'testTag', `Failed to load ad. Code is ${errorCode}, message is ${errorMsg}`);
  },
  onAdLoadSuccess: (adsMap: Map<string, Array<advertising.Advertisement>>) => {
    hilog.info(0x0000, 'testTag', 'Succeeded in loading ad');
  }
}
```

#### AdInteractionListener

Defines the ad status change callback.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

#### onStatusChanged

onStatusChanged(status: string, ad: Advertisement, data: string)

Called when the ad display status changes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| status | string | Yes | Ad show status. - onAdLoad: Ad loaded successfully. - onAdFail: Ad failed to load. - onAdOpen: Ad opened. - onAdClick: Ad clicked. - onAdClose: Ad closed. - onMediaProgress: Ad playback progress. - onMediaStart: Ad playback started. - onMediaPause: Ad playback paused. - onMediaStop: Ad playback stopped. - onMediaComplete: Ad playback completed. - onMediaCountDown: Ad countdown. - onMediaError: Ad playback failed. - onLandscape: Full-screen button clicked in portrait mode. - onPortrait: Back button clicked in full-screen mode. - onBackClicked: Back button clicked. |
| ad | [Advertisement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertisement#advertisement) | Yes | Ad content whose status changes. |
| data | string | Yes | Extended information. When **status** is **onAdClose**, the data value is the close reason, described as follows: - adShowEnded: Ad show ended. - adCloseBtnClicked: Close button clicked. - adSkipBtnClicked: Skip button clicked. - adFeedbackClosed: The ad is closed due to negative feedback. - adBackgroundClosed: The splash ad is closed when the app switches to the background. |

**Example**

```
import { advertising } from '@kit.AdsKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const adInteractionListener: advertising.AdInteractionListener = {
  onStatusChanged: (status: string, ad: advertising.Advertisement, data: string) => {
    switch (status) {
      case 'onAdLoad':
        hilog.info(0x0000, 'testTag', 'Status is onAdLoad');
        break;
      case 'onAdFail':
        hilog.error(0x0000, 'testTag', 'Status is onAdFail');
        break;
      case 'onAdOpen':
        hilog.info(0x0000, 'testTag', 'Status is onAdOpen');
        break;
      case 'onAdClick':
        hilog.info(0x0000, 'testTag', 'Status is onAdClick');
        break;
      case 'onAdClose':
        // The data value is the close reason.
        hilog.info(0x0000, 'testTag', `Status is onAdClose, Close Reason is ${data}`);
        if (data === 'adShowEnded') {
          // The close reason is that the ad show has ended. You can add processing logic based on the actual scenario.
        }
        break;
      case 'onMediaProgress':
        hilog.info(0x0000, 'testTag', 'Status is onMediaProgress');
        break;
      case 'onMediaStart':
        hilog.info(0x0000, 'testTag', 'Status is onMediaStart');
        break;
      case 'onMediaPause':
        hilog.info(0x0000, 'testTag', 'Status is onMediaPause');
        break;
      case 'onMediaStop':
        hilog.info(0x0000, 'testTag', 'Status is onMediaStop');
        break;
      case 'onMediaComplete':
        hilog.info(0x0000, 'testTag', 'Status is onMediaComplete');
        break;
      case 'onMediaCountDown':
        hilog.info(0x0000, 'testTag', 'Status is onMediaCountDown');
        break;
      case 'onMediaError':
        hilog.info(0x0000, 'testTag', 'Status is onMediaError');
        break;
      case 'onLandscape':
        hilog.info(0x0000, 'testTag', 'Status is onLandscape');
        break;
      case 'onPortrait':
        hilog.info(0x0000, 'testTag', 'Status is onPortrait');
        break;
      case 'onBackClicked':
        hilog.info(0x0000, 'testTag', 'Status is onBackClicked');
        break;
      default:
        break;
    }
  }
}
```

#### AdOptions

Defines the ad configuration.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| tagForChildProtection | number | No | Yes | Whether to treat your content as child-directed content in accordance with COPPA. -1: Default value, undetermined. 0: No. 1: Yes. The default value is -1. |
| adContentClassification | string | No | Yes | Sets the upper limit of the ad content rating. W: 3+, all audiences. PI: 7+, parental guidance. J: 12+, teens. A: 16+/18+, adult audiences. If not set, the business logic prevails. |
| nonPersonalizedAd | number | No | Yes | Sets whether to request only non-personalized ads. 0: Request personalized ads and non-personalized ads. 1: Request only non-personalized ads. If not set, the business logic prevails. |
| [key: string] | number \| boolean \| string \| undefined | No | Yes | Custom parameters. - **totalDuration**: The value is of the number type, in seconds. This parameter is mandatory for roll ads and is used to set the total duration of roll ads. - **allowMobileTraffic**: The value is of the number type. This parameter is optional. It specifies whether ad assets can be downloaded using mobile data. The options are **0** (no) and **1** (yes). If this parameter is not set, the advertiser's setting will be used. - **tagForUnderAgeOfPromise**: The value is of the number type. This parameter is optional. It specifies whether you want the ad request to be processed in a way that is suitable for users in the European Economic Area (EEA) who are below the legal age of consent. The options are as follows: **-1** (default value): uncertain; **0**: no; **1**: yes. |

#### AdRequestParams

Defines the ad request parameters.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| adId | string | No | No | Ad slot ID. Note: The [getAdRequestBody](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#advertisinggetadrequestbody12) API can be called without this parameter. |
| adType | number | No | Yes | Type of the requested ad. - 1: Splash ad. - 3: Native ad. - 7: Rewarded ad. - 8: Banner ad. - 12: Interstitial ad. - 60: Roll ad. If not set, the default value is the native ad type. |
| adCount | number | No | Yes | Number of requested ads. If not set, the business logic prevails. |
| adWidth | number | No | Yes | Expected creative width when requesting ads, in vp (mandatory for banner ads). If not set, the business logic prevails. |
| adHeight | number | No | Yes | Expected creative height when requesting ads, in vp (mandatory for banner ads). If not set, the business logic prevails. |
| adSearchKeyword | string | No | Yes | Ad keyword. If not set, the default value is "". Note: This parameter is not supported for use currently. |
| [key: string] | number \| boolean \| string \| undefined | No | Yes | Custom parameters. - **isPreload**: The value is of the boolean type. It specifies whether a roll ad request is a common online request or an asset preload request. **true**: asset preload request; **false**: common online request. The default value is **false**. This parameter is valid only for roll ads. It is not parsed in the requests of other ad types. - **enableDirectReturnVideoAd**: The value is of the boolean type. This is an extended parameter for native ads, which specifies whether to directly return the ad without waiting for the download of all ad assets. **true**: Load assets online when displaying the ad without waiting for the download of all ad assets. **false**: Wait for the download of all ad assets and load them from the local cache when displaying the ad. If this parameter is left empty, the cloud-side configuration prevails. This parameter is valid only for native ads. It is not parsed in the requests of other ad types. - **oaid**: OAID, of the string type, which is used for personalized ad delivery. If this parameter is left empty, personalized ads cannot be obtained. The default value is **""**. - **tMax**: The value is of the number type, indicating the maximum transaction timeout interval (including the network delay), in milliseconds. - **cur**: The value is of the string type, indicating the currency supported by the bidding request. If there are multiple currencies, separate them with a comma (,). Currently, the following currencies are supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. If this parameter is left empty, the default value **CNY** will be used. - **bidFloor**: The value is of the number or string type, indicating the bid floor for a real-time bidding ad unit. If the bid floor is a decimal value, use a string to avoid precision loss. - **bidFloorCur**: The value is of the string type, indicating the currency used for the bid floor of the ad unit. If **bidFloor** is not empty, **bidFloorCur** cannot be empty, either. Currently, only when of the following currencies is supported: **CNY**, **USD**, **EUR**, **GBP**, and **JPY**. If this parameter is left empty, the default value **CNY** will be used. - **bpkgName**: The value is of the string type, indicating package names of apps that cannot be advertised. If there are multiple package names, separate them with a comma (,). - **orientation**: The value is of the number type, indicating the screen orientation of the ad requested by the app. **1**: portrait mode; **0**: landscape mode. If this parameter is not set, the default value **1** will be used. Currently, no landscape-mode splash ad creatives are available. Therefore, if the orientation is set to landscape, no splash ad will be displayed. If the app is configured to always display in landscape mode, but **orientation** is not set or is set to **1**, the display effect will be affected. |

#### AdDisplayOptions

Defines the ad display parameters.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Advertising.Ads

**Parameters**

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| customData | string | No | Yes | Media custom data. Used for the server to notify the media server that a user should be rewarded for interacting with a rewarded video ad, thereby preventing fraudulent behavior (if not set, no notification is sent). |
| userId | string | No | Yes | Media custom user ID. Used for the server to notify the media server that a user should be rewarded for interacting with a rewarded video ad, thereby preventing fraudulent behavior (if not set, no notification is sent). |
| useMobileDataReminder | boolean | No | Yes | Whether to display a dialog to notify the user when playing a video or downloading an app using mobile data. - true: Display a dialog. - false: Do not display a dialog. - This parameter depends on the data usage dialog feature, which currently does not support full functionality, so the default value is not yet determined. |
| mute | boolean | No | Yes | Whether to mute the ad video playback. - true: Muted playback. - false: Non-muted playback. If not set, the business logic prevails. |
| audioFocusType | number | No | Yes | Type of scenario in which audio focus is obtained during video playback. - 0: Obtain focus in both muted and non-muted video playback. - 1: Do not obtain focus during muted video playback. - 2: Do not obtain focus in either muted or non-muted video playback. - The related features that this API depends on are not supported for use currently, so the default value is not yet determined. |
| [key: string] | number \| boolean \| string \| undefined | No | Yes | Custom parameters. - refreshTime: Optional custom parameter of the AutoAdComponent component, used to control the ad carousel interval. Type: number, unit: ms, value range [30000, 120000]. If not set, or if the value is a non-number or a number less than or equal to 0, no carousel is performed and only the first ad content in the ad response is displayed. If the value is set to a number less than 30000, 30000 is used. If the value is set to a number greater than 120000, 120000 is used. - **colorMode**: The value is of the number type, indicating the theme color of the ad. **0**: dark theme; **1**: light theme; **2**: based on the system theme. The default value is **2**. The theme color setting function is supported since version 8.4.80.300. To check the version, go to **Settings** > **Apps & services** on your device, tap **More apps** in the upper right corner, and view the Intelligent Promotion Service version. |
