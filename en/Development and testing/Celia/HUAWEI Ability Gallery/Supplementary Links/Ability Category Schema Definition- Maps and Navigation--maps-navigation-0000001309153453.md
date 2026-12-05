---
title: "Ability Category Schema Definition- Maps and Navigation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/maps-navigation-0000001309153453
fileName: maps-navigation-0000001309153453
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition- Maps and Navigation

#### **1. Maps and Navigation**

**Maps and Navigation**

#### **1.1 restriction-restrictionInfo**

Application scope: HUAWEI Assistant, HiSearch, and HiVoice

**Request**

A city traffic restriction search request must carry the original statement from the user.

A request example is as follows:

```
{
  "slots": {
    "beginDate": {
      "name": "beginDate",
      "slotType": "string",
      "values": [
        {"real":"2019-01-07"}
      ]
    },
    "endDate": {
      "name": "endDate",
      "slotType": "string",
      "values": [
        {"real":"2019-01-08"}
      ]
    },
    "city": {
      "name": "city",
      "slotType": "string",
      "values": [
        {"real":"Beijing"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| beginDate | Start time. | No | DateFormatString | / |
| endDate | End time. | No | DateFormatString | / |
| city | City, for example, Beijing. | No | string | Maximum length: 32 characters |

**Response**

The response contains the restricted license plate end numbers for each day in a specified period.

A response example is as follows:

```
{
    "items": [
        {
            "city": "Beijing",
            "active": {
                "date": "2019-01-07",
                "number": "1 and 2",
                "restrictTime": "9:00-18:00",
                "restrictPlace": "3rd Northern Ring Road",
                "restrictRule": "9:00-18:00 traffic restriction for North 3rd Ring",
                "remark": "",
                "punishment": "",
                "day": "MON"
            },
            "items": [
                {
                    "date": "2019-01-07",
                    "number": "1 and 2",
                    "restrictTime": "9:00-18:00",
                    "restrictPlace": "3rd Northern Ring Road",
                    "restrictRule": "9:00-18:00 traffic restriction for 3rd Northern Ring Road",
                    "remark": "",
                    "punishment": "",
                    "day": "MON"
                },
                {
                    "date": "2019-01-08",
                    "number": "1 and 2",
                    "restrictTime": "9:00-18:00",
                    "restrictPlace": "North 3rd Ring",
                    "restrictRule": "9:00-18:00 traffic restriction for North 3rd Ring",
                    "remark": "",
                    "punishment": "",
                    "day": "TUE"
                }
            ]
        }
    ],
    "shortAnswer": "Today's restricted license plate end numbers for 3rd Northern Ring Road are 1 and 2."
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | Yes | RestrictionInfoMainItem[] | / |
| shortAnswer | Announcement. | No | string | Maximum length: 512 characters |

**poi-poiSearchInfo**

**Request**

Local area information search request.

A request example is as follows:

```
{
  "slots": {
    "keyword": {
    "name": "keyword",
    "slotType": "string",
    "values": [
      {
        "real": "Filling station"
      }
     ]
   },
  "location": {
    "name": "location",
    "slotType": "string",
    "values": [
      {
        "real": "{\"locationSystem\":\"BD09LL\",\"latitude\":\"39.915\",\"longitude\":\"116.404\"}"
      }
     ]
   },
  "radius": {
    "name": "radius",
    "slotType": "string",
    "values": [
      {
        "real": "2000"
      }
     ]
   }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| keyword | Search keyword (for example, Filling station, Metro station, or a specific category name for identifying the search location). | Yes | string | Maximum length: 64 characters |
| city | Area name, for example, Nanjing. | No | string | Maximum length: 64 characters |
| location | Longitude and latitude of a device used to identify the search location. | Yes | Location | / |
| radius | Search radius in meters. The default value is 1000. | No | string | Maximum length: 16 characters |

**Response**

Local area information search response.

A response example is as follows:

```
{
  "items": [
   {
    "displayName": "Sinopec (Xuanwumen filling station)",
    "distance":1894,
    "poiLocation": {
      "locationSystem": "BD09LL",
      "latitude": "39.905898",
      "longitude": "116.385224"
    },
    "address": "No. 16 Xuanwumen Road East, Xicheng District, Beijing",
    "telephone": "(010)63021072",
    "detailInfo": {
      "price": "147.5",
      "shopHours": "11:00-14:00,17:00-21:00",                
      "overallRating": "4.0",
      "tasteRating": "0",
      "serviceRating": "0",
      "environmentRating": "0",
      "facilityRating": "0",
      "hygieneRating ": "0",
      "technologyRating ": "0",
      "detailUrl": {
          "webURL": "https://detailUrl",
          "deepLink": {},
          "quickApp": {}
      },
      "contentTag": "There is a convenience store at this location."
    }
   }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | Yes | PoiSearchInfoItem[] | Maximum number of items: 15 |

**trafficCondition-trafficConditionInfo**

**Request**

Location service request (traffic status query).

A request example is as follows (for querying the traffic status of the road by specified road name):

```
{
  "slots": {
    "queryType": {
      "name": "queryType",
      "slotType": "integer",
      "values": [
        {
          "real": 0
        }
      ]
    },
    "location": {
      "name": "location",
      "slotType": "string",
      "values": [
        {
          "real": "{\"locationSystem\":\"BD09LL\",\"latitude\":\"39.915\",\"longitude\":\"116.404\"}"
        }
      ]
    },
    "roadName": {
      "name": "roadName",
      "slotType": "string",
      "values": [
        {
          "real": "Software Avenue"
        }
      ]
    },
    "city": {
      "name": "city",
      "slotType": "string",
      "values": [
        {
          "real": "Nanjing"
        }
      ]
    }
  }
}
{
  "slots": {
    "queryType": {
      "name": "queryType",
      "slotType": "integer",
      "values": [
        {
          "real": 1
        }
      ]
    },
    "location": {
      "name": "location",
      "slotType": "string",
      "values": [
        {
          "real": "{\"locationSystem\":\"BD09LL\",\"latitude\":\"39.915\",\"longitude\":\"116.404\"}"
        }
      ]
    },
    "radius": {
      "name": "radius",
      "slotType": "integer",
      "values": [
        {
          "real": 200
        }
      ]
    },
    "roadGrade": {
      "name": "roadGrade",
      "slotType": "integer",
      "values": [
        {
          "real": 0
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| queryType | Query type. The options are 0 (traffic status query of the road by specified road name) and 1 (traffic status query within the area by specified location name). | No | / | / |
| location | Longitude and latitude of a device used to identify the search location. If city is not set, the city corresponding to the location specified by this parameter is used. | No | Location | / |
| roadName | Name of the road whose traffic status is to be queried. | Yes | string | Maximum length: 32 characters |
| city | City where this road is located. | No | string | Maximum length: 32 characters |
| radius | Radius of the range to be queried, in meters. | No | int | / |
| roadGrade | Road type. The options are 0 (all driving roads), 1 (expressway), 2 (ring road and highway), 3 (arterial road), 4 (sub-arterial road), and 5 (branch road). If the request does not contain this parameter, the default value 0 is used. | No | int | Enumerated values: 1, 2, 3, 4, 5, and 6 |

**Response**

Location service response (traffic status query).

A response example is as follows (for querying the traffic status of the road by specified road name):

```
{
  "trafficDescription": "Software Avenue: The traffic is not heavy from east to west, and light from west to east. There is congestion near the traffic circle on Software Avenue from east to west.",
  "evaluation": {
    "status": 1,
    "description": "The traffic is not heavy from east to west and light from west to east."
  },
  "trafficDetails": [
    {
      "roadName": "Software Avenue",
      "congestionInfo": [
        {
          "description": "Near the traffic circle on Software Avenue from east to west",
          "status": 3,
          "speed": 13.45,
          "distance": 700,
          "trend": "Heavier"
        }
      ]
    }
  ]
}
```

A response example is as follows (for querying the traffic status within the area by specified location name):

```
{
  "trafficDescription": "Traffic is congested in this area.  "evaluation": {
    "status": 3,
    "description": "Congested"
  },
  "trafficDetails": [
    {
      "roadName": "Shangdi 4th Street"
    },
    {
      "roadName": "Beijing-Baotou Expressway",
      "congestionInfo": [
        {
          "distance": 1870,
          "speed": 8.45,
          "status": 3,
          "trend": "Roughly the same",
          "description": "From No. 5 Kaituo Road to the Beijing-Urumqi Expressway from north to south"
        }
      ]
    },
    {
      "roadName": "The Shangdi Overpass on the Beijing-Urumqi Expressway",
      "congestionInfo": [
        {
          "distance": 1610,
          "speed": 7.79,
          "status": 3,
          "trend": "Roughly the same",
          "description": "The Shangdi Overpass on the Beijing-Urumqi Expressway from north to south"
        }
      ]
    },
    {
      "roadName": "Beijing-Urumqi Expressway",
      "congestionInfo": [
        {
          "distance": 1870,
          "speed": 8.45,
          "status": 3,
          "trend": "Roughly the same",
          "description": "From the Beijing-Baotou Expressway to Otong Baian Company from north to south"
        }
      ]
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| trafficDescription | Traffic status description, for example, Software Avenue: There is slow-moving two-way traffic near the traffic circle of Software Avenue. | No | string | Maximum length: 10240 characters |
| evaluation | Evaluation of the road traffic status. | No | TrafficEvaluation | / |
| trafficDetails | Traffic status details. | No | TrafficDetail[] | / |
| link | Link to a page provided by the developer. | No | Interaction | / |

**geocoder-geocoderInfo**

**Request**

Location service request (reverse geocoding).

A request example is as follows:

```
{
  "slots": {
  "location": {
    "name": "location",
    "slotType": "string",
    "values": [
      {
        "real": "{\"locationSystem\":\"BD09LL\",\"latitude\":\"39.915\",\"longitude\":\"116.404\"}"
      }
     ]
   },
  "radius": {
    "name": "radius",
    "slotType": "string",
    "values": [
      {
        "real": "2000"
      }
     ]
   }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| location | Longitude and latitude of a device used to identify the search location. | Yes | Location | / |
| radius | Search radius in meters. The default value is 1000. | No | string | Maximum length: 16 characters |

**Response**

Location service response.

A response example is as follows:

```
{
  "poiLocation": {
      "locationSystem": "BD09LL",
      "latitude": "39.905898",
      "longitude": "116.385224"
  },
  "formattedAddress": "No. A10, Zhonghua Road, Dongcheng District, Beijing",
  "business": "Tian'anmen,Qianmen,Gate of Peace",
  "addressDetailInfo": {
    "country": "China",
    "countryCode": 0,
    "province": "Beijing",
    "city": "Beijing",
    "district": "Dongcheng District",
    "town": "",
    "adcode": "110101",
    "street": "Zhonghua Road",
    "streetNumber": "No. A10"
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| poiLocation | Coordinates of a geographical location. | Yes | Location | / |
| formattedAddress | Structured address, for example, No. A10, Zhonghua Road, Dongcheng District, Beijing. | Yes | string | Maximum length: 256 characters |
| business | Information about the business area at the coordinates, for example, Baijiahu,Jingfeng. | No | string | Maximum length: 256 characters |
| addressDetailInfo | Detailed address information. | No | AddressDetailInfoItem | / |

**Structure**

**RestrictionInfoMainItem**

Information about the restricted license plate end numbers for a single day.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| city | City, for example, Beijing. | Yes | string | Maximum length: 16 characters |
| active | Specific single day. | Yes | RestrictionInfoItem | / |
| items | / | Yes | RestrictionInfoItem[] | / |

**RestrictionInfoItem**

Information about the restricted license plate end numbers for a single day.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| date | Date | No | DateFormatString | / |
| number | Restricted license plate end number, for example, 3 and 7, Odd numbers, and Even numbers. | Yes | string | Maximum length: 16 characters |
| restrictTime | Duration of traffic restriction in *HH*:*mm*-*HH*:*mm* format, for example, 9:00-18:00. | No | string | Maximum length: 256 characters |
| restrictPlace | Restricted area, for example, 3rd Northern Ring Road. | No | string | Maximum length: 256 characters |
| restrictRule | Restriction rule, containing the information specified by restrictTime and restrictPlace. | No | string | Maximum length: 256 characters |
| remark | Remarks. | No | string | Maximum length: 256 characters |
| punishment | Penalty information. | No | string | Maximum length: 128 characters |
| day | Day of a week, for example, MON. | No | string | Maximum length: 16 characters |

**PoiSearchInfoItem**

Local area information search result.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| displayName | Brief address, for example, Sinopec (Xuanwumen filling station). | Yes | string | Maximum length: 32 characters |
| distance | Linear distance between this address and the device coordinates in meters, for example, 810. | Yes | number | / |
| poiLocation | Coordinates of a geographical location. | Yes | Location | / |
| address | Detailed address, for example, Floor 4, Tongfu Building, No. 501, South Zhongshan Road, Qinhuai District. | Yes | string | Maximum length: 256 characters |
| telephone | Phone number, for example, (010)63021072. | No | string | Maximum length: 32 characters |
| detailInfo | Local area information search result details. | No | PoiDetailInfo | / |
| link | Link to start navigation. | No | Interaction | / |

**PoiDetailInfo**

Local area information search result details.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| price | Price provided by a merchant, for example, 120. | No | string | Maximum length: 32 characters |
| shopHours | Business hours, for example, 11:00-14:00,17:00-21:00. | No | string | Maximum length: 256 characters |
| overallRating | Overall rating, for example, 4.8. | No | string | Maximum length: 32 characters |
| tasteRating | Taste rating. | No | string | Maximum length: 32 characters |
| serviceRating | Service rating. | No | string | Maximum length: 32 characters |
| environmentRating | Environment rating. | No | string | Maximum length: 32 characters |
| facilityRating | Facility rating (out of five stars) | No | string | Maximum length: 32 characters |
| hygieneRating | Hygiene rating. | No | string | Maximum length: 32 characters |
| technologyRating | Technical rating. | No | string | Maximum length: 32 characters |
| detailUrl | / | No | Interaction | / |
| contentTag | Tag information, for example, Convenient transportation and comfortable environment. | No | string | Maximum length: 256 characters |

**AddressDetailInfoItem**

Address details for location information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| country | Country. | No | string | Maximum length: 32 characters |
| province | Province. | No | string | Maximum length: 32 characters |
| city | City. | No | string | Maximum length: 32 characters |
| district | District/County. | No | string | Maximum length: 32 characters |
| town | Town. | No | string | Maximum length: 32 characters |
| street | Street. | No | string | Maximum length: 32 characters |
| streetNumber | Street number. | No | string | Maximum length: 32 characters |
| countryCode | Country code. | No | string | Maximum length: 32 characters |
| adcode | Administrative division code. | No | string | Maximum length: 32 characters |

**TrafficEvaluation**

Evaluation of the road traffic status.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| status | Overall road congestion evaluation. The options are 0 (unknown traffic status), 1 (light), 2 (slow-moving traffic), 3 (congestion), and 4 (severe congestion). | No | int | Enumerated values: 0, 1, 2, 3, and 4 |
| description | Evaluation of the road traffic status. | No | string | Maximum length: 10240 characters |

**TrafficDetail**

Road traffic status details.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| roadName | Road name. | No | string | Maximum length: 32 characters |
| congestionInfo | Details about a congested section of road. | No | CongestionInfo[] | / |

**CongestionInfo**

Road congestion details.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| description | Description of congested section of road. | No | string | Maximum length: 10240 characters |
| status | Road section congestion evaluation. The options are 0 (unknown traffic status), 1 (light), 2 (slow-moving traffic), 3 (congestion), and 4 (severe congestion). | No | int | Enumerated values: 0, 1, 2, 3, and 4 |
| speed | Average traffic speed. | No | number | Maximum value: 120 |
| distance | Distance from congestion. | No | int | / |
| trend | Congestion trend. | No | string | Maximum length: 10240 characters |
