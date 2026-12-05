---
title: "Ability Category Schema Definition-Question Bank"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/question-bank-0000001313332629
fileName: question-bank-0000001313332629
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Question Bank

#### **Question Bank**

**questionBank-scanImage**

**Request**

Request of searching for questions using image scanning.

A request example is as follows:

```
{
  "slots": {
    "image": {
      "name": "image",
      "slotType": "string",
      "values": [
        {
          "real": "imageBase64String"
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| image | Base64 string of the image scanned by a user. | No | string | / |

**Response**

Response of searching for questions using image scanning.

A response example is as follows:

```
{
  "items": [
    {
      "content": "Question content",
      "image": {},
      "minPrice": 7.89,
      "maxPrice": 28.89,
      "priceUnix": "CNY",
      "storeId":"66666",
      "storeName":"JD",
      "detailUrl":"",
      "similarity":0.89,
      "box":"233,205,826,725"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | No | ScanImageQuestionItem[] | Maximum number of items: 20 |

**Structure**

**ScanImageQuestionItem**

Search result data.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| question | Definition of a question. | No | QuestionAnswer | / |
| answer | Definition of an answer. | No | QuestionAnswer | / |
| point | Knowledge points corresponding to a question. | No | PointInfo[] | / |
| grade | Grade. | No | string | Maximum length: 32 characters |
| course | Subject. | No | string | Maximum length: 64 characters |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* (respectively corresponding to the left, top, right, and bottom coordinates) format. | No | string | Maximum length: 64 characters |
| detailUrl | URL of the result details page. | No | Interaction | / |

**PointInfo**

Knowledge point information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| keyPoint | Key knowledge point. | No | KeyPoint | / |
| subjectAnalysis | Analysis. | No | string | Maximum length: 1024 characters |

**KeyPoint**

Key knowledge point information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| name | Name of a key knowledge point. | No | string | Maximum length: 64 characters |
| content | Content of a key knowledge point. | No | string | Maximum length: 1024 characters |

**QuestionAnswer**

Question and answer definition.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| content | Question content. | No | string | Maximum length: 1024 characters |
| image | Single image information. | No | Image | / |
