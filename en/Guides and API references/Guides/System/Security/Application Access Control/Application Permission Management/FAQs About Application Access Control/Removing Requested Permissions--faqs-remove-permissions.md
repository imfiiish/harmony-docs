---
title: "Removing Requested Permissions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/faqs-remove-permissions
fileName: faqs-remove-permissions
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management > FAQs About Application Access Control"
updated: "2026-12-02 11:53:22"
---
# Removing Requested Permissions

If you need to remove a previously acquired permission due to application feature adjustments or other changes, you can perform the operation by referencing the following methods.

1. Delete the declaration of the permission from the module.json5 file of the project.
2. Package your application again.

The built application will not contain the permission.

For restricted open permissions, permissions available to enterprise applications, and permissions available to MDM applications, the profile will retain the original permissions after the application is repackaged, which does not affect application release. The platform review will be based on the permission settings in the **module.json5** file.
