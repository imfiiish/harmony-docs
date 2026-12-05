---
title: "Ability Category Schema Definition-Weather"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/weather-0000001262554924
fileName: weather-0000001262554924
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Weather

#### **1. Weather**

**Weather**

#### **weather-weatherInfo**

Application scope: HUAWEI Assistant, HiSearch, and HiVoice

**Request**

Weather information query request.

1. Scenario 1: A user does not specify the location and time, and HUAWEI Ability Gallery uses the longitude and latitude of the user device and the time on the server to call the corresponding API provided by the developer. The longitude and latitude and the time on the server are carried using independent fields in the request body instead of slots.
2. Scenario 2: HUAWEI Ability Gallery uses the IP address of the device and the time on the server to call the corresponding API provided by the developer. The IP address is carried using the corresponding slot, and the time on the server is carried using an independent field in the request body.
3. Scenario 3: A user specifies the city (carried using a slot) by voice and either the IP address of the device or the time on the server to call the corresponding API provided by the developer.
  For example, if a user wants to check the weather in Nanjing, the city and the time on the server must be specified in the request.
4. Scenario 4: A user specifies only the province. For example, if a user specifies Jiangsu or Jiangsu Province, the developer needs to return weather information for Nanjing, the provincial capital of Jiangsu Province. If both the province and city are specified, the city must be used. For example, if a user specifies Nanjing, Jiangsu, the developer needs to return weather information for Nanjing. For the province name, only keyword extraction is required on the developer side. For example, Jiangsu and Jiangsu Province are both supported.
5. Scenario 5: The cityCode parameter (which uniquely identifies a state, province, or city) is used by third-party weather apps for weather check. The options of this parameter are the same as those specified by AccuWeather.

Constraint: Parameter naming is restricted by compatibility. Therefore, there may be inconsistencies in style.

A request example is as follows:

```
  {
        "slots": {
          "ip": {
            "name": "ip",
            "slotType": "string",
            "values": [
              {"real":"10.10.10.10"}
            ]
          },
          "province": {
            "name": "province",
            "slotType": "string",
            "values": [
              {"real":"Jiangsu"}
            ]
          },
          "city": {
            "name": "city",
            "slotType": "string",
            "values": [
              {"real":"Nanjing"}
            ]
          },
           "district": {
            "name": "district",
            "slotType": "string",
            "values": [
              {"real":"Yuhuatai District"}
            ]
          },
           "county": {
            "name": "county",
            "slotType": "string",
            "values": [
              {"real":"Jiangning County"}
            ]
          },
          "scenicSpots": {
            "name": "scenicSpots",
            "slotType": "string",
            "values": [
              {"real":"The Confucian Temple"}
            ]
          },
          "cityCode": {
            "name": "cityCode",
            "slotType": "string",
            "values": [
              {"real":"12345"}
            ]
          }
        }
      }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| timestamp | Request time on the server, which is not carried in the slot information. | Yes | DateTimeFormatString | / |
| location | Geographical location information, which is not carried in the slot information. | Yes | Location | / |
| ip | Device IPv4 address. | Yes | string | Maximum length: 32 characters |
| province | Province in *XXX* or *XXX***Province** format. For example, **Jiangsu** and **Jiangsu Province** are both supported. Generally, *XXX*, for example, **Jiangsu**, is preferred. | No | string | Maximum length: 32 characters |
| city | City in *XXX* or *XXX* **City** format. For example, **Nanjing** and **Nanjing City** are both supported. | Yes | string | Maximum length: 32 characters |
| district | This parameter is not supported. | Yes | string | Maximum length: 32 characters |
| county | This parameter is not supported. | Yes | string | Maximum length: 32 characters |
| cityCode | Unique ID for a state, province, or city. | Yes | string | Maximum length: 32 characters |

**Response**

Weather information query response. A response example is as follows:

```
   {
          "items":[{
              "aqi":{
                  "co":7,
                  "no2":23,
                  "o3":10,
                  "pm10":52, 
                  "pm25":104,
                  "so2":7,
                  "aqivalue":137,
                  "aqivaluetext":"Good",
                  "aqidesc":"The air quality is good. Why not go for a walk?"
              },
              "city":{
                  "citycode":"105570",
                  "name":"Nanjing",
                  "timezone":"Asia/shanghai",
                  "provicename":"Jiangsu",
                  "countryname":"China"
              },
              "condition":{
                  "weatherid":21,
                  "cnweatherid":21,
                  "humidity":"60",
                  "temperature":25,
                  "realfeel":20,
                  "winddir":"NW",
                  "windlevel":2, 
                  "windspeed":3,
                  "updatetime":1547119922807,
                  "pressure":1020 ,
                  "uVIndex":1,
                  "uVIndexText":"Weak",
                  "mobileLink":{
                      "webURL":"webURL",
                      "deepLink":{
                          "url":"",
                          "appName":"appName",
                          "appPackage":"appPackage",
                          "minVersion":1.0,
                          "minAndroidAPILevel":1.0
                      },
                      "quickApp":{
                          "url":"url",
                          "minPlatformVersion":1.0,                    
                          "minVersion":1.0
                      }
                  }                  
              },
              "dailys":{                             
                  "dailyweathers":[
                      {
                          "moonphase":"WaxingGibbous",
                          "moonRise":1547119922807, 
                          "moonSet":1547119922807,
                          "sunRise":1547119922807,
                          "sunSet":1547119922807,
                          "maxtemp":27,
                          "mintemp":17, 
                          "aqivalue":137,
                          "aqivaluetext":"Sound",
                          "conditionDay":{
                              "weatherid":21,
                              "cnweatherid":21,
                              "winddir":"E",
                              "windlevel":2, 
                              "windspeed":3
                          },
                          "conditionNight":{
                              "weatherid":21,
                              "cnweatherid":21,
                              "winddir":"NW",
                              "windlevel":2,
                              "windspeed":3
                          },
                          "publictime":1547119922807,
                          "sources":[""]
                      }
                  ],
                  "publictime":1547119922807,
                  "mobileLink":{
                      "webURL":"webURL",
                      "deepLink":{
                          "url":"",
                          "appName":"appName",
                          "appPackage":"appPackage",
                          "minVersion":1.0,
                          "minAndroidAPILevel":1.0
                      },
                      "quickApp":{
                          "url":"url",
                          "minPlatformVersion":1.0,                    
                          "minVersion":1.0
                      }
                  }                             
              }, 
              "hourlys":{
                  "hourlyweathers": [{
                          "weatherid":21, 
                          "cnweatherid":21,
                          "Isdaynight":false,
                          "rainprobability":30,
                          "date":1547119922807,
                          "temp":27
                  }],
                  "mobileLink":{
                      "webURL":"webURL",
                      "deepLink":{
                          "url":"",
                          "appName":"appName",
                          "appPackage":"appPackage",
                          "minVersion":1.0,
                          "minAndroidAPILevel":1.0
                      },
                      "quickApp":{
                          "url":"url",
                          "minPlatformVersion":1.0,                    
                          "minVersion":1.0
                      }
                  }     
              },
              "liveInfos": [{
                  "code": "1",
                  "name": "Dressing index",
                  "updatetime": 1550490100768,
                  "day": "2019-02-18",
                  "content": "Sweaters and thick coats",
                  "status": "Cold"
                }, {
                  "code": "2",
                  "name": "Fitness index",
                  "updatetime": 1550490100765,
                  "day": "2019-02-18",
                  "content": "",
                  "status": "Not very suitable"
                }, {
                  "code": "3",
                  "name": "Cold index",
                  "updatetime": 1550490100762,
                  "day": "2019-02-18",
                  "content": "",
                  "status": "Easy to catch a cold"
                }, {
                  "code": "4",
                  "name": "Car washing index",
                  "updatetime": 1550490100764,
                  "day": "2019-02-18",
                  "content": "",
                  "status": "Suitable"
                }, {
                  "code": "5",
                  "name": "Tourism index",
                  "updatetime": 1550490100762,
                  "day": "2019-02-18",
                  "content": "",
                  "status": "Not suitable"
                }, {
                  "code": "6",
                  "name": "Ultraviolet index",
                  "updatetime": 1550490100764,
                  "day": "2019-02-18",
                  "content": "",
                  "status": "Weakest"
                }],
              "additionalLiveInfos": [{
                  "code": "2",
                  "name": "Fitness index",
                  "updatetime": 1564360881197,
                  "levelList": [
                    {
                      "day": "2019-07-29",
                      "level": 1,
                      "status": "Fairly suitable",
                      "content": "Thermals"
                    },
                    {
                      "day": "2019-07-30",
                      "level": 1,
                      "status": "Fairly suitable",
                      "content": "Thermals"
                    }
                  ]
                }],
              "alert":[{
                  "title":"Title",
                  "areaName":"Gulou District",
                  "content":"Main body",
                  "level":2,
                  "LevelName":"Yellow",
                  "publicTime":1547119922807,
                  "type":1,
                  "TypeName":"Typhoon"
              }]
          }]
      }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | Yes | WeatherInfoDetail[] | Maximum number of items: 1 |

#### **weather-weatherCityInfo**

Request

Weather location information query request.

Scenario: A user specifies a search keyword. The developer returns the search result list.

A request example is as follows:

```
{
        "slots": {
          "searchKeyword": {
            "name": "searchKeyword",
            "slotType": "string",
            "values": [
              {"real":"Yuhuatai District"}
            ]
          }
        }
      }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| searchKeyword | Search keyword. | Yes | string | Maximum length: 32 characters |

**Response**

Weather location information query response. A response example is as follows:

```
 {
          "items":[
            {
              "city":[{
                  "citycode":"105570",
                  "name":"Nanjing",
                  "timezone":"Asia/shanghai",
                  "provicename":"Jiangsu",
                  "countryname":"China"
              }]
            }
          ]
      }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | Yes | WeatherCityInfoDetail[] | Maximum number of items: 1 |

#### **Structure**

**WeatherCityInfoDetail**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| cities | City location information. | Yes | WeatherCity[] | Maximum number of items: 50 |

**WeatherInfoDetail**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| aqi | This parameter is not supported. | No | WeatherAqi | / |
| city | City information containing time zone information. | Yes | WeatherCity | / |
| condition | Real-time weather information. | Yes | WeatherCondition | / |
| dailys | Weather information about yesterday and the next 14 days returned in chronological order. | Yes | Dailys | / |
| hourlys | Hourly weather information. | Yes | Hourlyweathers | / |
| liveInfos | This parameter is not supported. | Yes | WeatherLiveInfo[] | Maximum number of items: 10 |
| additionalLiveInfos | This parameter is not supported. | No | WeatherAdditionalLiveInfo[] | Maximum number of items: 20 |
| alert | This parameter is not supported. | No | WeatherAlertInfo[] | Maximum number of items: 30 |

**WeatherCity**

City information containing time zone information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| citycode | Unique ID of a state, province, or city, which is mandatory and must be carried from HUAWEI Assistant to apps. | Yes | string | Maximum length: 32 characters |
| name | City, which is finally returned to the service side for display or announcement. | Yes | string | Maximum length: 32 characters |
| timezone | Time zone for a city, for example, Asia/shanghai. | Yes | string | Maximum length: 32 characters |
| provincename | Province. | Yes | string | Maximum length: 32 characters |
| countryname | Country. | Yes | string | Maximum length: 32 characters |

**WinddirDef**

Wind direction.

| Type | Value Range |
| --- | --- |
| string | Maximum length: 16 characters. The enumerated values are NE, E, SE, S, SW, W, N, and NW. |

**WeatherCondition**

Real-time weather information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| weatherid | Weather ID. The options are **1** (Sunny), **2** (Mostly Sunny), **3** (Partly Sunny), **4** (Intermittent Clouds), **5** (Hazy Sunshine), **6** (Mostly Cloudy), **7** (Cloudy),**8** (Dreary), **11** (Fog), **12** (Showers), **13** (Mostly Cloudy w/ Showers), **14** (Partly Sunny w/ Showers), **15** (T-Storms), **16** (Mostly Cloudy w/ T-Storms), **17** (Partly Sunny w/ T-Storms), **18** (Rain), **19** (Flurries), **20** (Mostly Cloudy w/ Flurries), **21** (Partly Sunny w/ Flurries), **22** (Snow), **23** (Mostly Cloudy w/ Snow), **24** (Ice), **25** (Sleet), **26** (Freezing Rain), **29** (Rain and Snow), **30** (Hot), **31** (Cold), **32** (Windy), **33** (Clear), **34** (Mostly Clear), **35** (Partly Cloudy), **36** (Intermittent Clouds), **37** (Hazy Moonlight), **38** (Mostly Cloudy), **39** (Partly Cloudy w/ Showers), **40** (Mostly Cloudy w/ Showers), **41** (Partly Cloudy w/ T-Storms), **42** (Mostly Cloudy w/ T-Storms), **43** (Mostly Cloudy w/ Flurries), and **44** (Mostly Cloudy w/ Snow). Note: In voice scenarios, **w/** indicates with. | Yes | int(WeatheridDef) | / |
| cnweatherid | Weather ID. The options are 00 (Sunny), **01** (Cloudy), **02** (Overcast), **03** (Shower), **04** (Thundershower), **05** (Thundershower with hail), **06** (Sleet), **07** (Light rain), **08** (Moderate rain), **09** (Heavy rain), **10** (Storm), **11** (Heavy storm), **12** (Severe storm), **13** (Snow flurry), **14** (Light snow), **15** (Moderate snow), **16** (Heavy snow), **17** (Snowstorm), **18** (Foggy), **19** (Ice rain), **20** (Duststorm), **21** (Light to moderate rain), **22** (Moderate to heavy rain), **23** (Heavy rain to storm), **24** (Storm to heavy storm), **25** (Heavy to severe storm), **26** (Light to moderate snow), **27** (Moderate to heavy snow),**28** (Heavy snow to snowstorm), **29** (Dust), **30** (Sand), **31** (Sandstorm),**32** (Dense foggy), **33** (Snow), **49** (Moderate foggy), **53**(Haze), **54** (Moderate haze), **55** (Heavy haze), **56** (Severe haze), **57** (Heavy foggy), **58** (Severe foggy). **301** (Rain), **302** (Snow), and **99** (Unknown). | Yes | int(CnWeatheridDef) | / |
| humidity | Humidity, in percentage. HUAWEI Ability Gallery automatically supplements a percent (%). | Yes | string | Maximum length: 32 characters |
| temperature | Temperature (unit: °C). | Yes | number | / |
| realfeel | Somatosensory temperature (unit: °C). | Yes | number | / |
| winddir | Wind direction. | Yes | string(WinddirDef) | / |
| windlevel | Wind level of the real-time weather. The value**0** indicates no wind. | Yes | int | Minimum value: 0. Maximum value: 17 |
| windspeed | Wind speed (unit: km/h). | Yes | int | / |
| updatetime | Release time. | Yes | number | / |
| pressure | Pressure (unit: hpa). | Yes | number | / |
| uVIndex | This parameter is not supported. | Yes | int | Enumerated values: **1**, **2**, **3**,**4**, and **5** |
| uVIndexText | This parameter is not supported. | Yes | string | Maximum length: 16. The enumerated values are **Weakest**, **Weak**, **Moderate**, **Strong**, and **Very strong**. |
| mobileLink | / | Yes | Interaction | / |

**Dailys**

Weather information about yesterday and the next 14 days returned in chronological order.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| dailyweathers | Daily weather information. | Yes | DayWeatherInfo[] | Maximum number of items: 8 |
| publictime | Release time. | No | number | / |
| mobileLink | / | No | Interaction | / |

**DayWeatherInfo**

Daily weather information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| moonphase | Moon phase. | No | string | Maximum length: 32. The enumerated values are **New**, **Waxingcrescent**, **First**, **WaxingGibbous**, **Full**, **WaningGibbous**,**Last**, and **WaningCrescent**. |
| moonRise | Moonrise. | No | number | / |
| moonSet | Moonset. | No | number | / |
| sunRise | Sunrise. | Yes | number | / |
| sunSet | Sunset. | Yes | number | / |
| maxtemp | Maximum temperature (unit: °C). | Yes | number | / |
| mintemp | Minimum temperature (unit: °C). | Yes | number | / |
| aqivalue | This parameter is not supported. | No | int | / |
| aqivaluetext | This parameter is not supported. | No | string | Enumerated values: **High quality**, **Good**, **Light pollution**, **Medium pollution**, **Heavy pollution**, and **Severe pollution**. |
| publictime | Time when the weather for a specified day is released, which corresponds to either yesterday or a specified day in the next 14 days after conversion, for example, **2019-1-21**. | Yes | number | / |
| conditionDay | Daytime weather information. | Yes | DayNightCondition | / |
| conditionNight | Night-time weather information. | Yes | DayNightCondition | / |
| sources | Text description, which is the forecast source and is displayed on the UI. | Yes | string[] | Maximum number of items: 16; maximum length of each item: 128 characters |

**DayNightCondition**

Daytime and night-time weather information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| weatherid | Weather ID. The options are **1** (Sunny), **2** (Mostly Sunny), **3** (Partly Sunny), **4** (Intermittent Clouds),**5** (Hazy Sunshine), **6** (Mostly Cloudy), **7** (Cloudy), **8** (Dreary), **11** (Fog), **12** (Showers), **13** (Mostly Cloudy w/ Showers), **14** (Partly Sunny w/ Showers), **15** (T-Storms), **16** (Mostly Cloudy w/ T-Storms), **17** (Partly Sunny w/ T-Storms), **18**(Rain), **19** (Flurries), **20** (Mostly Cloudy w/ Flurries), **21** (Partly Sunny w/ Flurries), **22** (Snow), **23** (Mostly Cloudy w/ Snow),**24** (Ice), **25**(Sleet), **26** (Freezing Rain), **29** (Rain and Snow), **30** (Hot), **31** (Cold), **32**(Windy), **33** (Clear), **34** (Mostly Clear), **35** (Partly Cloudy), **36** (Intermittent Clouds), **37** (Hazy Moonlight), **38** (Mostly Cloudy), **39** (Partly Cloudy w/ Showers), **40** (Mostly Cloudy w/ Showers), **41** (Partly Cloudy w/ T-Storms), **42** (Mostly Cloudy w/ T-Storms), **43** (Mostly Cloudy w/ Flurries), and **44** (Mostly Cloudy w/ Snow). Note: In voice scenarios, **w/** indicates with. | Yes | int(WeatheridDef) | / |
| cnweatherid | Weather ID. The options are **00**(Sunny), **01** (Cloudy), **02** (Overcast), **03** (Shower), **04** (Thundershower), **05** (Thundershower with hail), **06** (Sleet), **07** (Light rain), **08** (Moderate rain), **09** (Heavy rain), **10**(Storm), **11** (Heavy storm), **12** (Severe storm), **13** (Snow flurry), **14**(Light snow), **15** (Moderate snow), **16** (Heavy snow), **17** (Snowstorm), **18** (Foggy), **19** (Ice rain), **20** (Duststorm),**21** (Light to moderate rain),**22** (Moderate to heavy rain), **23** (Heavy rain to storm), **24** (Storm to heavy storm), **25** (Heavy to severe storm), **26** (Light to moderate snow), **27** (Moderate to heavy snow), **28** (Heavy snow to snowstorm),**29** (Dust), **30** (Sand), **31** (Sandstorm), **32** (Dense foggy), **33** (Snow), **49** (Moderate foggy), **53** (Haze), **54** (Moderate haze), **55** (Heavy haze), **56** (Severe haze), **57**(Heavy foggy), **58** (Severe foggy). **301** (Rain), **302** (Snow), and **99** (Unknown). | Yes | int(CnWeatheridDef) | / |
| winddir | Wind direction. | Yes | string(WinddirDef) | / |
| windlevel | Daytime and night-time wind level. For example, the value **3–4** indicates the wind level is 3 during the day and 4 at night, and the value **0**indicates no wind. | Yes | int | Minimum value: 0. Maximum value: 17 |
| windspeed | Wind speed (unit: km/h). | Yes | int | / |

**Hourlyweathers**

Hourly weather information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| hourlyweathers | Weather information for the next 24 hours from the current hour. | Yes | Hourlys[] | Maximum number of items: 24 |
| mobileLink | / | No | Interaction | / |

**Hourlys**

Weather information for the next 24 hours from the current hour returned in chronological order.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| weatherid | Weather ID. The options are **1** (Sunny), **2** (Mostly Sunny), **3** (Partly Sunny), **4** (Intermittent Clouds), **5** (Hazy Sunshine), **6**(Mostly Cloudy), **7** (Cloudy), **8** (Dreary), **11** (Fog), **12** (Showers), **13** (Mostly Cloudy w/ Showers), **14** (Partly Sunny w/ Showers), **15** (T-Storms), **16** (Mostly Cloudy w/ T-Storms), **17** (Partly Sunny w/ T-Storms), **18** (Rain), **19** (Flurries), **20** (Mostly Cloudy w/ Flurries), **21** (Partly Sunny w/ Flurries), **22** (Snow), **23** (Mostly Cloudy w/ Snow),**24** (Ice), **25** (Sleet), **26** (Freezing Rain), **29** (Rain and Snow), **30** (Hot), **31** (Cold), **32** (Windy), **33** (Clear), **34** (Mostly Clear), **35** (Partly Cloudy), **36** (Intermittent Clouds), **37** (Hazy Moonlight), **38** (Mostly Cloudy), **39** (Partly Cloudy w/ Showers),**40** (Mostly Cloudy w/ Showers), **41** (Partly Cloudy w/ T-Storms), **42** (Mostly Cloudy w/ T-Storms), **43** (Mostly Cloudy w/ Flurries), and **44** (Mostly Cloudy w/ Snow). Note: In voice scenarios, **w/** indicates with. | Yes | int(WeatheridDef) | / |
| cnweatherid | Weather ID. The options are **00** (Sunny), **01**(Cloudy), **02** (Overcast), **03** (Shower), **04** (Thundershower), **05** (Thundershower with hail),**06** (Sleet), **07** (Light rain),**08**(Moderate rain), **09**(Heavy rain), **10** (Storm), **11** (Heavy storm), **12** (Severe storm),**13** (Snow flurry), **14** (Light snow), **15** (Moderate snow), **16**(Heavy snow), **17**(Snowstorm), **18** (Foggy), **19** (Ice rain), **20** (Duststorm), **21** (Light to moderate rain), **22** (Moderate to heavy rain), **23** (Heavy rain to storm), **24** (Storm to heavy storm), **25** (Heavy to severe storm), **26** (Light to moderate snow), **27** (Moderate to heavy snow), **28** (Heavy snow to snowstorm),**29** (Dust), **30** (Sand), **31** (Sandstorm), **32** (Dense foggy), **33** (Snow), **49** (Moderate foggy), **53** (Haze), **54** (Moderate haze), **55** (Heavy haze), **56** (Severe haze), **57** (Heavy foggy), **58** (Severe foggy). **301** (Rain), **302** (Snow), and**99** (Unknown). | Yes | int(CnWeatheridDef) | / |
| date | Forecast time, which corresponds to a time point in the future after conversion, for example, **2019-1-21 16:00**. | Yes | long | / |
| temp | Temperature (unit: °C). | Yes | number | / |
| rainprobability | Precipitation probability, in percentage. HUAWEI Ability Gallery automatically supplements a percent (%). | Yes | number | / |
| Isdaynight | Daytime or night-time. | Yes | boolean | Enumerated values: **false** and **true** |

**DressingIdxDef**

Dressing index. The options are **1** (down coats and jackets; chill), **2** (thick coats; cold), **3** (sweaters; relatively cold), **4**(thin coats; comfortable), **5** (long sleeves; comfortable), **6** (short sleeves; hot), and **7** (short sleeves; very hot).

| Type | Value Range |
| --- | --- |
| int | Enumerated values: **1, 2, 3, 4, 5, 6**, and**7** |

**SportsIdxDef**

Fitness index. The options are **1** (suitable), **2** (fairly suitable), and **3** (not suitable).

| Type | Value Range |
| --- | --- |
| int | Enumerated values: **1, 2,**and **3** |

**ColdIdxDef**

Cold index. The options are **1** (unlikely to catch a cold), **2** (relatively easy to catch a cold), **3** (easy to catch a cold), and **4**(extremely easy to catch a cold).

| Type | Value Range |
| --- | --- |
| int | Enumerated values: **1, 2, 3,**and**4** |

**CarWashIdxDef**

Car washing index. The options are **1** (not suitable), **2** (not very suitable), **3** (fairly suitable), and **4** (suitable).

| Type | Value Range |
| --- | --- |
| int | Enumerated values:**1, 2, 3,**and**4** |

**TourismIdxDef**

Tourism index. The options are **1** (not suitable), **2** (not very suitable), **3** (fairly suitable), and **4** (suitable).

| Type | Value Range |
| --- | --- |
| int | Enumerated values: **1, 2, 3,**and**4** |

#### **2. Weather Outside China**

**Structure**

**WeatheridDef**

Weather code.

| Value | Description |
| --- | --- |
| 1 | Sunny. |
| 2 | Mostly sunny. |
| 3 | Partly sunny. |
| 4 | Intermittent clouds. |
| 5 | Hazy sunshine. |
| 6 | Mostly cloudy. |
| 7 | Cloudy. |
| 8 | Overcast. |
| 11 | Foggy. |
| 12 | Shower. |
| 13 | Mostly cloudy w/ showers. |
| 14 | Partly sunny w/ showers. |
| 15 | Thunderstorm. |
| 16 | Mostly cloudy w/ thunderstorms. |
| 17 | Partly sunny w/ thunderstorms. |
| 18 | Rainy. |
| 19 | Flurry. |
| 20 | Mostly cloudy w/ flurries. |
| 21 | Partly sunny w/ flurries. |
| 22 | Snow. |
| 23 | Mostly cloudy w/ snow. |
| 24 | Ice. |
| 25 | Sleet. |
| 26 | Freezing rain. |
| 29 | Rain and snow. |
| 30 | Hot. |
| 31 | Cold. |
| 32 | Windy. |
| 33 | Clear. |
| 34 | Mostly clear. |
| 35 | Partly cloudy. |
| 37 | Hazy moonlight. |
| 40 | Mostly cloudy w/ showers. |
| 41 | Partly cloudy w/ thunderstorms. |
| 42 | Mostly cloudy w/ thunderstorms. |
| 43 | Mostly cloudy w/ flurries. |
| 44 | Mostly cloudy w/ snow. |

Note: In voice scenarios, **w/** indicates with.

| Type | Value Range |
| --- | --- |
| int | Enumerated values: **1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43,**and **44** |
