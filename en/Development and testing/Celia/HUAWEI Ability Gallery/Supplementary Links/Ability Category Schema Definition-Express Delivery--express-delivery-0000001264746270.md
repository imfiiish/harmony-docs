---
title: "Ability Category Schema Definition-Express Delivery"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/express-delivery-0000001264746270
fileName: express-delivery-0000001264746270
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Express Delivery

#### **Express Delivery**

**logistics-searchLogisticsInfo**

**Request**

Delivery status check request.

A request example is as follows for check by express tracking number:

```
{
  "slots": { 
    "trackingNoList": {
      "name": "trackingNoList",
      "slotType": "string",
      "values": [
        {
          "real": "{\"trackingNo\":\"1234567890\",\"vendor\":\"STO\"}"
        }
      ]
    }
  }
}
```

A request example is as follows for check by mobile number:

```
{
  "slots": {
    "phoneNoList": {
      "name": "phoneNoList",
      "slotType": "string",
      "values": [
        {
          "real": "{\"phoneNo\":\"13800001234\"}"
        }
      ]
    },
    "excludeStates": {
      "name": "excludeStates",
      "slotType": "string",
      "values": [
        {
          "real": "{\"state\":\"FINISH\"}"
        }
      ]
    },
    "pageNo": {
      "name": "pageNo",
      "slotType": "integer",
      "values": [
        {
          "real": "{\"pageNo\":0}"
        }
      ]
    },
    "limit": {
      "name": "limit",
      "slotType": "integer",
      "values": [
        {
          "real": "{\"limit\":25}"
        }
      ]
    },
    "containDetails": {
      "name": "containDetails",
      "slotType": "integer",
      "values": [
        {
          "real": "{\"containDetails\":1}"
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| trackingNoList | List of express tracking numbers. | No | PackageTrackingIdentityItem[] | Maximum number of items: 10 |
| phoneNoList | List of mobile numbers. | No | PhoneInfoItem[] | Maximum number of items: 10 |
| excludeStates | Delivery status that does not need to be returned. | No | ExcludePackageStateItem[] | Maximum number of items: 8 |
| pageNo | Specified page number for query in pagination mode, which starts from 0. | No | int |  |
| limit | Maximum number of delivery records that can be returned on a page. The maximum value is **25**. | No | int | Maximum value: 25 |
| containDetails | Indicates whether to return logistics details. The options are **0** (no) and **1** (yes). | No | int | Enumerated values: **0**and **1** |

**Response**

Delivery status check response.

A response example is as follows:

```
{
  "items": [
    {
      "total": 10,
      "packageInfoList": [
        {
          "trackingNo": "859143010012",
          "phoneNo": "13800001234",
          "cpLogo": {
            "small": {
              "url": "https://imageurl/small.jpg",
              "widthPixels": 80,
              "heightPixels": 80
            },
            "medium": {
              "url": "https://imageurl/medium.jpg",
              "widthPixels": 120,
              "heightPixels": 120
            },
            "large": {
              "url": "https://imageurl/large.jpg",
              "widthPixels": 256,
              "heightPixels": 256
            }
          },
          "vendor": "SF",
          "vendorName": "SF Express",
          "vendorLogo": {
            "small": {
              "url": "https://imageurl/small.jpg",
              "widthPixels": 80,
              "heightPixels": 80
            },
            "medium": {
              "url": "https://imageurl/medium.jpg",
              "widthPixels": 120,
              "heightPixels": 120
            },
            "large": {
              "url": "https://imageurl/large.jpg",
              "widthPixels": 256,
              "heightPixels": 256
            }
          },
          "packageDescription": "Signing for reception",
          "state": "FINISH",
          "operateDescription": ",
          "operateMessage": "The user has signed for reception.",
          "operateName": "User name",
          "operateTime": "20190101093000",
          "trackingDetails": [
            {
              "time": "20190101093000",
              "context": "You have signed for this package. Thank you for using XXX Express."
            },
            {
              "time": "20190101080500",
              "context": "Your package is on its way (courier: XXX; mobile number: 13500001234). It will need to be signed for upon delivery. Thank you for your patience."
            },
            {
              "time": "20190101065000",
              "context": "Your package has arrived at the XXX service center."
            }
          ],
          "additionalInfo": {
            "orderInfo": [
              {
                "merchant": "JD",
                "orderLink": {
                  "webURL": "web url",
                  "deepLink": {},
                  "quickApp": {}
                },
                "commodityInfo": [
                  {
                    "productId": "12345678",
                    "productName": "XXX item",
                    "productImageUrl": {
                      "small": {
                        "url": "https://imageurl/small.jpg",
                        "widthPixels": 80,
                        "heightPixels": 80
                      },
                      "medium": {
                        "url": "https://imageurl/medium.jpg",
                        "widthPixels": 120,
                        "heightPixels": 120
                      },
                      "large": {
                        "url": "https://imageurl/large.jpg",
                        "widthPixels": 256,
                        "heightPixels": 256
                      }
                    },
                    "productDetailLink": {
                      "webURL": "web url",
                      "deepLink": {},
                      "quickApp": {}
                    }
                  }
                ]
              }
            ]
          },
          "getcode": "123456",
          "address": "Locker on the west side of XXX",
          "onboxTime": "20190101091500",
          "cabinetLocation": {
            "locationSystem": "BD09LL",
            "latitude": "120.785645",
            "longitude": "33.039635",
            "poiId": "2346"
          },
          "cpLink": {
              "webURL": "https://detailUrl",
              "deepLink": {},
              "quickApp": {}
          },
          "cabinet": "FCBOX",
          "cabinetName": "Hive Box locker",
          "cabinetLogo": {
            "small": {
              "url": "https://imageurl/small.jpg",
              "widthPixels": 80,
              "heightPixels": 80
            },
            "medium": {
              "url": "https://imageurl/medium.jpg",
              "widthPixels": 120,
              "heightPixels": 120
            },
            "large": {
              "url": "https://imageurl/large.jpg",
              "widthPixels": 256,
              "heightPixels": 256
            }
          },
          "cabinetLink":{
              "webURL": "https://detailUrl",
              "deepLink": {},
              "quickApp": {}
          }
        }
      ]
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Express delivery data. | Yes | LogisticsInfoRspItem[] | Maximum number of items: 16 |

**logistics-subscriptionInfo**

**Request**

Delivery information subscription request.

A request example is as follows for subscription by express tracking number:

```
{
  "slots": { 
    "operateType": {
      "name": "operateType",
      "slotType": "integer",
      "values": [
        {
          "real": "2"
        }
      ]
    },
    "trackingNoList": {
      "name": "trackingNoList",
      "slotType": "string",
      "values": [
        {
          "real": "{\"trackingNo\":\"1234567890\",\"vendor\":\"SF\"}"
        }
      ]
    }
  }
}
A request example is as follows for subscription by mobile number:
{
  "slots": {
    "operateType": {
      "name": "operateType",
      "slotType": "integer",
      "values": [
        {
          "real": "1"
        }
      ]
    },
    "phoneNoList": {
      "name": "phoneNoList",
      "slotType": "string",
      "values": [
        {
          "real": "{\"phoneNo\":\"13800001234\"}"
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| operateType | Delivery information subscription/unsubscription mode. The options are **1** (mobile number binding), **2** (express tracking number binding), **3** (mobile number unbinding), and **4** (express tracking number unbinding). | No | int | Enumerated values: **1, 2, 3,**and **4** |
| trackingNoList | List of express tracking numbers. | No | PackageTrackingIdentityItem[] | / |
| phoneNoList | 11-digit mobile numbers of users who want to subscribe to delivery information. | No | PhoneInfoItem[] | / |

**Response**

Delivery information subscription response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Express delivery data. | No | LogisticsSubscriptionInfoItem[] | Maximum number of items: 10 |

**Structure**

**LogisticsSubscriptionInfoItem**

Result of the delivery information subscription request.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| subscribePhoneList | Mobile number binding result. | No | PhoneSubscriptionInfoItem[] | Maximum number of items: 10 |
| subscribePackageList | Express tracking number binding result. | No | PackageSubscriptionInfoItem[] | Maximum number of items: 10 |

**PhoneSubscriptionInfoItem**

Result of the request for tracking delivery information by mobile number binding.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| subscribeState | Binding result. The options are **0** (failed) and **1** (successful). | No | int | Maximum number of items: 10. The enumerated values are **0** and **1**. |
| phoneNo | Mobile number to be bound. | No | string | / |

**PackageSubscriptionInfoItem**

Result of the request for tracking delivery information by express tracking number binding.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| subscribeState | Binding result. The options are **0** (failed) and **1** (successful). | No | int | Maximum number of items: 10. The enumerated values are **0** and **1**. |
| trackingNo | Express tracking number to be bound. | No | string | / |
| vendor | Express company. The options are as follows: AIR, ANE56, ANE66, ARAMEX, ASENDIA, BEST, BJCS, BLSYZ, BLYZ, BOYOL, CAE, CHENGBANG, CITYLINK, CNEX, CNPOSTGJ, COE, CRE, CREWL, CXCOD, CYEXP, DBKD, DBL, DFH, DHL, DHLDE, DHLEN, DISTRIBUTOR_13166902, DISTRIBUTOR_13323734, DJ56, ds1, DTW, EES, EMS, EMSGJ, EPOST, ESB, EWINSHINE, EYB, FAST, FEC, FEDEX, FEDEXCN, FEDEXUS, FGYZ, FJSFWLJTYXGS, GDEMS, GTO, GZFY, HKYZ, HLWL, HOAU, HQKY, HTKY, HUANGMAJIA, HZABC, JDKD, JDYWL, JGSD, JIAJIWL, JIAYI, JKYZ, KERRYEAS, KY, LB, LTS, MANCOWL, MBEX, MGSD, NEDA, OCS, ONTRAC, POST, POSTAE, POSTAL, POSTAM, POSTAR, POSTAT, POSTAU, POSTB, POSTBR, POSTBY, POSTCH, POSTCL, POSTEE, POSTES, POSTFI, POSTHR, POSTHU, POSTIN, POSTIT, POSTLB, POSTMD, POSTMK, POSTMT, POSTMU, POSTNO, POSTPK, POSTPT, POSTSA, POSTSI, POSTSK, POSTSRB, POSTTH, POSTTR, POSTUA, POSTZA, QDHEWL-001, QFKD, QRT, RBYZEMS, RFD, ROYALMAIL, RRS, RUSTON, SAD, SERPOST, SF, SHENGHUI, SHQ, SNWL, STO, SURE, SZKKE, SZML56, SZSA56, TMS56, TNT, TTKDEX, UAPEX, UC, UCS, UNIPS, UPS, USPS, WPH, XB, XFWL, XLOBO, YANWENBJ, YANWENGZ, YANWENINTE, YANWENSH, YANWENSZ, YANWENYW, YCGWL, YCKY, YCT, YCWL, YFEXPRESS, YTO, YTZG, YUD, YUNDA, ZJS, ZMKM, ZMKMKD, ZTO, ZTOGZ, ZTOSH, 100004795, 2639775697_301, and 4PX. | No | string(LogisticsVendor) | / |

**LogisticsInfoRspItem**

Express delivery data.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| total | Total number of delivery records that meet the search criteria. | No | int | / |
| packageInfoList | Delivery information list. | No | PackageInfoRspItem[] | / |

**PackageTrackingIdentityItem**

Express tracking information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| trackingNo | Express tracking number. | Yes | string | / |
| vendor | Express company. The options are as follows: AIR, ANE56, ANE66, ARAMEX, ASENDIA, BEST, BJCS, BLSYZ, BLYZ, BOYOL, CAE, CHENGBANG, CITYLINK, CNEX, CNPOSTGJ, COE, CRE, CREWL, CXCOD, CYEXP, DBKD, DBL, DFH, DHL, DHLDE, DHLEN, DISTRIBUTOR_13166902, DISTRIBUTOR_13323734, DJ56, ds1, DTW, EES, EMS, EMSGJ, EPOST, ESB, EWINSHINE, EYB, FAST, FEC, FEDEX, FEDEXCN, FEDEXUS, FGYZ, FJSFWLJTYXGS, GDEMS, GTO, GZFY, HKYZ, HLWL, HOAU, HQKY, HTKY, HUANGMAJIA, HZABC, JDKD, JDYWL, JGSD, JIAJIWL, JIAYI, JKYZ, KERRYEAS, KY, LB, LTS, MANCOWL, MBEX, MGSD, NEDA, OCS, ONTRAC, POST, POSTAE, POSTAL, POSTAM, POSTAR, POSTAT, POSTAU, POSTB, POSTBR, POSTBY, POSTCH, POSTCL, POSTEE, POSTES, POSTFI, POSTHR, POSTHU, POSTIN, POSTIT, POSTLB, POSTMD, POSTMK, POSTMT, POSTMU, POSTNO, POSTPK, POSTPT, POSTSA, POSTSI, POSTSK, POSTSRB, POSTTH, POSTTR, POSTUA, POSTZA, QDHEWL-001, QFKD, QRT, RBYZEMS, RFD, ROYALMAIL, RRS, RUSTON, SAD, SERPOST, SF, SHENGHUI, SHQ, SNWL, STO, SURE, SZKKE, SZML56, SZSA56, TMS56, TNT, TTKDEX, UAPEX, UC, UCS, UNIPS, UPS, USPS, WPH, XB, XFWL, XLOBO, YANWENBJ, YANWENGZ, YANWENINTE, YANWENSH, YANWENSZ, YANWENYW, YCGWL, YCKY, YCT, YCWL, YFEXPRESS, YTO, YTZG, YUD, YUNDA, ZJS, ZMKM, ZMKMKD, ZTO, ZTOGZ, ZTOSH, 100004795, 2639775697_301, and 4PX. | No | string(LogisticsVendor) | / |
| phoneNo | Mobile number of the recipient or sender corresponding to the express tracking number. This parameter must be used together with **trackingNo**. | No | string | Maximum length: 15 characters |

**PhoneInfoItem**

Mobile number.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| phoneNo | Mobile number. | Yes | string | Maximum length: 15 characters |
| encryptedPhoneNo | Encrypted mobile number. Encryption algorithm: AES-128-GCM Key: secret key of the ability released by the CP on HUAWEI Ability Gallery | No | string | / |

**InactivePhoneInfo**

Mobile number.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| phoneNo | Mobile number. | Yes | string | Maximum length: 15 characters |
| inactiveTotal | Number of undisplayed express deliveries corresponding to the mobile number. | No | int | / |
| lastUpdateTime | Latest time of express delivery corresponding to the mobile number. | No | DateTimeSecondFormatString | / |

**ExcludePackageStateItem**

Delivery status.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| state | Delivery status. The options are **CONSIGN** (to be collected), **ACCEPT** (collected), **TRANSPORT** (in transit), **DELIVERING** (in delivery), **AGENT**(delivered to locker), **FINISH** (signed), REJECT (rejected), **FAILED** (abnormal), and **RETURN** (returned). | Yes | string | Maximum length: 15 characters. The enumerated values are **CONSIGN**, **ACCEPT**, **TRANSPORT**, **DELIVERING**, **AGENT**, **FINISH**, **REJECT**, **FAILED**, and **RETURN**. |

**PackageInfoRspItem**

Delivery information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| trackingNo | Express tracking number. | Yes | string | Maximum length: 32 characters |
| encryptedPhoneNo | Encrypted recipient mobile number. Encryption algorithm: AES-128-GCM Key: secret key of the ability released by the CP on HUAWEI Ability Gallery | No | string | Maximum length: 15 characters |
| encryptedSenderPhoneNo | Encrypted sender mobile number. Encryption algorithm: AES-128-GCM Key: secret key of the ability released by the CP on HUAWEI Ability Gallery | No | string | / |
| phoneNo | Mobile number of the recipient. | No | string | Maximum length: 15 characters |
| vendor | Express company. The options are as follows: AIR, ANE56, ANE66, ARAMEX, ASENDIA, BEST, BJCS, BLSYZ, BLYZ, BOYOL, CAE, CHENGBANG, CITYLINK, CNEX, CNPOSTGJ, COE, CRE, CREWL, CXCOD, CYEXP, DBKD, DBL, DFH, DHL, DHLDE, DHLEN, DISTRIBUTOR_13166902, DISTRIBUTOR_13323734, DJ56, ds1, DTW, EES, EMS, EMSGJ, EPOST, ESB, EWINSHINE, EYB, FAST, FEC, FEDEX, FEDEXCN, FEDEXUS, FGYZ, FJSFWLJTYXGS, GDEMS, GTO, GZFY, HKYZ, HLWL, HOAU, HQKY, HTKY, HUANGMAJIA, HZABC, JDKD, JDYWL, JGSD, JIAJIWL, JIAYI, JKYZ, KERRYEAS, KY, LB, LTS, MANCOWL, MBEX, MGSD, NEDA, OCS, ONTRAC, POST, POSTAE, POSTAL, POSTAM, POSTAR, POSTAT, POSTAU, POSTB, POSTBR, POSTBY, POSTCH, POSTCL, POSTEE, POSTES, POSTFI, POSTHR, POSTHU, POSTIN, POSTIT, POSTLB, POSTMD, POSTMK, POSTMT, POSTMU, POSTNO, POSTPK, POSTPT, POSTSA, POSTSI, POSTSK, POSTSRB, POSTTH, POSTTR, POSTUA, POSTZA, QDHEWL-001, QFKD, QRT, RBYZEMS, RFD, ROYALMAIL, RRS, RUSTON, SAD, SERPOST, SF, SHENGHUI, SHQ, SNWL, STO, SURE, SZKKE, SZML56, SZSA56, TMS56, TNT, TTKDEX, UAPEX, UC, UCS, UNIPS, UPS, USPS, WPH, XB, XFWL, XLOBO, YANWENBJ, YANWENGZ, YANWENINTE, YANWENSH, YANWENSZ, YANWENYW, YCGWL, YCKY, YCT, YCWL, YFEXPRESS, YTO, YTZG, YUD, YUNDA, ZJS, ZMKM, ZMKMKD, ZTO, ZTOGZ, ZTOSH, 100004795, 2639775697_301, and 4PX. | Yes | string(LogisticsVendor) | / |
| vendorName | Express company name. | No | string | Maximum length: 20 characters |
| packageDescription | Delivery information description. | No | string | Maximum length: 256 characters |
| state | Delivery status. The options are **CONSIGN** (to be collected), **ACCEPT** (collected), **TRANSPORT** (in transit), **DELIVERING** (in delivery),**AGENT** (delivered to locker), **FINISH** (signed), **REJECT** (rejected), **FAILED** (abnormal), and **RETURN** (returned). | Yes | string | Maximum length: 15 characters. The enumerated values are **CONSIGN**, **ACCEPT**, **TRANSPORT**, **DELIVERING**, **AGENT**, **FINISH**, **REJECT**, **FAILED**, and **RETURN**. |
| operateDescription | Type of the operation in the latest message. | No | string | Maximum length: 50 characters |
| operateMessage | Details of the operation in the latest message. | No | string | Maximum length: 50 characters |
| operateName | Operator in the latest message. | No | string | Maximum length: 20 characters |
| operateTime | Local operation time in the latest message, in *yyyymmddhhmmss* format. | No | DateTimeSecondFormatString | / |
| trackingDetails | Detailed delivery information. | No | PackageTrackingDetailsInfoItem[] | Maximum number of items: 50 |
| additionalInfo | JSON string for additional delivery information. Currently, this parameter is left empty. You can add information, such as product information, based on the site requirements in the future. | No | PackageAdditionalInfo | / |
| getcode | Code for picking up a package from the locker. | No | string | Maximum length: 16 characters |
| address | Locker address. | No | string | Maximum length: 100 characters |
| onboxTime | Delivery time. | No | DateTimeSecondFormatString | / |
| cabinetLocation | Locker location. | No | Location | / |
| cpLink | Link to the page where the developer displays delivery information. | No | Interaction | / |
| cabinet | Pickup information provider. | No | string | Enumerated values: **CAINIAO**, **SF**, **JD**, **FCBOX**, **MOGE**, **STO**, **YTO**, **ZTO**, and **YUNDA** |
| cabinetName | Name of the pickup information provider. | No | string | Maximum length: 20 characters |
| cabinetLink | Link to the page for displaying information related to package pickup from a locker. | No | Interaction | / |
| multiLanguageInfo | Multi-language description of the current package. | No | LogisticsMultiLangugeInfo[] | / |

**LogisticsMultiLangugeInfo**

Multi-language package information.

| Parameter | Description | Mandatory/Optional (M/O) | Type | Value |
| --- | --- | --- | --- | --- |
| locale | Language information, for example, **zh_CN**. | M | string | / |
| vendorName | Express company name. | O | string | Maximum length: 20 |
| packageDescription | Delivery information. | O | string | Maximum length: 256 |
| operateDescription | Type of the operation in the latest message. | O | string | Maximum length: 50 |
| operateMessage | Details of the operation in the latest message. | O | string | Maximum length: 50 |
| operateName | Operator in the latest message. | O | string | Maximum length: 20 |
| trackingDetails | Detailed delivery information. | O | PackageTrackingDetailsInfoItem[] | Maximum number of items: 50 |
| address | Locker address. | O | string | Maximum length: 100 |
| cabinetName | Pickup information provider. | O | string | Maximum length: 20 |

**PackageTrackingDetailsInfoItem**

Express tracking details.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| time | Local time when data is generated, in *yyyyMMddHHmmss* format. | Yes | DateTimeSecondFormatString | / |
| context | Detailed data content. | Yes | string | Maximum length: 1024 characters |
| state | Delivery status. The options are**CONSIGN** (to be collected), **ACCEPT**(collected), **TRANSPORT** (in transit), **DELIVERING** (in delivery), **AGENT** (delivered to locker), **FINISH** (signed), **REJECT** (rejected), **FAILED**(abnormal), and **RETURN** (returned). | No | string | Maximum length: 15 characters. The enumerated values are **CONSIGN**, **ACCEPT**, **TRANSPORT**, **DELIVERING**, **AGENT**, **FINISH**, **REJECT**, **FAILED**, and **RETURN**. |

**PackageAdditionalInfo**

Additional information related to a package, such as product information, which can be supplemented later.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| orderInfo | Order and product information related to a package. | No | PackageOrderInfo[] | / |
| packageDyn | Original value-added service information related to a package. | No | string | / |

**PackageCommodityInfo**

Product information related to a package.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| productId | Product ID. | No | string | Maximum length: 50 characters |
| productName | Product name. | No | string | Maximum length: 50 characters |
| productImageUrl | Product image URL. | No | ImageInfo[] | / |
| productDetailLink | Link to product details. | No | Interaction | / |

**PackageOrderInfo**

Order information related to a package.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| merchant | Merchant information. | No | string | Maximum length: 20 characters. The enumerated values are **JD**, **TMALL**, and **VMALL**. |
| orderId | Order number. | No | string | Maximum length: 64 characters |
| orderLink | Link to an order. | No | Interaction | / |
| commodityInfo | Product information related to a package. | No | PackageCommodityInfo[] | / |

**LogisticsVendorInfoReq**

Express company query by express tracking number.

A request example is as follows:

```
{
  "slots": {
    "trackingNoList": {
      "name": "trackingNoList",
      "slotType": "string",
      "values": [
        {
          "real": "{\"trackingNo\":\"1234567890\"}"
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| trackingNoList | List of express tracking numbers. | No | string[] | Maximum number of items: 20 |

**LogisticsVendorInfo**

Mapping between the express tracking number and express company.

A response example is as follows:

```
{
  "logisticsVendorInfoList": [
  {
    "trackingNo": "1234567890",
    "vendor": "SF"
  }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| logisticsVendorInfoList | List of mappings between express tracking numbers and express companies. | No | LogisticsVendorInfoItem[] | Maximum number of items: 100 |

**LogisticsVendorInfoItem**

List of mappings between express tracking numbers and express companies.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| trackingNo | Express tracking number. | Yes | string | Maximum length: 32 characters |
| vendor | Express company. The options are as follows: AIR, ANE56, ANE66, ARAMEX, ASENDIA, BEST, BJCS, BLSYZ, BLYZ, BOYOL, CAE, CHENGBANG, CITYLINK, CNEX, CNPOSTGJ, COE, CRE, CREWL, CXCOD, CYEXP, DBKD, DBL, DFH, DHL, DHLDE, DHLEN, DISTRIBUTOR_13166902, DISTRIBUTOR_13323734, DJ56, ds1, DTW, EES, EMS, EMSGJ, EPOST, ESB, EWINSHINE, EYB, FAST, FEC, FEDEX, FEDEXCN, FEDEXUS, FGYZ, FJSFWLJTYXGS, GDEMS, GTO, GZFY, HKYZ, HLWL, HOAU, HQKY, HTKY, HUANGMAJIA, HZABC, JDKD, JDYWL, JGSD, JIAJIWL, JIAYI, JKYZ, KERRYEAS, KY, LB, LTS, MANCOWL, MBEX, MGSD, NEDA, OCS, ONTRAC, POST, POSTAE, POSTAL, POSTAM, POSTAR, POSTAT, POSTAU, POSTB, POSTBR, POSTBY, POSTCH, POSTCL, POSTEE, POSTES, POSTFI, POSTHR, POSTHU, POSTIN, POSTIT, POSTLB, POSTMD, POSTMK, POSTMT, POSTMU, POSTNO, POSTPK, POSTPT, POSTSA, POSTSI, POSTSK, POSTSRB, POSTTH, POSTTR, POSTUA, POSTZA, QDHEWL-001, QFKD, QRT, RBYZEMS, RFD, ROYALMAIL, RRS, RUSTON, SAD, SERPOST, SF, SHENGHUI, SHQ, SNWL, STO, SURE, SZKKE, SZML56, SZSA56, TMS56, TNT, TTKDEX, UAPEX, UC, UCS, UNIPS, UPS, USPS, WPH, XB, XFWL, XLOBO, YANWENBJ, YANWENGZ, YANWENINTE, YANWENSH, YANWENSZ, YANWENYW, YCGWL, YCKY, YCT, YCWL, YFEXPRESS, YTO, YTZG, YUD, YUNDA, ZJS, ZMKM, ZMKMKD, ZTO, ZTOGZ, ZTOSH, 100004795, 2639775697_301, and 4PX. | No | string(LogisticsVendor) | / |

**LogisticsVendor**

Express company. The options are as follows: AIR, ANE56, ANE66, ARAMEX, ASENDIA, BEST, BJCS, BLSYZ, BLYZ, BOYOL, CAE, CHENGBANG, CITYLINK, CNEX, CNPOSTGJ, COE, CRE, CREWL, CXCOD, CYEXP, DBKD, DBL, DFH, DHL, DHLDE, DHLEN, DISTRIBUTOR_13166902, DISTRIBUTOR_13323734, DJ56, ds1, DTW, EES, EMS, EMSGJ, EPOST, ESB, EWINSHINE, EYB, FAST, FEC, FEDEX, FEDEXCN, FEDEXUS, FGYZ, FJSFWLJTYXGS, GDEMS, GTO, GZFY, HKYZ, HLWL, HOAU, HQKY, HTKY, HUANGMAJIA, HZABC, JDKD, JDYWL, JGSD, JIAJIWL, JIAYI, JKYZ, KERRYEAS, KY, LB, LTS, MANCOWL, MBEX, MGSD, NEDA, OCS, ONTRAC, POST, POSTAE, POSTAL, POSTAM, POSTAR, POSTAT, POSTAU, POSTB, POSTBR, POSTBY, POSTCH, POSTCL, POSTEE, POSTES, POSTFI, POSTHR, POSTHU, POSTIN, POSTIT, POSTLB, POSTMD, POSTMK, POSTMT, POSTMU, POSTNO, POSTPK, POSTPT, POSTSA, POSTSI, POSTSK, POSTSRB, POSTTH, POSTTR, POSTUA, POSTZA, QDHEWL-001, QFKD, QRT, RBYZEMS, RFD, ROYALMAIL, RRS, RUSTON, SAD, SERPOST, SF, SHENGHUI, SHQ, SNWL, STO, SURE, SZKKE, SZML56, SZSA56, TMS56, TNT, TTKDEX, UAPEX, UC, UCS, UNIPS, UPS, USPS, WPH, XB, XFWL, XLOBO, YANWENBJ, YANWENGZ, YANWENINTE, YANWENSH, YANWENSZ, YANWENYW, YCGWL, YCKY, YCT, YCWL, YFEXPRESS, YTO, YTZG, YUD, YUNDA, ZJS, ZMKM, ZMKMKD, ZTO, ZTOGZ, ZTOSH, 100004795, 2639775697_301, and 4PX.

| Type | Value Range |
| --- | --- |
| string | Enumerated values: AIR, ANE56, ANE66, ARAMEX, ASENDIA, BEST, BJCS, BLSYZ, BLYZ, BOYOL, CAE, CHENGBANG, CITYLINK, CNEX, CNPOSTGJ, COE, CRE, CREWL, CXCOD, CYEXP, DBKD, DBL, DFH, DHL, DHLDE, DHLEN, DISTRIBUTOR_13166902, DISTRIBUTOR_13323734, DJ56, ds1, DTW, EES, EMS, EMSGJ, EPOST, ESB, EWINSHINE, EYB, FAST, FEC, FEDEX, FEDEXCN, FEDEXUS, FGYZ, FJSFWLJTYXGS, GDEMS, GTO, GZFY, HKYZ, HLWL, HOAU, HQKY, HTKY, HUANGMAJIA, HZABC, JDKD, JDYWL, JGSD, JIAJIWL, JIAYI, JKYZ, KERRYEAS, KY, LB, LTS, MANCOWL, MBEX, MGSD, NEDA, OCS, ONTRAC, POST, POSTAE, POSTAL, POSTAM, POSTAR, POSTAT, POSTAU, POSTB, POSTBR, POSTBY, POSTCH, POSTCL, POSTEE, POSTES, POSTFI, POSTHR, POSTHU, POSTIN, POSTIT, POSTLB, POSTMD, POSTMK, POSTMT, POSTMU, POSTNO, POSTPK, POSTPT, POSTSA, POSTSI, POSTSK, POSTSRB, POSTTH, POSTTR, POSTUA, POSTZA, QDHEWL-001, QFKD, QRT, RBYZEMS, RFD, ROYALMAIL, RRS, RUSTON, SAD, SERPOST, SF, SHENGHUI, SHQ, SNWL, STO, SURE, SZKKE, SZML56, SZSA56, TMS56, TNT, TTKDEX, UAPEX, UC, UCS, UNIPS, UPS, USPS, WPH, XB, XFWL, XLOBO, YANWENBJ, YANWENGZ, YANWENINTE, YANWENSH, YANWENSZ, YANWENYW, YCGWL, YCKY, YCT, YCWL, YFEXPRESS, YTO, YTZG, YUD, YUNDA, ZJS, ZMKM, ZMKMKD, ZTO, ZTOGZ, ZTOSH, 100004795, 2639775697_301, and 4PX |
