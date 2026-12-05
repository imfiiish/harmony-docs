---
title: "Class (ProxyRule)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-proxyrule
fileName: arkts-apis-webview-proxyrule
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:58:25"
---
# Class (ProxyRule)

ProxyRule is a class for read-only proxy rule information in the ArkWeb framework, obtained through the [getProxyRules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-proxyconfig#getproxyrules15) method. When a developer configures proxy rules through ProxyConfig, the configured rule list can be obtained through getProxyRules, with each rule corresponding to a ProxyRule object used to query the detailed information of the rule.

ProxyRule provides two methods: getSchemeFilter is used to obtain the protocol filter corresponding to the proxy rule (such as MATCH_ALL_SCHEMES, MATCH_HTTP, MATCH_HTTPS, etc.), and getUrl is used to obtain the proxy server URL information specified in the proxy rule. The ProxyRule object is read-only, created by the system when configuring proxy rules, and the app can only query its content but cannot modify it.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 15.
- The sample effect is subject to the actual device.

#### getSchemeFilter15+

getSchemeFilter(): ProxySchemeFilter

Obtains the **ProxySchemeFilter** information in the proxy rule.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| [ProxySchemeFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#proxyschemefilter15) | **ProxySchemeFilter** in the proxy rule. |

**Example**

For details about the sample code, see [removeProxyOverride](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-proxycontroller#removeproxyoverride15).

#### getUrl15+

getUrl(): string

Obtains the URL specified in the proxy rule.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | URL specified in the proxy rule. |

**Example**

For details about the sample code, see [removeProxyOverride](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-proxycontroller#removeproxyoverride15).
