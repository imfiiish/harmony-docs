---
title: "Class (FileSelectorParam)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-fileselectorparam
fileName: arkts-basic-components-web-fileselectorparam
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:57:57"
---
# Class (FileSelectorParam)

Implements the **FileSelectorParam** object to obtain files. For details about the sample code, see [onShowFileSelector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onshowfileselector9).

- The initial APIs of this component are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 9.
- The sample effect is subject to the actual device.

#### constructor9+

constructor()

Constructs a **FileSelectorParam**.

**System capability**: SystemCapability.Web.Webview.Core

#### getTitle9+

getTitle(): string

Obtains the title of this file selector.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Title of the file selector. |

#### getMode9+

getMode(): FileSelectorMode

Obtains the mode of the file selector.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| [FileSelectorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#fileselectormode9) | Mode of the file selector. |

#### getAcceptType9+

getAcceptType(): Array<string>

Obtains the file filtering type.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<string> | File filtering type. |

#### isCapture9+

isCapture(): boolean

Checks whether multimedia capabilities are invoked.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether multimedia capabilities are invoked. The value **true** indicates that multimedia capabilities are invoked, and **false** indicates the opposite. |

#### getMimeTypes18+

getMimeTypes(): Array<string>

Obtains the MIME type of a file.

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<string> | MIME type of a file. |

#### getSuggestedName23+

getSuggestedName(): string

Obtains the suggested file name, which corresponds to **suggestedName** in HTML's [option](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-file-upload#custom-processing-of-file-requests-invoked-by-js-apis).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Suggested file name. |

#### getDefaultPath23+

getDefaultPath(): string

Obtains the default path of the file selector, which corresponds to **startIn** in HTML's [option](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-file-upload#custom-processing-of-file-requests-invoked-by-js-apis).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Default path. If **startIn** is set to the public directory **downloads** or **pictures**, convert it to **download** or **images** in HarmonyOS. |

#### getDescriptions23+

getDescriptions(): Array<string>

Obtains the descriptions of a group of file types, which are optional descriptions of allowed file types and correspond to **description** in HTML's [option](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-file-upload#custom-processing-of-file-requests-invoked-by-js-apis).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<string> | Description array of the file types. |

#### isAcceptAllOptionExcluded23+

isAcceptAllOptionExcluded(): boolean

Checks whether the file selector supports the option (*/*), that is, all files. This API corresponds to **excludeAcceptAllOption** in HTML's [option](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-file-upload#custom-processing-of-file-requests-invoked-by-js-apis).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether an option that does not apply any file type filter is excluded. The value **true** indicates that an option that does not apply any file type filter is exclueded, and **false** indicates the opposite. |

#### getAcceptableFileTypes23+

getAcceptableFileTypes(): Array<Array<AcceptableFileType>>

Obtains the file types, which correspond to **types** in HTML's [option](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-file-upload#custom-processing-of-file-requests-invoked-by-js-apis).

**System capability**: SystemCapability.Web.Webview.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<Array<[AcceptableFileType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-i#acceptablefiletype23)>> | File types. |
