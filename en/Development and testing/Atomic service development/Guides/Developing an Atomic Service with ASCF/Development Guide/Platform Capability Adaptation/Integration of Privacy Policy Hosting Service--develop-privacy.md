---
title: "Integration of Privacy Policy Hosting Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-privacy
fileName: develop-privacy
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Platform Capability Adaptation"
updated: "2026-11-19 02:50:11"
---
# Integration of Privacy Policy Hosting Service

1. Integrating the Privacy Policy Hosting Service
  To ensure a consistent user experience and streamline atomic service release reviews, your atomic service shall integrate the privacy policy hosting service of the platform. This enables the platform to display a unified privacy statement pop-up to users.
  Custom privacy statement pop-ups are not allowed.
  It is not allowed to display two privacy statement pop-ups simultaneously, as it may affect user experience.
  After integrating the privacy policy hosting service, you only need to configure the privacy statement and user agreement.
2. Requesting Permissions
  You shall request permissions for your atomic service from the platform based on its category. You shall request sensitive permissions only in reasonable and necessary scenarios, minimize the use of such permissions, and specify the purpose of using sensitive permissions. It is not allowed to request permissions from users in advance for unnecessary scenarios upon the first launch of your atomic service. Disabling unnecessary permissions shall not affect the availability of basic functions. After a user rejects the authorization, your atomic service shall not frequently display pop-ups to request permissions unrelated to the current service scenario. For details about how to request permissions, see [Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-authorization).
