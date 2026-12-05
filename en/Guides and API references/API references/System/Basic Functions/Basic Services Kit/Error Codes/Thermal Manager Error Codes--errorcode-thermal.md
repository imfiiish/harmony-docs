---
title: "Thermal Manager Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-thermal
fileName: errorcode-thermal
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > Error Codes"
updated: "2026-12-02 12:01:50"
---
# Thermal Manager Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 4800101 Service Connection Failure

**Error Message**

Failed to connect to the service.

**Description**

This error code is reported if a service connection failure occurs.

**Possible Causes**

1. The system service stops running.
2. The internal communication of system services is abnormal.

**Procedure**

Check whether the system services are running properly.

1. Run the following command on the console to view the current system service list:
  ```
  > hdc shell hidumper -ls
  ```
2. Check whether **ThermalService** is included in the system service list.
