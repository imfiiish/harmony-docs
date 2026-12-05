---
title: "Ability Category Schema Definition-Recipes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/recipes-0000001262545516
fileName: recipes-0000001262545516
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Recipes

#### **recipe-recipeInfo**

Application scope: HiSearch and HiVoice

**Request**

Recipe search request.

A request example is as follows:

```
    {
        "slots": {
          "image": {
            "name": "image",
            "slotType": "string",
            "values": [
              {"real":"Base64 code of the image"}
            ]
          },
          "title": {
            "name": "title",
            "slotType": "string",
            "values": [
              {"real":"Braised meat in soy sauce"}
            ]
          },
          "order": {
            "name": "order",
            "slotType": "string",
            "values": [
              {"real":"1"}
            ]
          },
          "keyword": {
            "name": "keyword",
            "slotType": "string",
            "values": [
              {"real":"Sichuan cuisine"}
            ]
          },
          "ingredient": {
            "name": "ingredient",
            "slotType": "string",
            "values": [
              {"real":"Lamb: 500 g"}
            ]
          },
          "queried": {
            "name": "queried",
            "slotType": "string",
            "values": [
              {"real":"steps"}
            ]
          },
          "queryStep": {
            "name": "queryStep",
            "slotType": "string",
            "values": [
              {"real":"3"}
            ]
          },
          "id": {
            "name": "id",
            "slotType": "string",
            "values": [
              {"real":"aa4bfbccf36a5459836db0e6e2c39d36"}
            ]
          }
        }
      }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| image | Image of a dish. | No | string | Maximum length: 10240 characters |
| title | Recipe or ingredient name, for example, **Braised meat in soy sauce or Shrimps**. | No | string | Maximum length: 32 characters |
| order | Ranking. The options are**1** (hottest) and **2** (latest). | No | string | Maximum length: 2 characters |
| keyword | Function or tag of a cuisine or dish, for example, **Sichuan cuisine or Warming dish for Autumn.** | No | string | Maximum length: 64 characters |
| ingredient | Ingredient name. | No | string | Maximum length: 64 characters |
| queried | Item to be queried, for example, **dishName**,**ingredients**, or **steps**. | No | string | Maximum length: 32 characters. The enumerated values are **dishName**, **ingredients**, and **steps**. |
| queryStep | Step to be queried, for example, **1**, **2**, **20**, or **lastStep**. | No | string | Maximum length: 32 characters |
| id | Recipe entry ID, on which multiple rounds of interactions are based. (The ID identifies the same recipe in multiple rounds of interactions.) | No | string | Maximum length: 32 characters |

**Response**

Recipe search response.

A response example is as follows:

```
  {
    "items": [
      {
        "id": "741e208ccb61d3b6e0e97f3755a5d774",
        "title": Braised lamb with soy sauce",
        "author": "Zhang San",
        "brief": "",
        "ingredient": "Lamb and potatoes",
        "accessory": "Head garlic, yellow onion, vinegar, bay leaves, and oliver oil",
        "steps": "1. In a hot pot, put 2 teaspoons of oil (olive oil) and sauté the sliced onion and minced garlic. 2. Add the lamb meat, add 2 cups of water, soy sauce, vinegar, peppercorn and bay leaves, cover and simmer until the meat become tender. 3. Add the potatoes and braise them for 20 minutes. 4. Add salt and pepper to taste.",
        "stepsWithImg": [
          {
            "content": "In a hot pot, put 2 teaspoons of oil (olive oil) and sauté the sliced onion and minced garlic.",
            "image": {
              "small": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 72,
                "heightPixels": 72
              },
              "medium": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 172,
                "heightPixels": 172
              },
              "large": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 280,
                "heightPixels": 280
              }
            },
            "position": 1
          },
          {
            "content": "Add the lamb meat, add 2 cups of water, soy sauce, vinegar, peppercorn and bay leaves, cover and simmer until the meat become tender.",
            "image": {
              "small": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 72,
                "heightPixels": 72
              },
              "medium": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 172,
                "heightPixels": 172
              },
              "large": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 280,
                "heightPixels": 280
              }
            },
            "position": 2
          },
          {
            "content": "Add the potatoes and braise them for 20 minutes.",
            "image": {
              "small": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 72,
                "heightPixels": 72
              },
              "medium": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 172,
                "heightPixels": 172
              },
              "large": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 280,
                "heightPixels": 280
              }
            },
            "position": 3
          },
          {
            "content": "Add salt and pepper to taste.",
            "image": {
              "small": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 72,
                "heightPixels": 72
              },
              "medium": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 172,
                "heightPixels": 172
              },
              "large": {
                "url": "https://hag.huawei.com/1.jpg",
                "widthPixels": 280,
                "heightPixels": 280
              }
            },
            "position": 12
          }
        ],
        "tag": "Dinner",
        "textLiveLink": {
          "webURL": "",
          "deepLink": {
            "url": "demo://food/action?param1=xxx¶m2=yyy",
            "appName": "demo",
            "appPackage": "com.demo.food",
            "minVersion": "",
            "minAndroidAPILevel": "23"
          },
          "quickApp": {
            "url": "hap://app/com.huawei.hag/demo/food",
            "minPlatformVersion": "",
            "minVersion": ""
          }
        },
        "videoLiveLink": {
          "webURL": "",
          "deepLink": {
            "url": "demo://food/action?param1=xxx¶m2=yyy",
            "appName": "demo",
            "appPackage": "com.demo.food",
            "minVersion": "",
            "minAndroidAPILevel": "23"
          },
          "quickApp": {
            "url": "hap://app/com.huawei.hag/demo/food",
            "minPlatformVersion": "",
            "minVersion": ""
          }
        },
        "image": {
          "small": {
            "url": "https://hag.huawei.com/1.jpg",
            "widthPixels": 72,
            "heightPixels": 72
          },
          "medium": {
            "url": "https://hag.huawei.com/1.jpg",
            "widthPixels": 172,
            "heightPixels": 172
          },
          "large": {
            "url": "https://hag.huawei.com/1.jpg",
            "widthPixels": 280,
            "heightPixels": 280
          }
        },
        "status": "",
        "cookMethod": "",
        "cookTime": "30–45 minutes",
        "cookTimes": 9045,
        "difficulty": "Simple",
        "similarity": 0.98,
        "colltectionTimes": 3305,
        "browseTimes": 10955
      }
    ]
  }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Recipe information. | Yes | RecipeInfoItem[] | Maximum number of items: 16 |

**Structure**

**RecipeInfoItem**

Recipe entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Recipe entry ID, on which multiple rounds of interactions are based. | Yes | string | Maximum length: 32 characters |
| title | Recipe name, for example, **Braised meat in soy sauce**. | Yes | string | Maximum length: 32 characters |
| author | Recipe author. | No | string | Maximum length: 32 characters |
| brief | Brief recipe introduction. | No | string | Maximum length: 256 characters |
| ingredient | Ingredients list. | Yes | string[] | Maximum number of items: 50; maximum length of each item: 64 characters |
| accessory | Supplementary ingredients list. | Yes | string[] | Maximum number of items: 50; maximum length of each item: 64 characters |
| steps | Recipe steps. | Yes | string | Maximum length: 1024 characters |
| stepsWithImg | Step details. | Yes | RecipeInfoItemStep[] | Maximum number of items: 50 |
| tag | Tag, for example, **Dinner**. | No | string | Maximum length: 128 characters |
| textLiveLink | Text live streaming URL. | No | Interaction | / |
| videoLiveLink | Video live streaming URL. | No | Interaction | / |
| image | Recipe image. | Yes | ImageInfo[] | Maximum number of items: 256 |
| status | Recipe status. | No | string | Maximum length: 64 characters |
| cookMethod | Cooking method. | No | string | Maximum length: 128 characters |
| cookTime | Cooking time, for example, **10–30 minutes**. | No | string | Maximum length: 64 characters |
| cookTimes | Number of cooking times. | No | long | / |
| difficulty | Difficulty, for example, **Simple**. | No | string | Maximum length: 64 characters |
| similarity | Similarity, for example, **0.98**. | No | number | / |
| collectionTimes | Number of people who have added the recipe to their favorites. | No | long | / |
| browseTimes | Number of times the recipe has been viewed. | No | long | / |

**RecipeInfoItemStep**

Recipe step information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| position | Step number, for example, **1**, **2**, or **3**. | Yes | long | / |
| content | Step content. | Yes | string | Maximum length: 512 characters |
| image | Recipe image URL. | Yes | ImageInfo | / |
