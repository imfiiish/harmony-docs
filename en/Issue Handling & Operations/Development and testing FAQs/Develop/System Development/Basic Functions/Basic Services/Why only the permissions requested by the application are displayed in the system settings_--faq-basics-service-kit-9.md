---
title: "Why only the permissions requested by the application are displayed in the system settings?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faq-basics-service-kit-9
fileName: faq-basics-service-kit-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Basic Functions > Basic Services"
updated: "2026-05-15 01:46:49"
---
# Why only the permissions requested by the application are displayed in the system settings?

This feature is a system specification. The permission switch is displayed on the application details page only after the [requestPermissionsFromUser](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) API is called and the user grants or denies the permission. This feature provides a clearer permission management page for users. For an application that has never been started by a user, too many permissions on the application details page may cause confusion.
