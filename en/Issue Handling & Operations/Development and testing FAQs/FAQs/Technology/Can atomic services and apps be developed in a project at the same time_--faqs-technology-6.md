---
title: "Can atomic services and apps be developed in a project at the same time?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-technology-6
fileName: faqs-technology-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > FAQs > Technology"
updated: "2025-11-18 08:00:01"
---
# Can atomic services and apps be developed in a project at the same time?

A hybrid project of apps and atomic services can be created using DevEco Studio.

Create an app project and then create an atomic service module in the project.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251118160001.93307795290162587611967416415460:50001231000000:2800:6802B04A6FA4F584F1675DE6AD3BCDE8CCF372E3BA34F4700E1161718AFC26B2.png)

Atomic services can use only the atomic service API set, while apps do not have this restriction. Modules bundled as atomic services cannot use APIs that are not in the atomic service API set. Otherwise, an error is reported during compilation, and the target binary installation package cannot be generated.
