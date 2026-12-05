---
title: "'js' Tag"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-framework-js-tag
fileName: js-lite-framework-js-tag
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Lite) > Framework Description"
updated: "2026-12-02 11:59:31"
---
# "js" Tag

The "js" tag contains the instance name and page route information.

| Tag | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| name | string | default | Yes | Name of the JavaScript instance. |
| pages | Array | - | Yes | Route information. For details, see ["pages"](#pages). |

The "name" and "pages" tags are configured in the "js" tag of the configuration file.

#### "pages"

Defines the route information of each page. Each page consists of the page path and page name. The page file name is the page name. For example:

```
{
  // ...
  "pages": [
    "pages/index/index",
    "pages/detail/detail"
  ]
  // ...
}
```

- The application home page is fixed to **pages/index/index**.
- The page name should not be a component name, for example, **text.hml** or **button.hml**.

#### Example

```
{
  "app": {
    "bundleName": "com.example.player",
    "version": {
        "code": 1,
        "name": "1.0"
    },
    "vendor": "example"
  },
  "module": {
    // ...
    "js": [
      {
        "name": "default",
        "pages": [
          "pages/index/index",
          "pages/detail/detail"
        ]
      }
    ],
    "abilities": [
      {
        // ...
      }
    ]
  }
}
```
