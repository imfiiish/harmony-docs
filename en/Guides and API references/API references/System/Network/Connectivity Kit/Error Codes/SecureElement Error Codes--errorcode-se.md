---
title: "SecureElement Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-se
fileName: errorcode-se
lang: en
section: "Guides and API references > API references > System > Network > Connectivity Kit > Error Codes"
updated: "2026-12-02 12:01:38"
---
# SecureElement Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 3300101 Abnormal SE Service Status

**Error Message**

IllegalStateError, an attempt is made to use an SE session that has been closed.

**Description**

The SecureElement (SE) service is abnormal.

**Possible Causes**

1. The SE service is disconnected.
2. If the application accesses a SIM card or SIM2 card, check whether the corresponding card is inserted into the card slot.

**Solution**

1. Close the SE service.
2. Set up a connection with the SE service again.

#### 3300102 Failed to Find the Desired SE

**Error Message**

NoSuchElementError, the AID on the SE is not available or cannot be selected.

**Description**

The desired SE is not found.

**Possible Causes**

1. The aid value of the parameter is incorrect.
2. The SE channel is occupied.

**Solution**

1. Enter a correct aid value.
2. Close the SE channel and then re-establish a connection.
3. Restart the device and try again.

#### 3300103 Failed to Obtain the Access Rule

**Error Message**

SecurityError, the calling application cannot be granted access to this AID or the default applet on this session.

**Description**

The access rule cannot be obtained.

**Possible Causes**

The Secure Element does not contain the access control rule that the application depends on.

**Solution**

1. Write the correct access control rule to the Secure Element.
2. Close the SE service and set up a connection with the SE service again.

#### 3300104 SE Chip I/O Exception

**Error Message**

IOError, there is a communication problem to the reader or the SE.

**Description**

The I/O of the SE chip is abnormal.

**Possible Causes**

1. The communication with the SE chip is abnormal.
2. The SE chip is abnormal.

**Solution**

1. Close the SE service and set up a connection with the SE service again.
2. Restart the device.
