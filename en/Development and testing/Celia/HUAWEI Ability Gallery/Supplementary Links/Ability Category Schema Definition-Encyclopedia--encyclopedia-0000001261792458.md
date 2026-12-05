---
title: "Ability Category Schema Definition-Encyclopedia"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/encyclopedia-0000001261792458
fileName: encyclopedia-0000001261792458
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Encyclopedia

#### **Encyclopedia**

Encyclopedia

#### **encyclopedia-automobileInfo**

Application scope: HiVision, HiVoice, and HiSearch

**Request**

Car encyclopedia query request.

A request example is as follows:

```
{
  "slots": {
    "image": {
      "name": "image",
      "slotType": "string",
      "values": [
        {"real":"c2Rmb2lqZW9qdm9ham9kc3Z1amFkb3ZqYWx2ajlwMDIzb2tkc25idjkwMjNvYm5kYXM4YnYzNDBudmFzZGxrYmE5MDRqIGZvYW5iYTl3Z2owYmFzbm1iM3c="}
      ]
    },
    "name": {
      "name": "brand",
      "slotType": "string",
      "values": [
        {"real":"BENZ"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| image | Image of a car. | No | string | Maximum length: 10240 characters |
| name | Car brand, for example, BMW. | No | string | Maximum length: 32 characters |

**Response**

Car encyclopedia query response. A response example is as follows:

```
{
  "items": [
    {
      "id": "1",
      "brand": "BENZ",
      "series": "E Series",
      "price": "450000",
      "factory": "XXXX",
      "model": "E300",
      "image": {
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
       "link": {
         "webURL": "https://detailUrl",
         "deepLink": {},
         "quickApp": {}
       },
      "similarity": 0.98,
      "box":"233,205,826,725"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Car information. | Yes | EncyclopediaAutomobileInfoItem[] | Maximum number of items: 16 |

#### **encyclopedia-celebrityInfo**

Application scope: HiVision, HiVoice, and HiSearch

**Request**

Celebrity encyclopedia query request.

A request example is as follows:

```
{
  "slots": {
    "image": {
      "name": "image",
      "slotType": "string",
      "values": [
        {"real":"c2Rmb2lqZW9qdm9ham9kc3Z1amFkb3ZqYWx2ajlwMDIzb2tkc25idjkwMjNvYm5kYXM4YnYzNDBudmFzZGxrYmE5MDRqIGZvYW5iYTl3Z2owYmFzbm1iM3c="}
      ]
    },
    "name": {
      "name": "name",
      "slotType": "string",
      "values": [
        {"real":"Zu Chongzhi"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| image | Image of a celebrity. | No | string | Maximum length: 10240 characters |
| name | Celebrity's name. | No | string | Maximum length: 32 characters |

**Response**

Celebrity encyclopedia query response. A response example is as follows:

```
{
  "items": [
    {
      "id": "v119026",
      "name": "Zu Chongzhi",
      "alias": "Math genius: Zu Chongzhi",
      "profession": "Mathematician",
      "brief": "Zu Chongzhi (429–500)",
      "image": {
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
       "link": {
         "webURL": "https://detailUrl",
         "deepLink": {},
         "quickApp": {}
       }, 
      "weiboId": "",
      "similarity": 0.98,
      "box":"233,205,826,725"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Celebrity information. | Yes | EncyclopediaCelebrityInfoItem[] | Maximum number of items: 16 |

#### **encyclopedia-plantInfo**

Application scope: HiVoice and HiSearch

**Request**

Plant encyclopedia query request.

A request example is as follows:

```
{
  "slots": {
    "image": {
      "name": "image",
      "slotType": "string",
      "values": [
        {"real":"c2Rmb2lqZW9qdm9ham9kc3Z1amFkb3ZqYWx2ajlwMDIzb2tkc25idjkwMjNvYm5kYXM4YnYzNDBudmFzZGxrYmE5MDRqIGZvYW5iYTl3Z2owYmFzbm1iM3c="}
      ]
    },
    "name": {
      "name": "name",
      "slotType": "string",
      "values": [
        {"real":"Sunflower"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| image | Image of a plant. | No | string | Maximum length: 10240 characters |
| name | Plant name, for example, Sunflower. | No | string | Maximum length: 32 characters |

**Response**

Plant encyclopedia query response. A response example is as follows:

```
{
  "items": [
    {
      "id": "v25618",
      "name": "Sunflower",
      "alias": "Turnsole",
      "family": "Equisetum subdivision, rose subclass, the composite family",
      "genus": "Sunflower genus",
      "brief": "Sunflower (HelianthusannuusL. in Latin)",
      "image": {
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
       "link": {
         "webURL": "https://detailUrl",
         "deepLink": {},
         "quickApp": {}
       },  
      "similarity": 0.98,
      "flowerLanguage":"Silent love, affection, and loyalty",
      "box":"233,205,826,725"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Plant information. | Yes | EncyclopediaPlantInfoItem[] | Maximum number of items: 16 |

#### **encyclopedia-animalInfo**

**Request**

Animal encyclopedia query request.

A request example is as follows:

```
{
  "slots": {
    "image": {
      "name": "image",
      "slotType": "string",
      "values": [
        {"real":"c2Rmb2lqZW9qdm9ham9kc3Z1amFkb3ZqYWx2ajlwMDIzb2tkc25idjkwMjNvYm5kYXM4YnYzNDBudmFzZGxrYmE5MDRqIGZvYW5iYTl3Z2owYmFzbm1iM3c="}
      ]
    },
    "name": {
      "name": "name",
      "slotType": "string",
      "values": [
        {"real":"Husky"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| image | Image of an animal. | No | string | Maximum length: 10240 characters |
| name | Animal name, for example, Husky. | No | string | Maximum length: 32 characters |

**Response**

Animal encyclopedia query response. A response example is as follows:

```
{
  "items": [
    {
      "id": "64835076",
      "name": "Siberian husky",
      "alias": "Husky"
      "genus": "Mammalia, Carnivora, Canidae",
      "brief": "Siberian husky (Сибирский хаски in Russia); common alias: husky; nickname: huskie",
      "image": {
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
       "link": {
         "webURL": "https://detailUrl",
         "deepLink": {},
         "quickApp": {}
       }, 
      "similarity": 0.98,
      "box":"233,205,826,725"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Animal information. | Yes | EncyclopediaAnimalInfoItem[] | Maximum number of items: 16 |

#### **encyclopedia-artworkInfo**

**Request**

Artwork encyclopedia query request.

A request example is as follows:

```
{
  "slots": {
    "image": {
      "name": "image",
      "slotType": "string",
      "values": [
        {"real":"c2Rmb2lqZW9qdm9ham9kc3Z1amFkb3ZqYWx2ajlwMDIzb2tkc25idjkwMjNvYm5kYXM4YnYzNDBudmFzZGxrYmE5MDRqIGZvYW5iYTl3Z2owYmFzbm1iM3c="}
      ]
    },
    "name": {
      "name": "name",
      "slotType": "string",
      "values": [
        {"real":"The Starry Night"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| image | Image of an artwork. | No | string | Maximum length: 10240 characters |
| name | Artwork name, for example, The Starry Night. | No | string | Maximum length: 32 characters |

**Response**

Artwork encyclopedia query response.

A response example is as follows:

```
{
  "items": [
    {
      "id": "64310578",
      "name": "The Starry Night",
      "type": "Oil painting",
      "brief": ""The Starry Night" is a painting by the Dutch post-impressionist painter Vincent van Gogh, which was created in a mental hospital in Saint-Rémy-de-France in 1889. It is one of Van Gogh's masterpieces and is now in the Museum of Modern Art in New York.",
      "artist":"Vincent van Gogh",
      "age":"1889",
      "image": {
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
        "link": {
          "webURL": "https://detailUrl",
          "deepLink": {},
          "quickApp": {}
        }, 
      "similarity": 0.98,
      "box":"233,205,826,725"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Artwork information. | Yes | EncyclopediaArtworkInfoItem[] | Maximum number of items: 16 |

#### **encyclopedia-constructionInfo**

Application scope: HiVision, HiVoice, and HiSearch

**Request**

Architecture encyclopedia query request.

A request example is as follows:

```
{
  "slots": {
    "image": {
      "name": "image",
      "slotType": "string",
      "values": [
        {"real":"c2Rmb2lqZW9qdm9ham9kc3Z1amFkb3ZqYWx2ajlwMDIzb2tkc25idjkwMjNvYm5kYXM4YnYzNDBudmFzZGxrYmE5MDRqIGZvYW5iYTl3Z2owYmFzbm1iM3c="}
      ]
    },
    "name": {
      "name": "name",
      "slotType": "string",
      "values": [
        {"real":"Tian'anmen"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| image | Image of a landmark or building. | No | string | Maximum length: 10240 characters |
| name | Landmark or building name, for example, Tian'anmen. | No | string | Maximum length: 32 characters |

**Response**

Architecture encyclopedia query response. A response example is as follows:

```
{
  "items": [
    {
      "id": "75072331",
      "name": "Tian'anmen Gate",
      "brief": "Tiananmen Gate is located at the northern end of Tiananmen Square in the center of Beijing, the capital of the People's Republic of China, facing Chang'an Street.",
      "openHours": "All year: 08:30-16:30",
      "ticket": "Children under 6 years old (inclusive) or below 1.2 meters in height can enter free of charge.",
      "location": {
        "locationSystem":"BD09LL",
        "latitude":"118.785645",
        "longitude":"32.039635"
        },
      "image": {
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
        "link": {
          "webURL": "https://detailUrl",
          "deepLink": {},
          "quickApp": {}
        }, 
      "similarity": 0.98,
      "box":"233,205,826,725"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Landmark or building information. | Yes | EncyclopediaConstructionInfoItem[] | Maximum number of items: 16 |

#### **encyclopedia-genericInfo**

Application scope: HiVision, HiVoice, and HiSearch

**Request**

In the general encyclopedia query request body, Utterance must contain the original user statements. A request example is as follows:

```
{
  "slots": {
    "name": {
      "name": "name",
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
| image | Image of an item to be queried. | No | string | Maximum length: 10240 characters |
| name | Original search keyword. | No | string | Maximum length: 32 characters |

**Response**

General encyclopedia query response. A response example is as follows:

```
{
  "items": [
    {
      "id": "234234",
      "brief": "string",
      "name": "string",
      "image": {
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
      "link": {
        "webURL": "https://detailUrl",
        "deepLink": {},
        "quickApp": {}
      },
      "extendObject": {},
      "similarity": 0.89
    }
  ],
  "categoryId": "242342223424",
  "categoryName": "General encyclopedia",
  "shortAnswer": "xxx",
  "box":"233,205,826,725"          
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | General encyclopedia information. | Yes | GenericEncyclopediaInfoItem[] | Maximum number of items: 16 |
| categoryId | Category ID, which maps the category name. | No | string | Maximum length: 32 characters |
| categoryName | Category name, which identifies the category of the result. Examples: FAQs, Animals, Pets, Buildings, Store signs, Art, Food, Cars, Flowers, Books, Landmarks, Famous paintings, Administrative divisions, and Stocks | Yes | string | Maximum length: 32 characters |
| shortAnswer | Announcement. | No | string | Maximum length: 512 characters |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* format (corresponding to the left, top, right, and bottom coordinates respectively). | No | string | Maximum length: 64 characters |

#### **Structure**

**EncyclopediaAutomobileInfoItem**

Car encyclopedia entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Car entry ID. | Yes | string | Maximum length: 32 characters |
| brand | Car brand, for example, BMW. | Yes | string | Maximum length: 256 characters |
| series | Car series, for example, BMW X5. | No | string | Maximum length: 256 characters |
| price | Price range, for example, 729900–1039900. | No | string | Maximum length: 64 characters |
| factory | Vendor, for example, BMW. | No | string | Maximum length: 256 characters |
| model | Car model, for example, 2019 xDrive40i premium edition. | No | string | Maximum length: 64 characters |
| image | Car image. | Yes | ImageInfo | / |
| link | Details page URL using HTTPS. | Yes | Interaction | / |
| similarity | Similarity, for example, 0.98. | No | number | / |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* format (corresponding to the left, top, right, and bottom coordinates respectively). | No | string | Maximum length: 64 characters |

**EncyclopediaCelebrityInfoItem**

Celebrity encyclopedia entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Celebrity entry ID. | Yes | string | Maximum length: 32 characters |
| name | Celebrity's name. | Yes | string | Maximum length: 32 characters |
| alias | Any aliases the celebrity has. | No | string | Maximum length: 32 characters |
| profession | Celebrity's profession. | No | string | Maximum length: 32 characters |
| brief | Brief celebrity introduction. | No | string | Maximum length: 256 characters |
| image | Celebrity image. | No | ImageInfo | / |
| link | Details page URL using HTTPS. | Yes | Interaction | / |
| weiboId | Weibo ID. | No | string | Maximum length: 32 characters |
| similarity | Similarity, for example, 0.98. | No | number | / |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* format (corresponding to the left, top, right, and bottom coordinates respectively). | No | string | Maximum length: 64 characters |

**EncyclopediaPlantInfoItem**

Plant encyclopedia entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Plant entry ID. | Yes | string | Maximum length: 32 characters |
| name | Plant name, for example, Sunflower. | Yes | string | Maximum length: 32 characters |
| alias | Plant alias. | No | string | Maximum length: 32 characters |
| family | Plant family, for example, Magnolia class, chrysanthemum order, the composite family. | No | string | Maximum length: 64 characters |
| genus | Genus, for example, Sunflower genus. | No | string | Maximum length: 64 characters |
| brief | Brief plant introduction. | No | string | Maximum length: 256 characters |
| image | Plant image. | Yes | ImageInfo | / |
| link | Details page URL using HTTPS. | Yes | Interaction | / |
| similarity | Similarity, for example, 0.98. | No | number | / |
| flowerLanguage | Flower language. | No | string | Maximum length: 256 characters |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* format (corresponding to the left, top, right, and bottom coordinates respectively). | No | string | Maximum length: 64 characters |

**EncyclopediaAnimalInfoItem**

Animal encyclopedia entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Animal entry ID. | Yes | string | Maximum length: 32 characters |
| name | Animal name, for example, **Husky**. | Yes | string | Maximum length: 32 characters |
| alias | Animal alias, for example, **Huskie**. | No | string | Maximum length: 32 characters |
| genus | Animal genus, for example, **Canidae**. | No | string | Maximum length: 64 characters |
| brief | Brief animal introduction. | No | string | Maximum length: 256 characters |
| image | Animal image. | Yes | ImageInfo | / |
| link | Details page URL using HTTPS. | Yes | Interaction | / |
| similarity | Similarity, for example, **0.98**. | No | number | / |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* format (corresponding to the left, top, right, and bottom coordinates respectively). | No | string | Maximum length: 64 characters |

**EncyclopediaArtworkInfoItem**

Artwork encyclopedia entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Artwork entry ID. | Yes | string | Maximum length: 32 characters |
| name | Artwork name, for example, **The Starry Night**. | Yes | string | Maximum length: 32 characters |
| type | Artwork type, for example, **Oil painting**. | No | string | Maximum length: 64 characters |
| brief | Brief artwork introduction. | No | string | Maximum length: 256 characters |
| artist | Artist. | No | string | Maximum length: 64 characters |
| age | Artwork creation year. | No | string | Maximum length: 32 characters |
| image | Artwork image. | Yes | ImageInfo | / |
| link | Details page URL using HTTPS. | Yes | Interaction | / |
| similarity | Similarity, for example, **0.98**. | No | number | / |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* format (corresponding to the left, top, right, and bottom coordinates respectively). | No | string | Maximum length: 64 characters |

**EncyclopediaConstructionInfoItem**

Architecture encyclopedia entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Landmark or building entry ID. | Yes | string | Maximum length: 32 characters |
| name | Landmark or building name, for example, **Tian'anmen**. | Yes | string | Maximum length: 32 characters |
| brief | Brief landmark or building introduction. | No | string | Maximum length: 256 characters |
| openHours | Opening hours, for example, **All day**. | No | string | Maximum length: 256 characters |
| ticket | Ticket information. | No | string | Maximum length: 256 characters |
| location | Building location. | No | Location | / |
| image | Landmark or building image. | Yes | ImageInfo | / |
| link | Details page URL using HTTPS. | Yes | Interaction | / |
| similarity | Similarity, for example, **0.98**. | No | number | / |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* format (corresponding to the left, top, right, and bottom coordinates respectively). | No | string | Maximum length: 64 characters |

**GenericEncyclopediaInfoItem**

General encyclopedia entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Entry ID. | No | string | Maximum length: 32 characters |
| name | Title. | Yes | string | Maximum length: 32 characters |
| brief | Brief item introduction. | No | string | Maximum length: 512 characters |
| image | Entry image. | No | ImageInfo | / |
| link | Details web page URL using HTTPS or deep link to the corresponding native app or quick app. | No | Interaction | / |
| extendObject | More detailed data in the search result, such as video, audio, and image information. | No | object | / |
| similarity | Similarity, for example, 0.98. | No | number | / |
