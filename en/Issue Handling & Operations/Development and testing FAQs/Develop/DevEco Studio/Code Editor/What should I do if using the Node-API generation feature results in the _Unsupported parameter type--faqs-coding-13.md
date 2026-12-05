---
title: "What should I do if using the Node-API generation feature results in the 'Unsupported parameter type.' or 'Unsupported return type.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-coding-13
fileName: faqs-coding-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Code Editor"
updated: "2026-05-15 01:46:27"
---
# What should I do if using the Node-API generation feature results in the "Unsupported parameter type." or "Unsupported return type." error?

**Symptom**

An error occurs for generating glue code when you right-click a function and choose **Generate...** > **NAPI** from the shortcut menu.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/5xqRyZBCR3-EH_4wwwq_Xg/en-us_image_0000002229604265.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B9E6DD898358F10B562E2E5D8AA0C412844FA98310FCB37EE4614CB9BC47DB2)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/3PK43ZaWS62G6hWk41AjmQ/en-us_image_0000002194318496.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=465F1D4E118A80FCC4C9517AD571D7CBCA91437FE337A73119AB87588B0C1207)

**Solution**

Modify the function parameter or return value type to a type that is supported.

Currently, the following types are supported, with JS types indicated before the colon (:) and their corresponding C++ types following after:

- void: void
- number: int, int32_t, uint32_t, int64_t, uint64_t, double (float is not supported by Node-API)
- string: char*, char16_t*, const char*, const char16_t*, char, char const, const char, std::string
- boolean: Boolean
- User-defined structure type: C++ user-defined structure type class (excluding system library classes)
- Array<>: std::vector<>, std::array<> (including nested parsing)

The following types are not supported:

- Template functions
- Template classes
- Enumerations
- Unions
- System containers other than std::vector<> and std::array<>, such as iterator, set, map, list, and stack
- System library classes other than user-defined classes
- Other references and pointers
- Function type conversion, for example, a function returning a callback function
- auto
