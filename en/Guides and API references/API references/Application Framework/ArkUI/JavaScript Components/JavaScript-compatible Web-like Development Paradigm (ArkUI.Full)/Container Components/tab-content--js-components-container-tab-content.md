---
title: "tab-content"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-container-tab-content
fileName: js-components-container-tab-content
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Container Components"
updated: "2026-12-02 12:00:18"
---
# tab-content

Supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

**tab-content** is a child component of <[tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-container-tabs)> and is used to provide the area for displaying the tab content. By default, its height is such that all the remaining space of the **tabs** component is filled. The child components are arranged horizontally. When **tab-content** is used as a child element in a container, its length along the main axis must be specified. Otherwise, it cannot be displayed. **tab-content** does not support page scrolling. If page scrolling is required, consider nesting a list.

#### Required Permissions

None

#### Child Components

Supported

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes), the following attributes are supported.

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scrollable | boolean | No | Whether the tabs can be switched by swiping left or right. The default value is **true**. If this attribute is set to **false**, tab switching is implemented only through the association with **tab-bar**. |

#### Styles

The [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles) are supported.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events) are supported.

#### Example

For details, see [Example in tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-container-tabs#example).
