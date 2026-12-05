---
title: "Rcp_FormFieldFileValue"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___form_field_file_value
fileName: _rcp___form_field_file_value
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_FormFieldFileValue

#### Overview

Form field file value.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char [contentType](#contenttype) [[RCP_MAX_CONTENT_TYPE_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_max_content_type_len)] | Content type of multi-part form data. |
| char [remoteFileName](#remotefilename) [[RCP_MAX_FILENAME_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_max_filename_len)] | Remote file name of multi-part form data. |
| [Rcp_ContentOrPathOrCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___content_or_path_or_callback) [contentOrPathOrCb](#contentorpathorcb) | Content of multi-part form data. |

#### Struct Member Variable Description

#### contentOrPathOrCb

```
Rcp_ContentOrPathOrCallback Rcp_FormFieldFileValue::contentOrPathOrCb
```

**Description**

Content of multi-part form data.

#### contentType

```
char Rcp_FormFieldFileValue::contentType[RCP_MAX_CONTENT_TYPE_LEN]
```

**Description**

Content type of multi-part form data.

#### remoteFileName

```
char Rcp_FormFieldFileValue::remoteFileName[RCP_MAX_FILENAME_LEN]
```

**Description**

Remote file name of multi-part form data.
