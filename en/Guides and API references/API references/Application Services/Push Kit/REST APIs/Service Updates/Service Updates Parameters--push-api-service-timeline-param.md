---
title: "Service Updates Parameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-api-service-timeline-param
fileName: push-api-service-timeline-param
lang: en
section: "Guides and API references > API references > Application Services > Push Kit > REST APIs > Service Updates"
updated: "2026-12-02 11:55:12"
---
# Service Updates Parameters

#### Service Updates Sending Scenarios

| Scenario | Scenario ID (sceneId) | Subscenario | Subscenario ID (subSceneId) | Remarks |
| --- | --- | --- | --- | --- |
| Takeout | 10001 | Takeout self-pickup | 100010001 | Self-pickup subscenario under the takeout scenario. |
| Takeout | 10001 | Takeout delivery | 100010002 | Delivery subscenario under the takeout scenario. |

#### Takeout Self-Pickup Structure

#### Parameters of TimelineStatusContent

| Parameter | Type | Description |
| --- | --- | --- |
| status | Integer | Subscenario status in a specified scenario for service updates. For example, for the **pending payment** status in the takeout self-pickup subscenario under the takeout scenario, the value of **status** is **1**. For details about the parameter values, please refer to [Requirements for Sending Service Updates Parameters in Specified States](#requirements-for-sending-service-updates-parameters-in-specified-states). The options are as follows: **1**: pending payment **2**: order placed **3**: in preparation **4**: ready for pickup **5**: order completed **6**: order canceled **Note:** Send requests based on the mandatory parameter and optional parameter requirements in different states. |
| orderTime | Long | Time when an order is placed. The value is a timestamp accurate to seconds. Example: 1716867321 |
| amount | String | Amount, including the currency. The value is provided by a merchant. The value contains a maximum of 16 characters. Example: $20.00 |
| productCount | Integer | Product quantity. The value ranges from 0 to 2147483647. |
| productName | String | Product name. The value contains a maximum of 256 characters. |
| productImg | String | Image SKU ID, which is a unique resource ID allocated by the system for merchant image hosting. You need to provide an image to [apply for the permission](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline#section592010820304) and obtain the image SKU ID. The value contains a maximum of 128 characters. Example: Image_001 **Note:** To change or add an image, you need to provide the image to [apply for image resource hosting](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline#section592010820304) and obtain the SKU ID again. |
| merchantName | String | Merchant name. The value contains a maximum of 256 characters. |
| paymentEndTime | String | Payment end time. The value contains a maximum of 32 characters. Example: Please pay before 17:15. |
| remainOrders | String | Number of orders to be prepared. The value contains a maximum of 16 characters. Example: 3 orders/5 cups |
| pickupNumber | String | Pickup code. The value contains a maximum of 16 characters. Example: 1234 |
| pickupTime | String | Estimated pickup time. The value contains a maximum of 32 characters. Example: 14:00 |
| waitTime | String | Estimated waiting time. The value contains a maximum of 16 characters. Example: 20–30 minutes |
| cancelTime | Long | Time when an order is canceled. The value is a timestamp accurate to seconds. Example: 1716867321 |
| cancelReason | String | Cancellation reason. The value contains a maximum of 256 characters. |
| clickAction | [ClickAction](#clickaction) Object | Action to be triggered upon widget tapping. For details, please refer to [ClickAction](#clickaction). |
| button | [ClickAction](#clickaction) Object | Action to be triggered upon widget button tapping. For details, please refer to [ClickAction](#clickaction). |
| appendButtons | Array [[ClickAction](#clickaction)] | List of actions to be triggered upon button tapping on the retention page. For details, please refer to [ClickAction](#clickaction). |

#### Requirements for Sending Service Updates Parameters in Specified States

| Status | Description | Status Node Type | Mandatory | Optional | Remarks |
| --- | --- | --- | --- | --- | --- |
| 1 | Pending payment | Start node | status paymentEndTime amount productImg productCount productName merchantName orderTime clickAction | button appendButtons | Service updates messages must start with the start node. |
| 2 | Order placed | Start node | status pickupTime amount productName merchantName productImg productCount orderTime clickAction | pickupNumber button appendButtons | Service updates messages must start with the start node. |
| 3 | In preparation | Intermediate node | status pickupNumber amount productName merchantName productImg productCount orderTime clickAction remainOrders | button appendButtons waitTime pickupTime | - |
| 4 | Ready for pickup | Intermediate node | status pickupNumber amount productName merchantName productImg productCount orderTime clickAction | button appendButtons | - |
| 5 | Order completed | End node | status amount productName merchantName productImg productCount orderTime clickAction | pickupNumber button appendButtons | Service updates end state. After an order is completed, the end state information must be pushed. |
| 6 | Order canceled | End node | status amount productName merchantName productImg productCount orderTime cancelReason cancelTime clickAction | button appendButtons | Service updates end state. After an order is canceled, the end state information must be pushed. |

#### Takeout Delivery Structure

#### Parameters of TimelineStatusContent

| Parameter | Type | Description |
| --- | --- | --- |
| status | Integer | Subscenario status in a specified scenario for service updates. For example, for the **in preparation** status in the takeout delivery subscenario under the takeout scenario, the value of **status** is **3**. For details about the parameter values, please refer to [Requirements for Sending Service Updates Parameters in Specified States](#requirements-for-sending-service-updates-parameters-in-specified-states-1). The options are as follows: **1**: pending payment **2**: order placed **3**: in preparation **4**: ready for pickup **5**: rider accepted order **6**: rider on the way to store **7**: rider arrived at store **8**: delivery in progress **9**: delivered **10**: order completed **11**: order canceled **Note:** Send requests based on the mandatory parameter and optional parameter requirements in different states. |
| amount | String | Amount. The value contains a maximum of 16 characters. Example: $20.00 |
| paymentEndTime | String | Payment end time. The value contains a maximum of 32 characters. Example: Please pay before 17:15. |
| productImg | String | Image SKU ID, which is a unique resource ID allocated by the system for merchant image hosting. You need to provide an image to [apply for the permission](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline#section592010820304) and obtain the image SKU ID. The value contains a maximum of 128 characters. Example: Image_001 **Note:** To change or add an image, you need to provide the image to [apply for image resource hosting](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline#section592010820304) and obtain the SKU ID again. |
| productCount | Integer | Product quantity. The value ranges from 0 to 2147483647. |
| productName | String | Product name. The value contains a maximum of 256 characters. |
| merchantName | String | Merchant name. The value contains a maximum of 256 characters. |
| customerAddress | String | Delivery address. The value contains a maximum of 256 characters. |
| orderTime | Long | Time when an order is placed. The value is a timestamp accurate to seconds. Example: 1716867321 |
| deliveryTime | String | Estimated delivery time. The value contains a maximum of 32 characters. Example: 18:10 |
| waitTime | String | Estimated waiting time. The value contains a maximum of 16 characters. Example: 20–30 minutes |
| realDeliveryTime | Long | Actual delivery time. The value is a timestamp accurate to seconds. Example: 1716867321 |
| remainOrders | String | Number of orders to be prepared. The value contains a maximum of 16 characters. Example: 3 orders/5 cups |
| cancelReason | String | Cancellation reason. The value contains a maximum of 256 characters. |
| cancelTime | Long | Time when an order is canceled. The value is a timestamp accurate to seconds. Example: 1716867321 |
| riderName | String | Rider name. The value contains a maximum of 16 characters. |
| riderReceiveTime | Long | Time when a rider accepts an order. The value is a timestamp accurate to seconds. Example: 1716867321 |
| riderPickupTime | Long | Time when a rider picks up products. The value is a timestamp accurate to seconds. Example: 1716867321 |
| takeawayCabinet | String | Delivery locker. The value contains a maximum of 256 characters. Example: No.2 grid of delivery locker 1 |
| pickupNumber | String | Pickup code. The value contains a maximum of 16 characters. Example: 1234 |
| clickAction | [ClickAction](#clickaction) Object | Action to be triggered upon widget tapping. For details, please refer to [ClickAction](#clickaction). |
| button | [ClickAction](#clickaction) Object | Action to be triggered upon widget button tapping. For details, please refer to [ClickAction](#clickaction). |
| appendButtons | Array [[ClickAction](#clickaction)] | List of actions to be triggered upon button tapping on the retention page. For details, please refer to [ClickAction](#clickaction). |

#### Requirements for Sending Service Updates Parameters in Specified States

| Status | Description | Status Node Type | Mandatory | Optional | Remarks |
| --- | --- | --- | --- | --- | --- |
| 1 | Pending payment | Start node | status paymentEndTime amount productImg productCount productName merchantName orderTime customerAddress clickAction | button appendButtons | Service updates messages must start with the start node. |
| 2 | Order placed | Start node | status amount productImg productCount productName merchantName orderTime customerAddress clickAction | deliveryTime pickupNumber button appendButtons | Service updates messages must start with the start node. |
| 3 | In preparation | Intermediate node | status deliveryTime amount productImg productCount productName merchantName orderTime customerAddress remainOrders clickAction | pickupNumber button appendButtons waitTime | - |
| 4 | Ready for pickup | Intermediate node | status deliveryTime amount productImg productCount productName merchantName orderTime customerAddress clickAction | pickupNumber button appendButtons | - |
| 5 | Rider accepted order | Intermediate node | status deliveryTime amount productImg productCount productName merchantName orderTime customerAddress clickAction | pickupNumber button appendButtons | - |
| 6 | Rider on the way to store | Intermediate node | status deliveryTime amount productImg productCount productName merchantName orderTime customerAddress clickAction | pickupNumber button appendButtons | - |
| 7 | Rider arrived at store | Intermediate node | status deliveryTime amount productImg productCount productName merchantName orderTime customerAddress clickAction | pickupNumber button appendButtons | - |
| 8 | Delivery in progress | Intermediate node | status deliveryTime amount productImg productCount productName merchantName orderTime customerAddress clickAction | pickupNumber button appendButtons | - |
| 9 | Delivered | Intermediate node | status realDeliveryTime amount productImg productCount productName merchantName orderTime customerAddress clickAction | pickupNumber button appendButtons | - |
| 10 | Order completed | End node | status realDeliveryTime amount productImg productCount productName merchantName orderTime customerAddress clickAction | button appendButtons | Service updates end state. After an order is completed, the end state information must be pushed. |
| 11 | Order canceled | End node | status cancelReason amount productImg productCount productName merchantName orderTime customerAddress cancelTime clickAction | button appendButtons | Service updates end state. After an order is canceled, the end state information must be pushed. |

#### Common Parameter Structure

#### ClickAction

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| type | Yes | Integer | Redirection action to be triggered upon message tapping. The options are as follows: **0**: Open the home page of the current atomic service. **1**: Open a specific page of the current atomic service. |
| text | No | String | Button text. In the button tapping scenario, this parameter is mandatory (no more than four characters). |
| action | No | String | Action corresponding to the ability of an in-app page. When **type** is set to **1**, either **action** or **uri** must be set. When both **action** and **uri** are set, **uri** is preferentially used to query the in-app page. |
| uri | No | String | URI corresponding to the ability of an in-app page. When **type** is set to **1**, either **action** or **uri** must be set. |
| data | No | Object | When **type** is set to **0** or **1**, this parameter is used to transfer data to an atomic service after a button is tapped. The value must be in the key-value format and contains a maximum of 1024 bytes. Example: {"key1": "value1", "key2": "value2"} |
