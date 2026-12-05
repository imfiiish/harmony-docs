---
title: "Workflow for Requesting Permissions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/determine-application-mode
fileName: determine-application-mode
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management > Requesting Application Permissions"
updated: "2026-12-02 11:53:22"
---
# Workflow for Requesting Permissions

You need to determine whether your application needs related permissions before accessing data or performing an operation. If permissions are required, request the permissions in the application installation package.

The level and [authorization mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#authorization-mode) of each permission are different. Therefore, the permission application mode is also different. Before requesting a permission, you need to:

1. Confirm the permission name based on the Required permissions or @permission field in the API, and verify the permission type by searching the permission list page.
2. Request the permission by following the corresponding operation path.

You can request a permission based on its level and authorization mode by referring to the following operation paths.

#### Requesting Permissions for Applications

| Permission Type | Authorization Mode | Operation Path |
| --- | --- | --- |
| [Open system_grant permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all) | system_grant | [Declare permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) > Access API |
| [Open user_grant permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user) | user_grant | [Declare permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) > [Request user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization) > Access API |
| [restricted permission (system authorization)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions) | system_grant | [Request restricted permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl) > [Declare permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) > Access API |
| [restricted permission (user authorization)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions) | user_grant | [Request restricted permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl) > [Declare permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) > [Request user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization) > Access API |
