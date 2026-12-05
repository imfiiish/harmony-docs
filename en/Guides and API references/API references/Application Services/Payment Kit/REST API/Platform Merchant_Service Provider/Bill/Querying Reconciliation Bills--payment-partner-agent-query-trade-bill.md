---
title: "Querying Reconciliation Bills"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-agent-query-trade-bill
fileName: payment-partner-agent-query-trade-bill
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > REST API > Platform Merchant/Service Provider > Bill"
updated: "2026-12-02 11:55:17"
---
# Querying Reconciliation Bills

#### Function

Downloads offline forms of reconciliation bills.

1. Bills are automatically generated every day, regardless of whether transactions are generated. If the query date exceeds the limit or no file is generated, no file download information is returned. In other cases, file download information is returned.
2. After the bills are downloaded, you are advised to traverse the attachment directory to obtain the .csv files for parsing.
3. When parsing the form content, consider form updates, such as adding columns.

#### Scenario

To help you streamline merchant transaction reconciliation, this API provides access to the download links for Huawei Pay offline reconciliation files.

#### Prototype

- **Protocol:** HTTPS GET
- **Direction:** Your server -> Payment Kit server
- **URL**: https://petalpay-developer.cloud.huawei.com.cn/api/v1/partner/bill/trade-bill/downloadInfo?billDate=xxxxxx[&subMercNo=xxxxxx]
- **Data format:**
  Request: Content-Type: application/json
  Response: Content-Type: application/json

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |
| PayMercAuth | Yes | String | The value is a JSON string of [PayMercAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#paymercauth). |

**Request Query**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| billDate | Yes | String | Bill date. Only bills generated within 90 days can be queried. The value must be accurate to a specific day in the format of yyyyMMdd (for example, **20210101**). Bills of the current day cannot be downloaded. Only bills generated before 24:00 of the previous day can be downloaded. Bills of the current day are generally generated after 09:00 of the next day. In special cases (for example, system exceptions), the generation may be delayed. |
| subMercNo | No | String | Sub-merchant number. If this parameter is specified, the returned bill will only contain records for this sub-merchant. By default, records for all sub-merchants under the main merchant are queried. |

#### Request Example

```
GET /api/v1/partner/bill/trade-bill/downloadInfo?billDate=20221010 HTTP/1.1
Content-Type: application/json;charset=UTF-8
PayMercAuth: {"callerId":"10132120***","traceId":"202305151520201971407","time":1684135220018,"authId":"120291744647139***","headerSign":"qnZUnn7I+tI1HTaOEV3jJAPbTVYpV+j/KWs********************e/VDQ2LXeZFqtk/wU2A14dsRr1bZxIhSA+85LSmZd3YkzZwJlmZpgXA0oHptyUM=","bodySign":"lpFEmBEE4Ds5SgmW5oKq7VXVmVZg8YRwK1LZe/9L6I/yJ/fr1Pe1RaX+********************eoFGxFyzqYAFHwCTqwmJKQzK9GM2xCp60RM="}
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |

**Response Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| resultCode | Yes | String | Result code. The value **000000** indicates success, and other values indicate failure. |
| resultDesc | Yes | String | Result description. |
| subCode | No | String | Service result code. |
| subDesc | No | String | Service result description. |
| sign | Yes | String | Signature, which is used to perform anti-tamper verification on response packets. |
| billDownloadParam | No | [BillDownloadParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#billdownloadparam) | Bill download request information. The value is returned when bill data is generated. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "sign": "MEUCIGnmUY8Yg34Ma5NBwqYzLBdNGTg********************oKn+cRVu/W3HH+8WGGJsV3TA=",
  "resultCode": "000000",
  "resultDesc": "Success",
  "billDownloadParam": {
    "headers": {
      "Authorization": "AWS4-HMAC-SHA256 Credential=BJIIJMUMOQKXDCODXVCG/2022110********************z-content-sha256;x-amz-date, Signature=e7275216278aebc548f413f899eb2f4d82011ed479087f0055c702fa6addc8e5",
      "x-amz-content-sha256": "UNSIGNED-PAYLOAD",
      "x-amz-client-request-id": "20210863286224479792",
      "x-amz-date": "20221103T005326Z",
      "connection": "close",
      "Host": "petalpay-merchant-test-001.obs.cn-north-4.myhuaweicloud.cn",
      "user-agent": "Apache-HttpAsyncClient/4.1.2 (Java/1.8.0_272)",
      "Content-Type": "application/octet-stream"
    },
    "method": "GET",
    "downloadUrl": "https://petalpay-merchant-test-001.obs.cn-north-4.myhuaweicloud.cn/xxxxxx.zip"
  }
}
```

#### Result Codes

For error codes of **resultCode** other than **400000**, see [Common Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-error-code-rest#common-result-codes).

| Return Code | Result Codes | Description | Solution |
| --- | --- | --- | --- |
| 400000 | INVALID_ARGUMENTS | Invalid parameter. | Check the request parameters. |
| 400000 | BILL_SWITCH_NOT_TURN_ON | The billing setting is not enabled. | Check and [enable the billing setting](#function). |
| 400000 | INVALID_SUB_MERCNO | The permission is abnormal. The requested sub-merchant number is not associated with the authenticated merchant. | Check whether the sub-merchant number is correctly associated with the authenticated merchant. |
| 400000 | UNKNOWN_ERROR | Service temporarily unavailable. Try again later. | Try again later. |

#### Example of File Download

```
RestTemplate restTemplate = new RestTemplate(new HttpComponentsClientHttpRequestFactory(HttpClients.createSystem()));
HttpHeaders headers = new HttpHeaders();
// billResponse is the response object of the bill request API.
billResponse.getBillDownloadParam().getHeaders().forEach(headers::add);
HttpEntity<?> httpEntity = new HttpEntity<>(headers);
ResponseEntity<byte[]> responseEntity = restTemplate.exchange(billResponse.getBillDownloadParam().getDownloadUrl(), HttpMethod.GET, httpEntity, byte[].class, new Object[0]);
if (responseEntity.getStatusCode() == HttpStatus.OK) {
    // The path "./Reconciliation statement 2022xxxx.zip" can be customized.
    Files.write(Paths.get (./Reconciliation statement 2022xxxx.zip), responseEntity.getBody());
}
```

#### Reconciliation Statement File Description

| Field | Mandatory | Description | Example Value |
| --- | --- | --- | --- |
| Merchant Name | No | Name of the Huawei Pay merchant that initiates the transaction. | ****** merchant |
| Merchant Number | Yes | Number of the Huawei Pay merchant that initiates the transaction. | 1015******89 |
| Creation Time | Yes | Time when the transaction is created, in the format of yyyy-MM-dd HH:mm:ss. | 2022-08-25 10:29:19 |
| Completion Time | Yes | Time when the transaction is completed, in the format of yyyy-MM-dd HH:mm:ss. | 2022-08-25 10:29:19 |
| Transaction Order Number | Yes | ID allocated by Huawei Pay to the order. | 122082320******0000007764421 |
| Merchant Order Number | Yes | Merchant order number, which is passed by the merchant and corresponds to the **mercOrderNo** field in the order API. | Pec4ae35b3ec0476de8e825bce****** |
| Transaction Status | Yes | Status of the transaction. - Successful - Failed | Successful |
| Transaction Type | Yes | Type of the order, including but not limited to the following (more types may be added in the future): - Receipt: order in which payment is collected through Huawei Pay - Refund: order in which a refund is made to a user - Withholding: order in which payment is made to a specified bank account - Merchant top-up: order in which bank funds are topped up to a merchant account - Merchant withdrawal: order in which funds are withdrawn from a merchant account to a bank - Allocation: order in which collected funds are allocated to a partner - Allocated fund recovery (inflow): order in which funds are recovered from partners after allocation - Allocated fund recovery (outflow): order in which partners recover funds after allocation - Merchant receipt: order in which payment is collected through Huawei Pay - B2C transfer: order in which funds are transferred to a user's payment account | Receipt |
| Product Instance ID | No | Transaction product ID used in the order. | 8478701144******88 |
| Product Name | No | Transaction product name used in the order. | Quick payment by debit card |
| Bank Name | No | Bank where the transaction in the order is made. | ICBC |
| Card Type | No | Bank card type where the transaction in the order is made. - Debit card - Credit card | Debit card |
| Transaction Currency | Yes | Transaction currency of the order. The default value is **CNY**. | CNY |
| Transaction Amount (CNY) | Yes | Actual payment amount of the order. The value can contain a maximum of two decimal places. | 0.06 |
| Order Amount (CNY) | Yes | Total amount of the order, including the payment amount and discount amount. The value can contain a maximum of two decimal places. | 0.06 |
| Discount Amount (CNY) | No | Deduction and exemption amount of the order when the user makes the payment. The value can contain a maximum of two decimal places. | 0 |
| Handling Fee Amount (CNY) | Yes | Transaction handling fee generated by the order. The value can contain a maximum of two decimal places. | 0.01 |
| Partner Merchant Number | No | Merchant number of the party that initiates the fee allocation order. | 1015******89 |
| Partner Merchant Name | No | Merchant name of the party that initiates the fee allocation order. | xyz |
| Original Transaction Order Number | No | Original transaction order number in the Huawei Pay system for refund or fee allocation. | 124042317******0740873494880 |
| Original Merchant Order Number | No | Original merchant order number for refund or fee allocation. | czl00120******554112 |
| Merchant Reserved Information | No | Merchant reserved information during pre-order. | payload test |
| AppID | No | App ID. If app ID verification is not configured for merchant transactions, this parameter is left empty. | 5765880******8652727 |
| User ID | No | OpenID generated based on the merchant app ID. If app ID verification is not configured for merchant transactions, this parameter is left empty. | 2248554******3012454 |
| Handling fee receiver | No | ID of the merchant to which the handling fee is charged. | 1135******82 |
