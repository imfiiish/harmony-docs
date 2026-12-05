---
title: "Can I apply for mobile number authorization from users to complete account association once they access atomic services? How can I optimize user experience?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-common-account-7
fileName: faqs-common-account-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > FAQs > Product > Account FAQs"
updated: "2025-11-18 08:00:04"
---
# Can I apply for mobile number authorization from users to complete account association once they access atomic services? How can I optimize user experience?

Atomic services allow for silent login. This means after starting an atomic service, users can view, browse, and use common functions of the service instantly. You can collect mobile numbers from users and associate mobile numbers with accounts only when appropriate. It is not allowed to display the mobile number authorization page to obtain users' mobile numbers immediately after users access atomic services or before they start to browse content. In addition, it is not allowed to apply for unnecessary permissions from users in improper scenarios.

You must use the scenario-based authorization button to invoke the mobile number authorization page and complete authorization. The scenario-based authorization page supports the button, text link, icon, and icon+text.

If multiple function entries on the developer page can be viewed and used only after users are associated with developer accounts, it is recommended that you optimize the service process before obtaining mobile number authorization from users.

**Improper case:**

A user has to complete mobile number authorization to continue browsing any content within an atomic service. However, the content on the opened page does not rely on the authorization of the user's mobile number.
