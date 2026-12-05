---
title: "Globalization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-globalization-0000001748539688
fileName: design-globalization-0000001748539688
lang: en
section: "Design > App design > General Design Basics"
updated: "2025-10-31 08:46:51"
---
# Globalization

Globalization, the combination of internationalization and localization, should be taken into account when designing international products or applications.

Internationalization is abbreviated to **i18n**, which represents a convergent design adapted to different countries.

Localization is abbreviated to **L10n**, which represents a personalized design adapted to a specific country.

This guide summarizes problems that may occur in internationalization and localization design and provides rules for effectively improving the quality of international products or applications.

#### Vision

#### Text and Image

Keep text on images editable for localized processing.

Specifically, an image and the text on it should be displayed on different layers. This way, the text can be simply replaced to meet requirements of different countries without changing the image.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.32216648503298970434228795171711:50001231000000:2800:34EE551A1E332F703EFCED577107CF73008B8839198457E7781566A47607ADA1.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.43738536632180504363408627983034:50001231000000:2800:58E0363EFBF33EBA9A18C5A0BBEAA9F076025C1E1C2E9CC053C735F446D41C5E.jpg) |
| UI using the English language | UI using the Japanese language |

#### Color

Use the colors recommended for HarmonyOS.

Do not use colors forbidden in some countries or regions.

| Country | Forbidden Color | Scenario |
| --- | --- | --- |
| Russia | Yellow: means to break up if a Russian man gives a woman a yellow flower. | Do not give yellow flowers on Valentine's Day. |
| Brazil | Purple: means sadness. | Do not use this color in festivals. |
| UK | Purple: means bad luck. | Do not use this color in festivals. |

#### Icon

When designing icons, avoid forbidden elements, such as religious symbols, logos of fascist, anti-government and anti-human organizations, animals, plants, gestures, human body parts, skin tone, and gender.

- Do not use samples, patterns, or words that have special meanings for a country or culture in a general version of design.
- Do not use religious, racial, or politically-oriented words, icons, or banners.
- Do not use culture-specific metaphors, for example, do not use a bowel of rice to represent calories consumed.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.03912422727778776556931220200240:50001231000000:2800:E257AC40F64FBB03A8AC5DAC7796BC048F897EB0C2805591EF91D3242BF4DAC3.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.36910047209312365603060777396109:50001231000000:2800:D59324E705A380BF6D2D676A166E24E75BFB735F701F0B5C333358FF1094E91C.jpg) |
| Outlined icon | Filled icon |

Provide icons adapted to right-to-left (RTL) languages (for example, Arabic) if directions are involved.

Do not add text to an icon if possible.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.02930547666567460694175979456826:50001231000000:2800:54BAC7D2FD5609532E2248BA68C7AA445970C431271E4BD6CDE48E7952B7C225.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.51158607135953645171025850125826:50001231000000:2800:2723496FD8EC61C9714DFCA414343F48CD4BADCE64E5247B214A088937387744.png) |
| Common icon | RTL icon |

#### Illustration

Characters in illustrations should be as neutral as possible. Do not display a character who is too exposed, personalized, or with regional characteristics. For example:

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.58289580813660138312942913611616:50001231000000:2800:A05CE7E5EDABCEE6CC8BBEF2EB78F0F36BB7ABCFF05BEFE06D19A7DE13E61BB8.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.96320566667498311194523438575496:50001231000000:2800:DBF32CFF8F76567914EFDB23358295760A9BDF22B901D6F4F958881EE5F7C9BB.png) |
| Forbidden element: female image Description: This female is in an exposed sportswear, which may cause discomfort in Middle East and North Africa. Here another suit with long sleeves and sweatpants is recommended. Risk level: high Involved countries: countries in Middle East and North Africa | Forbidden element: male beard Description: The male shows the hip-hop figure features such as a beard. It is recommended that the beard be removed. Risk level: low Involved country: Singapore |

Provide illustrations adapted to RTL languages (for example, Arabic) if directions are involved.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.77661660708008807839727203457015:50001231000000:2800:02D1527EA23D49F2E6BE79715B7083FFBD80AB9244E5D01C270741951D2E3516.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164650.94383581765389586246930805801470:50001231000000:2800:17F38CEC28C5C89C78ADDF27FB23EFCFD40F4B49F3103B031D61268979DC1D94.jpg) |
| Common illustration | RTL illustration |

#### Emoji

- Use a positive style.
- Do not include contents related to porn, violence, gambling, and drugs.
- Do not use unfamiliar metaphors in patterns. Instead, try to design a product or service based on users' cognitive habits.
- Try to include people from different countries and regions.
- Do not use graphics with sexual hints or gestures (if necessary, use a person image to clearly convey the meaning).
- Do not use a national flag to represent a language.
- Do not use content or symbols related to religions or myths.
- Do not include sensitive information about ethnicity, geography, religion, and politics.

#### Gesture

Avoid using gestures to convey particular meanings.

Human body and gestures have been used for communication since ancient times, but they convey different meanings in different cultures as a language does. For example, thumbs may be very rude or negative in some cultures.

#### Layout

**Space reservation**

To prevent the character strings on the UI from being truncated after being translated into other languages, reserve sufficient space for the character strings during UI design. On a component that displays an English text, reserve at least 30% space to prevent the text being truncated so that it can be properly translated into other languages. The ideal safe space is about two times longer than the length of the English text. The following table lists the minimum space reservation ratio on the basis of an English text.

| **Number of English Characters** | **Minimum Space Reservation Ratio** |
| --- | --- |
| ≤ 10 | 100% |
| > 10, ≤20 | 50% |
| > 20 | 30% |

**Event development sequence**

A global product must be able to correctly display RTL languages (for example, Arabic, Hebrew, and Persian).

Sentences of an RTL language are read from right to left.

An event develops from right to left.

#### Animation

On a UI that displays an LTR language, users swipe from right to left to enter the next page and swipe from left to right to return to the previous page. On a UI that displays an RTL language (for example, Arabic), the swiping direction is opposite.

#### Sound Effect

Avoid sensitive audio tracks or music elements related to religions and politics.

#### UI Language

**Font**

Use words in bold, italics, or underscores less and cautiously.

Do not use underscores (_) in the UI text apart from that being included in web hyperlinks.

**Default language**

If the target language cannot be displayed on an international product, English is used instead and the UI is also designed in compliance with the English version.

**Text description**

Use concise descriptions on the UI. Reserve sufficient space to prevent text truncation in some languages. Prioritize clarity and completeness first, and then consider aesthetics.

**Punctuation**

Generally, punctuations are localized based on English.

Pay attention to the usage of punctuations in some languages.

For example, Chinese characters are not separated by spaces.

**Letter case**

Use the standard API for expressing UI language. Language type will be determined first if case conversion is involved.

#### Others

**String sorting and content organization**

When sorting strings or grouping information, pay extra attention to polyphones (Chinese) and variable-sounding symbols, in addition to the A-Z rule.

**ISO/CLDR/UTC**

Conform to standards set by the international organization for standardization (ISO) to display dates, numbers, currencies, languages, plurals, genders, keyboard layouts, and region codes.

Refer to number patterns supported in common locale data repository (CLDR) for localization.

Use coordinated universal time (UTC) to ensure that users in different areas can clearly understand the time.

**Days of the week**

| Standard | First Day of Each Week | Applicable Region |
| --- | --- | --- |
| ISO | Monday | Eurasia |
| North America | Sunday | American continent |
| Islam | Saturday | Middle East |

**Length units**

Only the United States, Liberia, and Myanmar use imperial units (miles, inches, gallons, and ounces). Other countries or regions use the international unit system, that is, the metric system. Hong Kong (China) and Canada use both of them.

**Temperature units**

Most countries in the world, including China, use Celsius. Only the following five countries use Fahrenheit: Bahamas, Belize, Cayman Islands (British overseas territory), Palau, the United States and its unincorporated organized territories (Puerto Rico, Guam, and Virgin Islands of the United States).

**Currencies**

Use the standard API to localize the currencies in a specific language.

**Intellectual property rights**

Verify all trademark statements with the marketing department before a product goes international to determine the intellectual property rights and market licenses required for local operations.
