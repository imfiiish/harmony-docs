---
title: "Asynchronous Package Splitting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/asynchronous-subcontracting
fileName: asynchronous-subcontracting
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Basic Capabilities > Loading by Subpackage"
updated: "2026-11-19 02:50:19"
---
# Asynchronous Package Splitting

In an atomic service, different subpackages correspond to different download units. If multiple subpackages share a custom component or [require](#referencing-js-modules-in-common-subpackages) a JS module, these resources must be placed in the main package. This ensures proper functionality across subpackages but increases the main package size, potentially impacting startup performance.

The asynchronous package splitting feature enables certain content spanning subpackages to be downloaded and used asynchronously via configurations and new APIs. This reduces the main package size and improves startup performance.

This feature is implemented through the configuration of common subpackages. After a subpackage is configured as a common one, it can be referenced across packages. Typical use cases are as follows:

- The main package references resources in a common subpackage.
- A subpackage references resources in a common subpackage.
- A common subpackage references resources in other common subpackages.

NOTE

Enabling [preloading](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-preloading) may prolong the loading duration of common subpackages. You are advised not to configure [preloading](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-preloading) when using asynchronous loading of subpackages.

#### Common Subpackage

Common subpackages are a special type of subpackages within atomic services and cannot run independently. Once configured, resources of all types in common subpackages can be asynchronously referenced by other subpackages.

It is recommended that common subpackages be shared as reusable capability units. You can place common capabilities that the startup flow does not strongly depend on in common subpackages and use resources in common subpackages asynchronously, solving the problem of oversized main packages. Only JS modules and custom components support this feature. An atomic service can have multiple common subpackages. You are advised to configure only one common subpackage to avoid affecting the running performance due to multiple downloads.

**Differences from ordinary subpackages**

Common subpackages can be referenced by other subpackages.

**Configuration example**

Below shows the directory structure of an atomic service that supports common subpackages:

```
├── app.css
├── app.js
├── app.json
├── packageA
│   └── pages
│       ├── pageOne
│       └── pageTwo
├── packageB
│   └── components
│       ├── component1
│       └── component2
├── pages
│   ├── index
│   └── logs
└── utils
```

In the **subpackages** configuration item of **app.json**, you can set **common** to **true** to declare a subpackage as a common subpackage.

The following configures **packageB** as a common subpackage:

```
{
  "pages": ["pages/index", "pages/logs"],
  "subpackages": [
    {
       "root": "packageA",
       "pages": ["pages/pageOne", "pages/pageTwo"]
    },
    {
       "root": "packageB",
       "pages": [],
       "common": true
     }
    ]
}
```

Constraints

Common subpackages comply with all constraints that apply to ordinary subpackages. The processing method of custom components in common subpackages is the same as that in ordinary subpackages. In addition, note the following when using common subpackages:

- Resources in common subpackages can be referenced only asynchronously. Currently, only custom components (used with placeholder components) and JS files are supported.
- Asynchronous referencing of template, CSS, HJS, and image resources is not supported.
- The size of a single common subpackage cannot exceed 2 MB.

#### Referencing Custom Components in Common Subpackages

When a subpackage references custom components from other subpackages, those components will be unavailable until their respective subpackages are downloaded and injected. You can set a placeholder component for the custom component of another subpackage and render the placeholder component as a substitute. After the main content on the page is rendered, the subpackage is downloaded to replace the placeholder component.

Below shows how the main package or a subpackage references the custom component of a common subpackage:

```
{
  "usingComponents": {
    "custom-button": "/packageB/components/component1/component1"
  },
  "componentPlaceholder": {
    "custom-button": "view"
  }
}
```

In this configuration, the **custom-button** component is referenced across subpackages. During rendering, the built-in **view** component is used as a placeholder. Once the main page elements are rendered, **packageB** is downloaded and replaces the placeholder component.

You can call [has.onLazyLoadError](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-app-event#hasonlazyloaderror) to listen for the loading event.

#### Referencing JS Modules in Common Subpackages

When the code of a subpackage references the code of another subpackage, the reference result needs to be obtained asynchronously to avoid blocking code execution during the download process.

#### require

Imports a module. It returns the APIs exposed by the module through **module.exports** or **exports**. To import a module from another subpackage, you can configure **callback** to asynchronously obtain the specified module. If the asynchronous obtaining fails, the **error** callback function is triggered. Alternatively, **require.async** can be called, and the value is returned using a promise.

**Syntax**

```
require(path, callback, error);
```

**Parameters**

| Name | Type | Mandatory | Description | Earliest Supported Version |
| --- | --- | --- | --- | --- |
| path | string | Yes | Path of the module file to be imported relative to the current file. The absolute path is not supported by default. | 1.0.0 |
| callback | function | No | Callback function triggered on an asynchronous loading success. The parameter of this callback function is the successfully loaded module. This parameter is mandatory when the asynchronous **require** capability is used. If this parameter is not specified, synchronous reference is used. | 1.0.8 |
| error | function | No | Callback function triggered on an asynchronous loading failure. The parameters of this callback function are the error information and the module name. | 1.0.8 |

**Returns**

- If **require** is called synchronously, the execution result is returned.
- If **require** is called asynchronously, no value is returned. The execution result is returned through the callback.

**Returns of error**

| Name | Type | Description | Earliest Supported Version |
| --- | --- | --- | --- |
| mod | string | Input path. | 1.0.8 |
| errMsg | string | Error details. | 1.0.8 |

**Example**

```
// b.js in packageB
function sayHello(name) {
  console.info(`Hello ${name} !`);
}

module.exports = {
  sayHello: sayHello
};
```

```
// Reference b.js in packageA.
require('../../../packageB/js/b.js', (mod) => {
  mod.sayHello('ASCF');
  console.info ('Loading succeeded.');
}, (error) => {
  console.error('Loading failed.', error);
});
```

#### require.async Chain Call

The following describes the chain call of **require.async**.

**Syntax**

```
require.async(path);
```

**Parameters**

| Parameter | Type | Mandatory | Description | Earliest Supported Version |
| --- | --- | --- | --- | --- |
| path | string | Yes | Path of the module file to be imported relative to the current file. The absolute path is not supported by default. | 1.0.8 |

**Returns**

**Promise<Object>**: execution result of **require**

**Returns of error**

| Parameter | Type | Description | Earliest Supported Version |
| --- | --- | --- | --- |
| mod | string | Input path. | 1.0.8 |
| errMsg | string | Error details. | 1.0.8 |

**Example**

```
// Reference b.js in packageA.
require.async('../../../packageB/js/b.js').then((mod) => {
  mod.sayHello('ASCF');
  console.info ('Loading succeeded.');
}).catch((error) => {
  console.error('Loading failed.', error);
});
```

Enumerated values of task status in **errMsg** are described as follows.

| Name | Value | Description |
| --- | --- | --- |
| CREATE_TASK_FAILED | -4 | Failed to create a download task. |
| HIGHER_VERSION_INSTALLED | -3 | The same or a later version already exists on the user's device. |
| TASK_ALREADY_EXISTS | -2 | The download task already exists. |
| TASK_UNFOUND | -1 | The download task does not exist. |
| DOWNLOAD_PAUSING | 2 | The download task is paused. |
| DOWNLOAD_FAILED | 5 | Download failed. |
| DOWNLOAD_WAIT_WIFI | 6 | Downloads are allowed only over Wi-Fi. Currently, mobile data is being used, so users need to wait for a Wi-Fi connection. |
| INSTALL_FAILED | 23 | Installation failed. |

Enumerated values of error code in **errMsg** are described as follows.

| Name | Value | Description |
| --- | --- | --- |
| MODULE_ALREADY_EXISTS | -8 | The module already exists. |
| MODULE_UNAVAILABLE | -7 | The module to be downloaded does not exist or does not match the device. |
| INVALID_REQUEST | -6 | The request is invalid because it contains inaccurate information. |
| NETWORK_ERROR | -5 | The request fails due to a network error. |
| INVOKER_VERIFICATION_FAILED | -4 | The caller information is abnormal. |
| FOREGROUND_REQUIRED | -3 | On-demand loading is allowed only when the atomic service is running in the foreground. |
| ACTIVE_SESSION_LIMIT_EXCEEDED | -2 | The request is denied due to existing download requests. |
| FAILURE | -1 | Failure. |
| DOWNLOAD_WAIT_WIFI | 1 | Downloads are allowed only over Wi-Fi. Currently, mobile data is being used, so users need to wait for a Wi-Fi connection. |
