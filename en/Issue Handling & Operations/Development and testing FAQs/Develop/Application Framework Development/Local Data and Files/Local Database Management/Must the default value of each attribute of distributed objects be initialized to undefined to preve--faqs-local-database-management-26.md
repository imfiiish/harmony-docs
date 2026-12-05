---
title: "Must the default value of each attribute of distributed objects be initialized to undefined to prevent data backfeeding?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-26
fileName: faqs-local-database-management-26
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:55"
---
# Must the default value of each attribute of distributed objects be initialized to undefined to prevent data backfeeding?

Yes. During networking of distributed data objects, if the data of the two objects with the same session ID is inconsistent, data will be synced with the object that was added to the network later. When the attribute value of a new object is **undefined**, the system retains the corresponding attribute value of the old object and receives the existing data.
