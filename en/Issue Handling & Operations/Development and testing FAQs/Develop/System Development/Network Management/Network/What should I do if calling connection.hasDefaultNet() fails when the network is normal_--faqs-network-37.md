---
title: "What should I do if calling connection.hasDefaultNet() fails when the network is normal?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-37
fileName: faqs-network-37
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:57"
---
# What should I do if calling connection.hasDefaultNet() fails when the network is normal?

**Symptom**

The mobile phone is connected to the Internet and can access web pages properly. However, calling **connection.hasDefaultNet()** fails, and the callback function returns an error.

**Cause**

The application has not applied for the **ohos.permission.GET_NETWORK_INFO** permission.

**Solution**

The **ohos.permission.GET_NETWORK_INFO** permission is required for using the **connection.hasDefaultNet** API. In the stage model, declare the permission in the **module.json5** configuration file. The code snippet is as follows:

```
{
  "module": {
    // ...
    "requestPermissions": [
      {
        "name": "ohos.permission.GET_NETWORK_INFO",
        "reason": "$string:reason",
        "usedScene": {
          "abilities": [
            "FormAbility"
          ],
          "when": "inuse"
        }
      }
    ]
  }
}
```

**Reference**

[Access Control Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/access-token-overview)
