---
title: "Package Splitting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-subpackages
fileName: develop-subpackages
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Basic Capabilities > Loading by Subpackage"
updated: "2026-11-19 02:50:17"
---
# Package Splitting

Assume that the file structure in the root directory is as follows:

```
|— ascf.config.json
|— app.json
|— app.js
|— app.css
|— components
|  |— cart.json
|  |— cart.hxml
|  |— cart.js
|  |— cart.css
|— pages
|  |— user
|  |  |— user.json
|  |  |— user.hxml
|  |  |— user.js
|  |  |— user.css
|— pkgA
|  |— pageA1
|  |  |— user.json
|  |  |— user.hxml
|  |  |— user.js
|  |  |— user.css
```

Declare the project's subpackage structure using the **subpackages** field in **app.json**:

```
"subpackages": [
  {
    "root": "pkgA",
    "pages": [
     "pageA1/user"
    ]
  }
],
```

Rules for converting a mini program into an atomic service:

1. Copy the **root** field from the **app.json** file and rename **resource** to the underscore format for naming subpackages.
2. In the rawfile of each subpackage, retain the directory structure in **root**.

#### Packaging Principles

- After subpackages are declared, resources within the paths specified by **subpackages** are packaged, while resources within all other paths are packaged into the main package.
- The main package can also contain its own pages. During packaging, pages are allocated into corresponding subpackages based on the path rules. Pages not specified by **subpackages** are retained in the main package.
- The root directory of a subpackage cannot be a subdirectory of another subpackage.
- Resource dependency is not allowed between subpackages. Subpackages can depend on resources of the main package, but the main package cannot depend on subpackage resources.
- The **tabbar** page must be placed in the main package.
