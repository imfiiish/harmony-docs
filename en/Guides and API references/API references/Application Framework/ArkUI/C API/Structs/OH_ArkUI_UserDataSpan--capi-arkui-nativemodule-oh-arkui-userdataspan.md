---
title: "OH_ArkUI_UserDataSpan"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-oh-arkui-userdataspan
fileName: capi-arkui-nativemodule-oh-arkui-userdataspan
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_ArkUI_UserDataSpan

```
typedef struct OH_ArkUI_UserDataSpan OH_ArkUI_UserDataSpan
```

#### Overview

Defines a user data span style, which is used to attach custom user data to a styled string in rich text for data identification and association during text interaction or custom rendering. For example, it can be used in scenarios such as attaching a message ID to a message text span in an instant messaging application, or attaching a custom-style tag to a text fragment in a rich text editor.

Call [OH_ArkUI_UserDataSpan_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_userdataspan_create) to create a user data span style object.

After use, call [OH_ArkUI_UserDataSpan_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_userdataspan_destroy) to destroy the user data span style object.

After successful creation, call [OH_ArkUI_UserDataSpan_SetUserData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_userdataspan_setuserdata) to set the user data.

Call [OH_ArkUI_UserDataSpan_GetUserData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h#oh_arkui_userdataspan_getuserdata) to obtain the user data.

**Since**: 24

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [styled_string.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-styled-string-h)
