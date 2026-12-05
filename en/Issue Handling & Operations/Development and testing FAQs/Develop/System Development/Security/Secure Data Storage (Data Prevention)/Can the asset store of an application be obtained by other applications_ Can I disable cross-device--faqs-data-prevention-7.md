---
title: "Can the asset store of an application be obtained by other applications? Can I disable cross-device sync of asset data?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-data-prevention-7
fileName: faqs-data-prevention-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Secure Data Storage (Data Prevention)"
updated: "2026-05-15 01:46:47"
---
# Can the asset store of an application be obtained by other applications? Can I disable cross-device sync of asset data?

1. Currently, the asset store service does not support data sharing across applications. Only the application that writes data to an asset store can access it.

2. To disable cross-device sync of asset data, set **SyncType** to **never** when adding the asset.
