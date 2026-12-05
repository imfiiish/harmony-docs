---
title: "Address Hop to Head Unit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/car-address-hop
fileName: car-address-hop
lang: en
section: "Guides and API references > Guides > System > Hardware > Car Kit > Implementing Navigation Hop Functions"
updated: "2026-12-02 11:53:08"
---
# Address Hop to Head Unit

This capability enables users to transfer address text on their phone to a specified map app on the head unit.

#### Use Cases

Tap for address hop: When a user is on an address text screen on their phone, tapping the phone against a specified area on the vehicle's central display will transfer the address data from the phone to the head unit's map app and initiate address search.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/Ul8ZwYm5RFKnyA3EM3qkeg/en-us_image_0000002800109912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B3B5B965E241949DAF606690F4278CCE94C0A72AE21601620362DDB01238B99)

#### API Description

| API | Description |
| --- | --- |
| [accessibilityTextHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilitytexthint12)(value: string): T | Sets the accessibility text hint. |

#### Value Description

The value is a JSON string consisting of the attributes described in the following table.

| Property | Description |
| --- | --- |
| type | Text type, which must be **location**. |
| groupId | Address group ID, which is used to group multiple address texts. Address texts in the same group will be automatically combined after being transferred to the head unit. |
| index | Address index, which is used to identify the sequence of address texts in the same group. Address texts in the same group will be combined into a complete address in ascending order of indexes after being transferred to the head unit. Example: 'XXX Street' + 'XXX Mall' = 'XXX Street XXX Mall' |

You can use the address hop capability after setting **accessibilityTextHint** for the address text on the phone.

#### Development Procedure

1. Configure the capabilities.
  In the scenario of tap for address hop, set **name** in the metadata to **carHopCapability** and set **value** to **carHopAddress**. For details, please refer to [Configuring Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/car-preparations#configuring-capabilities). The sample code is as follows:
  ```
  "metadata": [
    {
      "name": "carHopCapability",
      "value": "carHopAddress"
    }
  ]
  ```
2. Define the value of **accessibilityTextHint**.
  ```
  const hintContentValue = JSON.stringify({
    type: 'location', // Type, which must be **location**.
    groupId: 1, // Group ID.
    index: 2, // Index.
  });
  ```
3. Set **accessibilityTextHint** for the address text.
  ```
  Text('xxx 1st Road')
    .fontSize(20)
    .fontWeight(FontWeight.Bold)
    .accessibilityTextHint(hintContentValue)
  
  // Single-address scenario.
  Text('xxx 2nd Road')
    .accessibilityTextHint(JSON.stringify({ type: 'location' }))
  
  // Multi-address scenario.
  Text('xxx Mall')
    .accessibilityTextHint(JSON.stringify({ type: 'location', groupId: 1, index: 1, }))
  Text('xxx Street')
    .accessibilityTextHint(JSON.stringify({ type: 'location', groupId: 1, index: 0, }))
  ```
