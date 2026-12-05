---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-error-code
fileName: reader-error-code
lang: en
section: "Guides and API references > API references > Application Services > Reader Kit"
updated: "2026-12-02 11:54:47"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1016900002

**Error Message**

Read Page Component is not initialized.

**Description**

**ReadPageComponent** is not initialized.

**Solution**

1. Initialize **ReadPageComponent** before calling its capabilities.
2. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1016900003

**Error Message**

Invalid request.

**Description**

Invalid request.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1016900999

**Error Message**

Other error.

**Description**

Other errors.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1016910001

**Error Message**

Invalid spine item.

**Description**

Invalid content.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1016910002

**Error Message**

Unexpected spine item resource data.

**Description**

Abnormal content resource data.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1016910003

**Error Message**

Spine item resource data out of range.

**Description**

No **SpineItem** content resource corresponding to the **spineIndex** value is found.

**Solution**

1. Check whether the resource data is the result after parsing.
2. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1016910004

**Error Message**

Invalid caller.

**Description**

Invalid caller.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017000001

**Error Message**

Book parser is not initialized.

**Description**

The book parser is not initialized.

**Solution**

Check whether [getDefaultHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-book-parser#getdefaulthandler) is called successfully and whether [registerBookParser](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#registerbookparser) is called before [startPlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#startplay) to register the handler.

#### 1017000999

**Error Message**

Other error.

**Description**

Other errors.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017010001

**Error Message**

Invalid spine item.

**Description**

Invalid content.

**Solution**

1. Check whether the resource data is the result after parsing.
2. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017010002

**Error Message**

Invalid request.

**Description**

Invalid request.

**Solution**

Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017010003

**Error Message**

Book file format is unexpected.

**Description**

Book format error.

**Solution**

1. Check whether the book format is TXT, EPUB, MOBI, AZW3, or AZW.
2. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1017010004

**Error Message**

File is not exist.

**Description**

The file does not exist.

**Solution**

1. Check whether there is an imported book in the [app sandbox directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory) (**/haps/entry/files/**).
2. Try again or [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).
