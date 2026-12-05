---
title: "Ability Category Schema Definition-Dream Interpretation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/dream-interpretation-0000001326254457
fileName: dream-interpretation-0000001326254457
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Dream Interpretation

**dreamInterpretation-dreamInterpretationInfo**

**Request**

Dream interpretation request. A request example is as follows:

```
{  
  "slots": {    
     "keyword": {      
       "name": "keyword",      
       "slotType": "string",      
       "values": [        
          {"real":"Dreaming of taking the train"}      
         ]    
       }  
     }
  }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| keyword | Search keyword. | Yes | string | Maximum length: 256 characters |

**Response**

Dream interpretation response. A response example is as follows:

```
{  
  "items":[    
    {      
     "content": "You are living a life of happiness with nothing to worry about.",      
     "name": "Travel by train",      
     "link": {        
       "webURL": "",        
       "deepLink": {          
         "url": "url",          
         "appName": "appName",          
         "appPackage": "appPackage",          
         "minVersion": "",          
         "minAndroidAPILevel": ""        
       },        
       "quickApp": {          
          "url": "url",          
          "minPlatformVersion": "",          
          "minVersion": ""        
         }      
       }    
     }  
   ]
 }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | Yes | DreamInterpretationInfoItem[] | Maximum number of items: 16 |

**Structure**

**DreamInterpretationInfoItem**

Dream interpretation result details.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| name | Dreamland. | Yes | string | Maximum length: 64 characters |
| content | Dream interpretation content (each paragraph is enclosed by <p></p>). | Yes | string | Maximum length: 512 characters |
| link | Card redirection URL, that is, page (provided by the developer) redirection URL. | No | Interaction | / |
