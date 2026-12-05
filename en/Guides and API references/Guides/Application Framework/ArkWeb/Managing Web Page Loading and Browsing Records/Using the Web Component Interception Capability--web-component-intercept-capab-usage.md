---
title: "Using the Web Component Interception Capability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-component-intercept-capab-usage
fileName: web-component-intercept-capab-usage
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Managing Web Page Loading and Browsing Records"
updated: "2026-12-02 11:49:55"
---
# Using the Web Component Interception Capability

#### Overview

The web components provided by [ArkWeb](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-component-overview?ha_source=sousuo&ha_sourceId=89000251) (ArkWeb) support the function of embedding web pages in applications. In practice, excessive static resources such as images and videos on web pages can cause quick traffic consumption. In addition, embedded malicious scripts slow down web page loading, affecting user experience. To address this, you can use the interception capability of the **Web** component to replace frequently accessed static resources with local resource copies and intercept malicious script loading based on the blocklist mechanism, thereby improving web page loading efficiency and optimizing user experience.

ArkWeb provides multiple interception capabilities that allow you to monitor, modify, and record network requests and responses, helping you customize service features and improving performance. These capabilities differ in interception timing, scope, and effect, and therefore apply to different development scenarios. This section outlines three interception solutions based on the **Web** component and provides typical application scenarios to help you select and use ArkWeb interception capabilities.

#### Principles

Applications can intercept page redirection of **Web** components through the [onLoadIntercept](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onloadintercept10) API, or intercept network requests initiated by **Web** components through the [onInterceptRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptrequest9) API and [WebSchemeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler) mechanism. The three interception solutions differ in principles and application scenarios. The following describes the details.

**Table 1** Three web interception solutions

| Scenario | Page Redirection Control | Network Request Interception | Network Request Interception |
| --- | --- | --- | --- |
| Solution | onLoadIntercept | onInterceptRequest | WebSchemeHandler |
| Application Scenario | • [Redirection and Launching Between Web Pages and Apps](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/navigating-between-web-and-apps) • [Request Redirection](#request-redirection) • [Page Trustlist Configuration](#page-trustlist-configuration) | • [Local Resource Replacement](#local-resource-replacement) • [Custom Resource Loading Strategy](#custom-resource-loading-strategy) • Malicious request prompt | In addition to the application scenarios of **onInterceptRequest**, the following scenarios are supported: • [Common Request Header Configuration](#common-request-header-configuration) • Cross-origin request • POST request interception |
| Interception timing | Before the **Web** component loads the URL | Before the request is initiated | Before the request is initiated |
| Interception scope | Requests for the main URL of the page (including the navigation behavior of **iframe** on the page, excluding requests for sub-resources) | Requests for the main URL of the page and sub-resources | Requests for the main URL of the page and sub-resources |
| Data access capability | You can obtain the URL of the request and whether the request is sent to the main frame. For details, see [WebResourceRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourcerequest). | You can obtain the URL of the request and whether the request is sent to the main frame. For details, see [WebResourceRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourcerequest). | In addition to the request URL and whether the request is sent to the main frame, the POST request body and buffer data can be obtained. For details, see [WebSchemeHandlerRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandlerrequest). |
| Interception effect | You can intercept or permit the current request initiated by the **Web** component. | You can intercept the current request and return a custom response, or permit the current request and return the original response. | You can intercept the current request and return a custom response, or permit the current request and return the original response. |

Different features of the three interception solutions correspond to different application scenarios. The following describes how to use the three solutions. You can select a proper interception solution as needed.

#### Solution Selection Guide

**onLoadIntercept**

**Feature**: It intercepts the URL loading behavior of **Web** components and controls page redirection.

**Core usage**:

- **[Redirection and Launching Between Web Pages and Apps](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/navigating-between-web-and-apps)**: It intercepts requests from specific addresses, starts specified apps, or redirects to other pages. For example, it can intercept payment-related link redirection to payment apps, or intercept address link redirection to map apps.
- **[Request redirection](#request-redirection)**: It intercepts requests from specific addresses and redirects the access to a new target address. For example, it can redirect users to the correct page when the domain name is changed or during login.
- **[Page trustlist configuration](#page-trustlist-configuration)**: Based on the preconfigured blocklist/trustlist, it blocks or allows specified URL requests, ensuring that requests from web components are within the trusted range. This function is used to prevent users from accessing dangerous web pages.

**Usage policy**: Compared with the other two interception solutions, **onLoadIntercept** is mainly used to intercept page redirection behavior instead of replacing request content. Therefore, this solution can be used when page redirection needs to be interrupted.

**onInterceptRequest**

**Feature**: It intercepts URL loading and network requests of **Web** components.

**Core usage**:

- **[Local resource replacement](#local-resource-replacement)**: It caches frequently used static resources locally and return local responses when these resources are accessed, improving page loading speed and response performance.
- **[Custom resource loading strategy](#custom-resource-loading-strategy)**: It intercepts specific resource requests (such as images and videos) and loads high-definition resources over Wi-Fi and compressed resources over mobile networks, balancing data usage and user experience.
- **Malicious request prompt**: It intercepts known malicious requests and returns empty data or alert messages as request responses to prevent the loading of malicious scripts.

**Usage policy**: **onInterceptRequest** supports the replacement of request content through file handles, resources, **ByteBuffer**, or string. You need to provide complete request content at a time. This solution can be used in scenarios where network requests need to be intercepted and specific responses need to be returned to **Web** components. Compared with the **WebSchemeHandler**-based interception solution, this solution is more lightweight.

**WebSchemeHandler**

**Feature**: It intercepts URL loading and network requests of **Web** components.

**Core usage**:

In addition to supporting all core capabilities of **onInterceptRequest**, it also provides the following features:

- [Common request header configuration](#common-request-header-configuration): It intercepts network requests to specific addresses, injects authentication information, and forwards the requests to the server. For example, it helps the server identify the user identity and verify the access permission.
- Cross-origin request interception: It intercepts cross-origin requests initiated by Web components, forwards the requests to remote servers, configures cross-origin request results into custom responses, and returns the responses to the Web components. For example, it resolves cross-origin issues for web applications that rely on multi-data interaction.
- POST request interception: It intercepts POST requests and dynamically generates responses based on the request content. For example, it implements functionalities such as form submission and processing.

**Usage policy**: Compared with the **onInterceptRequest**-based interception solution, **WebSchemeHandler** not only provides all its functions but also offers more flexible streaming processing capabilities. It allows you to gradually provide request content through **ByteBuffer** and obtain the uploaded content of the request, such as the data in a POST request. This solution is recommended in complex service scenarios where network requests need to be intercepted, more request content needs to be obtained, or streaming processing is required.

#### Using the onLoadIntercept() Capability

Before loading a URL, the **Web** component triggers the [onLoadIntercept](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onloadintercept10) callback to determine whether to intercept the request. Based on this callback, you can implement the [request redirection](#request-redirection) or [page trustlist configuration](#page-trustlist-configuration) function.

**Figure 1** Request interception using onLoadIntercept()

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/xtgRtcyeS8qMcN9NguXAjA/en-us_image_0000002800109614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=07D7E5398B44436026611E7CB507BF343AB4840AFD376978BD63AABCD49242F5)

#### Request Redirection

Request redirection is used to automatically redirect users to the correct page in scenarios such as website modification or login status management.

**Effect**

**Figure 2** Request redirection

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/DqnYbHSnSZOSKXZz5M8wvg/en-us_image_0000002828549507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAA78D7753DD05AB6619B1570B0594EE0F627042CD659F289D6506D4345956E0)

**How to implement**

Obtain the requested URL from the [onLoadIntercept](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onloadintercept10) callback of the **Web** component. If the URL meets the redirection conditions, load the redirection page through [loadUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#loadurl).

**How to develop**

1. Obtains the URL of a request.
  ```
    /**
     * Processes the load intercept event
     * Returns true if loading should be blocked (redirect performed), false to allow
     */
    processLoadIntercept(event: OnLoadInterceptEvent): boolean {
      const requestUrl = event.data.getRequestUrl();
      // ...
    }
  ```
2. Check whether the URL meets redirection conditions.
  ```
    /**
     * Checks if the URL needs to be intercepted and redirected
     */
    shouldInterceptUrl(requestUrl: string): boolean {
      if (!this.redirectUrl) {
        return false;
      }
      const normalizedRequest = this.normalizeUrl(requestUrl);
      const normalizedRedirect = this.normalizeUrl(this.redirectUrl);
      const isRedirectTarget = normalizedRequest === normalizedRedirect;
      return !isRedirectTarget;
    }
    
    /**
     * Normalizes the URL
     */
    private normalizeUrl(url: string): string {
      return url
        .replace(/^(?:[a-zA-Z]+:)?[/]{2}/, '')
        .replace(/\/+$/, '')
        .trim();
    }
  ```
3. If the redirection conditions are met, load the redirection page through [WebviewController.loadUrl()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#loadurl).
  ```
    /**
     * Processes the load intercept event
     * Returns true if loading should be blocked (redirect performed), false to allow
     */
    processLoadIntercept(event: OnLoadInterceptEvent): boolean {
      // ...
    
      if (this.shouldInterceptUrl(requestUrl)) {
        // Perform redirect
        const redirected = this.performRedirect();
        return redirected; // Block original URL if redirect successful
      }
    
      return false; // Allow loading
    }
    
    /**
     * Performs the redirect operation
     */
    performRedirect(): boolean {
      try {
        this.controller.loadUrl(this.redirectUrl);
        // ...
        return true;
      } catch (error) {
        // ...
        return false;
      }
    }
  ```

#### Page Trustlist Configuration

The typical application of page trustlist configuration is to restrict access sources and allow only trusted sources to access the system, preventing unauthorized access and network attacks.

**Effect**

**Page 3** Page trustlist configuration

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/LktDOo8RTTW8RlBT25vUlA/en-us_image_0000002828669435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=939A280F294DD0360E15C76DF00D070C7130CE9F7DA9A81470B2B57E5B07C27F)

**How to implement**

Obtain the requested URL from the [onLoadIntercept](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onloadintercept10) callback of the **Web** component. If the URL is not in the trustlist, the browser is opened to display the requested page.

**How to develop**

1. Configure the page trustlist link.
  ```
    Web({ src: this.loadingUrl, controller: this.controller })
      .onLoadIntercept((event) => {
        // Update whitelist URLs before intercepting
        this.viewModel?.setWhitelistUrls(this.whitelistUrlArr.map(url => url.toString()));
        // ...
      })
  ```
  ```
    /**
     * Updates the whitelist URLs
     */
    setWhitelistUrls(urls: string[]): void {
      this.whitelistDomains = urls
        .map(url => this.extractDomain(url))
        .filter(domain => domain.length > 0);
    }
    
    /**
     *  Extract the domain name from a URL
     */
    private extractDomain(url: string): string {
      let normalized = url.trim().toLowerCase();
      // ...
      normalized = normalized
        .replace(/^(?:[a-z0-9+.-]+:)?[/]{2}/, '') // strip protocol-like prefixes
        .split(/[/?#]/)[0]; // drop everything after domain
      return normalized.replace(/:+$/, '').replace(/\/+$/, '');
    }
  ```
2. Obtains the URL of a request.
  ```
    /**
     * Processes the load intercept event
     * Returns true if loading should be blocked, false to allow
     */
    processLoadIntercept(event: OnLoadInterceptEvent): boolean {
      const requestUrl = event.data.getRequestUrl();
      // ...
    }
  ```
3. Check whether the URL is in the trustlist.
  ```
    /**
     * Checks if a URL is in the whitelist
     */
    isUrlInWhitelist(requestUrl: string): boolean {
      const requestDomain = this.extractDomain(requestUrl);
      if (!requestDomain) {
        return false;
      }
      return this.whitelistDomains.includes(requestDomain);
    }
  ```
4. If the link is not in the trustlist, a dialog box is displayed, asking you whether to open the link in a browser.
  ```
    /**
     * Processes the load intercept event
     * Returns true if loading should be blocked, false to allow
     */
    processLoadIntercept(event: OnLoadInterceptEvent): boolean {
      // ...
      // Check if URL is in whitelist
      if (this.isUrlInWhitelist(requestUrl)) {
        this.allowAllForCurrentLoad = true;
        return false; // Allow loading and subsequent requests
      }
    
      // URL not in whitelist, show dialog
      this.showDialog(requestUrl);
      return true; // Block loading
    }
  ```
5. Click to load the requested page in the browser.
  ```
    /**
     * Open URL in external browser
     */
    private openInBrowser(url: string): void {
      // ...
    
      const want: Want = {
        uri: url,
        action: 'ohos.want.action.viewData',
        entities: ['entity.system.browsable'],
        parameters: {
          'ohos.ability.params.showDefaultPicker': true
        }
      };
      // ...
      const context: common.UIAbilityContext = this.uiContext.getHostContext()! as common.UIAbilityContext;
      context.startAbility(want)
        .then(() => {
          if (this.config?.onOk) {
            this.config?.onOk(this.targetUrl)
          }
          // ...
        })
        .catch((err: BusinessError) => {
          // ...
        });
    }
  ```

#### Using the onInterceptRequest() Capability

Before loading a URL, the **Web** component triggers the [onInterceptRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptrequest9) callback to determine whether to intercept the request and return the custom response data. Based on this callback, you can implement [local resource replacement](#local-resource-replacement) or [custom resource loading strategy](#custom-resource-loading-strategy).

**Figure 4** Request interception using onInterceptRequest()

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/rNpwEFZST36BuKu5o-epgA/en-us_image_0000002800269552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FDC92F87CB7C50C1FDFCD708A3C7CED863700DC67CAD2A7C8179E1791C9F82D)

#### Local Resource Replacement

Local resource replacement is used to cache some frequently used and slightly changed remote static resources locally to improve page loading speed and response performance.

**Effect**

**Figure 5** Local resource replacement

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/FMKa5DWqSvWxWgGgIu_l9Q/en-us_image_0000002800109616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB0B5C30ADED8CF0B4E825C790B582CBA6B3C799066FD68E2AF8025B62F15020)

**How to implement**

Obtain the network request information in the [onInterceptRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptrequest9) callback of the **Web** component, obtain the corresponding local resource based on the mapping between the network request resource and the local resource, and set the local resource to [WebResourceResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourceresponse) as the request response.

**How to develop**

1. Configure the mapping between the network request resource and local resource, and the mapping between the local resource and MIME type.
  ```
    // Map between domain names and local files
    schemeMap = new Map([
      ['https://www.example.com/', 'index.html'],
      ['https://www.example.com/mountain.png', 'mountain.png']
    ]);
    // Map between local files and format mimeType
    mimeTypeMap = new Map([
      ['index.html', 'text/html'],
      ['mountain.png', 'image/png']
    ]);
  ```
  ```
    Web({ src: this.requestUrl, controller: this.controller })
      .onInterceptRequest((event) => {
        // Update scheme map before intercepting
        this.viewModel?.updateMappings(this.schemeMap, this.mimeTypeMap);
        // ...
      })
  ```
  ```
    /**
     * Updates the scheme and mime type mappings
     */
    updateMappings(schemeMap: Map<string, string>, mimeTypeMap: Map<string, string>): void {
      this.schemeMap = schemeMap;
      this.mimeTypeMap = mimeTypeMap;
    }
  ```
2. Obtains the URL of a request.
  ```
    /**
     * Processes the intercepted request and returns local resource response if applicable
     * Returns null if request should be allowed through
     */
    processRequest(event: OnInterceptRequestEvent | null): WebResourceResponse | null {
      // ...
      const requestUrl = event.request.getRequestUrl();
      // ...
    }
  ```
3. Obtain the local resource based on the mapping.
  ```
    /**
     * Processes the intercepted request and returns local resource response if applicable
     * Returns null if request should be allowed through
     */
    processRequest(event: OnInterceptRequestEvent | null): WebResourceResponse | null {
      // ...
      const key = this.getUrlSchemeFromMap(requestUrl);
    
      if (key.length === 0) {
        return null; // No match, allow original request
      }
    
      const rawfileName = this.schemeMap.get(key);
      if (!rawfileName) {
        return null;  // Invalid mapping, allow original request
      }
    
      const mimeType = this.mimeTypeMap.get(rawfileName);
      if (!mimeType) {
        return null; // Invalid mapping, allow original request
      }
      // ...
    }
  ```
  ```
    /**
     * Gets the matching URL scheme key from the map
     */
    getUrlSchemeFromMap(prefix: string): string {
      let matchedKey: string = '';
      let maxLength: number = 0;
      const urlOrigin = this.getUrlOrigin(prefix);
      const urlFileName = this.getFileName(prefix);
    
      // Find the longest matching key to prioritize specific paths over general ones
      for (let key of this.schemeMap.keys()) {
        // 1. Direct prefix match
        if (prefix.startsWith(key) && key.length > maxLength) {
          matchedKey = key;
          maxLength = key.length;
          continue;
        }
    
        // 2. Same-domain file name match
        const keyFileName = this.getFileName(key);
        if (keyFileName.length === 0) {
          continue;
        }
        if (key.startsWith(urlOrigin) && keyFileName === urlFileName && key.length > maxLength) {
          matchedKey = key;
          maxLength = key.length;
        }
      }
    
      return matchedKey;
    }
  ```
4. Constructs a [WebResourceResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourceresponse), sets, and returns a local resource as the request response.
  ```
    /**
     * Processes the intercepted request and returns local resource response if applicable
     * Returns null if request should be allowed through
     */
    processRequest(event: OnInterceptRequestEvent | null): WebResourceResponse | null {
      // ...
      // Create response with local file
      return this.createLocalResourceResponse(rawfileName, mimeType);
    }
  ```
  ```
    /**
     * Creates a response with local file data
     */
    createLocalResourceResponse(rawfileName: string, mimeType: string): WebResourceResponse {
      const response = new WebResourceResponse();
      response.setResponseHeader([{
        headerKey: 'Connection',
        headerValue: 'keep-alive'
      }]);
      response.setResponseData($rawfile(rawfileName));
      response.setResponseEncoding('utf-8');
      response.setResponseMimeType(mimeType);
      response.setResponseCode(200);
      response.setReasonMessage('OK');
      response.setResponseIsReady(true);
      return response;
    }
  ```

#### Custom Resource Loading Strategy

Custom resource loading strategy is used to load high-definition images over Wi-Fi networks and load compressed images or local placeholders over non-Wi-Fi networks, balancing data consumption and experience optimization.

**Effect**

**Figure 6** Image loading over Wi-Fi networks

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/F17lUkSRRdKbRdiAf3-pdw/en-us_image_0000002828549509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=30B96F403A925297933DE302D4F5D7C82A5E3A86C4E47E3332D6515D11C82761)

**Figure 7** Local placeholder loading over non-Wi-Fi networks

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/oEVEtCZDSLqHstYaKUx6SQ/en-us_image_0000002828669437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FD0755998E9A3F9CE1E730DF62AEC934DE1B262C0FD6ACBA26D6DC8C8EF8522)

**How to implement**

Obtain the network request information from the [onInterceptRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptrequest9) callback of the **Web** component. For image resource requests, check whether the current network environment is a Wi-Fi network. If it is not Wi-Fi, set the local placeholder to [WebResourceResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourceresponse) as the request response.

**How to develop**

1. Check the current network environment. If the network is Wi-Fi, return the original request response.
  ```
    /**
     * Processes the intercepted request and returns appropriate response
     * Returns null if request should be allowed through
     */
    processRequest(event: OnInterceptRequestEvent | null): WebResourceResponse | null {
      // ...
      // If WiFi network, allow original network request
      if (this.isWifiNetwork()) {
        return null;
      }
      // ...
    }
  ```
  ```
    /**
     * Checks if currently connected to a Wi-Fi network
     */
    isWifiNetwork(): boolean {
      try {
        const netHandle = connection.getDefaultNetSync();
        const netData = connection.getNetCapabilitiesSync(netHandle);
        return netData.bearerTypes.includes(connection.NetBearType.BEARER_WIFI);
      } catch (error) {
        // ...
        return false;
      }
    }
  ```
2. Obtains the URL of a request.
  ```
    /**
     * Processes the intercepted request and returns appropriate response
     * Returns null if request should be allowed through
     */
    processRequest(event: OnInterceptRequestEvent | null): WebResourceResponse | null {
      // ...
      const requestUrl = event.request.getRequestUrl();
    
      // ...
    }
  ```
3. Check the request type. If the request is not an image resource request, return the original request response.
  ```
    /**
     * Processes the intercepted request and returns appropriate response
     * Returns null if request should be allowed through
     */
    processRequest(event: OnInterceptRequestEvent | null): WebResourceResponse | null {
      // ...
      // Only intercept image requests
      if (!this.isImageRequestUrl(requestUrl)) {
        return null; // Not an image, allow original request
      }
      // ...
    }
  ```
  ```
    /**
     * Checks if a URL request is for an image
     */
    isImageRequestUrl(url: string): boolean {
      for (let format of this.imageFormatList) {
        if (url.endsWith(format)) {
          return true;
        }
      }
      return false;
    }
  ```
4. Constructs a [WebResourceResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourceresponse), sets, and returns a local placeholder image as the request response for image resource requests on non-Wi-Fi networks.
  ```
    /**
     * Processes the intercepted request and returns appropriate response
     * Returns null if request should be allowed through
     */
    processRequest(event: OnInterceptRequestEvent | null): WebResourceResponse | null {
      // ...
      // Replace with placeholder image
      return this.createPlaceholderResponse();
    }
  ```
  ```
    /**
     * Creates a placeholder image response for non-WiFi networks
     */
    createPlaceholderResponse(): WebResourceResponse {
      const response = new WebResourceResponse();
      response.setResponseHeader([{
        headerKey: 'Connection',
        headerValue: 'keep-alive'
      }]);
      response.setResponseData($rawfile(CommonConstants.IMAGE_NO_WLAN));
      response.setResponseEncoding('utf-8');
      response.setResponseMimeType('image/png');
      response.setResponseCode(200);
      response.setReasonMessage('OK');
      response.setResponseIsReady(true);
      return response;
    }
  ```

#### Using the WebSchemeHandler Capability

You can set a [WebSchemeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler) for the current web component to intercept requests of a specified protocol, obtain request information, and return custom response data. Based on the [WebSchemeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler) mechanism, scenarios such as [common request header configuration](#common-request-header-configuration) can be implemented.

**Figure 8** Request interception using WebSchemeHandler

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/sferMxHqT_mp3egrVgkB5w/en-us_image_0000002800269554.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDC5EAFE3D57617496D6DD85CA0C3CF75D53DA2DCE83ABB0B92C098B0C059468)

#### Common Request Header Configuration

Common request headers are used to carry authentication information during network access, so that the server can identify the user identity and verify the access permission.

**Effect**

**Figure 9** Common request header configuration

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/X_YaFD9pQx-aXX7D0OxagA/en-us_image_0000002800109618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF6122DC4AE5A77D6312863A7E55459878B350777878CBFD53A71BB506124C39)

**How to implement**

After setting [WebSchemeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler) to the current **Web** component through [WebviewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller), intercept the network request in the [WebSchemeHandler.onRequestStart()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12) callback, add a common request header to the request, and then forward the request to the server through [rcp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp).

**How to develop**

1. Use [WebviewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller) to set [WebSchemeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler) for the **Web** component.
  ```
    // Bind interceptor to HTTP
    controller.setWebSchemeHandler('http', this.schemeHandler);
  ```
2. Intercept network requests in the [onRequestStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler#onrequeststart12) callback.
  ```
    // Set up request interceptor
    this.schemeHandler.onRequestStart((request: webview.WebSchemeHandlerRequest,
      resourceHandler: webview.WebResourceHandler) => {
      // Process request
      const handled = this.model.processRequest(request, resourceHandler);
      return handled;
    });
  ```
3. Add custom common request headers to the network request and create an HTTP session through rcp.[createSession()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#createsession).
  ```
    /**
     * Creates an RCP session for the next outbound request.
     */
    private createSession(headers: Record<string, string>): void {
      try {
        // Create RCP session
        const sessionConfig: rcp.SessionConfiguration = {
          headers: headers
        };
          
        this.session = rcp.createSession(sessionConfig);
      } catch (error) {
        // ...
      }
    }
  ```
4. Use [rcp (data request)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp) to forward the request to the server and obtain the response.
  ```
    /**
     * Sends GET or HEAD requests via the RCP session.
     */
    private forwardGetRequest(
      targetUrl: string,
      headers: Record<string, string>,
      resourceHandler: webview.WebResourceHandler,
    ): void {
      try {
        // ...
        this.createSession(headers);
    
        this.session?.get(targetUrl).then((response: rcp.Response) => {
          // ...
          this.handleResponse(response, resourceHandler);
          this.session?.close();
        }).catch((error: BusinessError) => {
          // ...
        });
      } catch (error) {
        // ...
      }
    }
  ```
5. Call [didReceiveResponse()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webresourcehandler#didreceiveresponse12) and [didReceiveResponseBody()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webresourcehandler#didreceiveresponsebody12) to pass the constructed response header and body to the intercepted request.
  ```
    /**
     * Maps the RCP response to a WebSchemeHandlerResponse.
     */
    private handleResponse(
      response: rcp.Response,
      resourceHandler: webview.WebResourceHandler,
    ): void {
      try {
        const webResponse = new webview.WebSchemeHandlerResponse();
        webResponse.setStatus(response.statusCode || 200);
        webResponse.setStatusText('OK');
        // ...
        webResponse.setMimeType(mimeType);
        webResponse.setEncoding(encoding);
        webResponse.setNetErrorCode(WebNetErrorList.NET_OK);
    
        // Set CORS headers
        webResponse.setHeaderByName('Access-Control-Allow-Origin', '*', true);
        webResponse.setHeaderByName('Access-Control-Allow-Credentials', 'true', true);
        webResponse.setHeaderByName('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, PATCH, OPTIONS', true);
        webResponse.setHeaderByName('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-Custom-Header', true);
    
        // ...
        resourceHandler.didReceiveResponse(webResponse);
        resourceHandler.didReceiveResponseBody(response.body);
        // ...
      } catch (error) {
        // ...
      }
    }
  ```
6. Call [didFinish()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webresourcehandler#didfinish12) to notify the **Web** component that the intercepted request has been completed.
  ```
    /**
     * Maps the RCP response to a WebSchemeHandlerResponse.
     */
    private handleResponse(
      response: rcp.Response,
      resourceHandler: webview.WebResourceHandler,
    ): void {
      try {
        // ...
        resourceHandler.didFinish();
      } catch (error) {
        // ...
      }
    }
  ```

#### FAQs

#### Does the Web component support intercepting router.push() requests of front-end pages?

No. The **Web** component currently only provides interception methods for network requests, and the **router.push()** method of front-end pages does not trigger new network requests, so its requests cannot be intercepted.

#### Can the Web component asynchronously determine whether to intercept network requests?

No. The **Web** component cannot asynchronously determine whether to intercept network requests, but can asynchronously process response data after intercepting network requests. For details, see [onInterceptRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptrequest9).

#### Does the Web component support intercepting the original Ajax response?

No. The **Web** component currently only provides interception methods for network requests and cannot intercept request responses. However, you can customize the response using the [onInterceptRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptrequest9) callback or [WebSchemeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webschemehandler) mechanism.

#### Sample Code

- Implementing Request Interception Based on Web Components
