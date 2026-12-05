---
title: "How is data security ensured in data management?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-40
fileName: faqs-local-database-management-40
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:59"
---
# How is data security ensured in data management?

**Question**

A database error may occur due to storage damage, insufficient storage space, lack of file system permission, or system power-off during the running of the system. How is data security ensured in data management?

**Answer**

Data management ensures data reliability and security by using three core technologies: database backup and restore, database encryption, and access control by device and data level.

[Database Backup and Restore (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-backup-and-restore): Critical data can be backed up and restored from the backup to prevent data loss.

[Database Encryption (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-encryption): The database that stores sensitive information, such as authentication credentials and financial data, can be encrypted to improve data security.

[Access Control by Device and Data Level (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/access-control-by-device-and-data-level): The access to data across devices is controlled based on the device security level and data security labels.
