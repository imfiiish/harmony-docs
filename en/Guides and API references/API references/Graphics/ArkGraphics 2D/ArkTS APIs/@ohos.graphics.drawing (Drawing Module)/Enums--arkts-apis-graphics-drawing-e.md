---
title: "Enums"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-e
fileName: arkts-apis-graphics-drawing-e
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > ArkTS APIs > @ohos.graphics.drawing (Drawing Module)"
updated: "2026-12-02 11:53:47"
---
# Enums

- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- This module uses the physical pixel unit, px.
- The module operates under a single-threaded model. The caller needs to manage thread safety and context state transitions.

#### BlendMode

Enumerates the blend modes. A blend mode combines two colors (source color and destination color) in a specific way to create a new color. This is commonly used in graphics operations like overlaying, filtering, and masking. The blending process applies the same logic to the red, green, and blue color channels separately. The alpha channel, however, is handled according to the specific definitions of each blend mode.

For brevity, the following abbreviations are used:

s: source; d: destination; sa: source alpha; da: destination alpha.

The following abbreviations are used in the calculation result:

**r**: used when the calculation method is the same for the four channels (alpha, red, green, and blue channels). **ra**: used when only the alpha channel is manipulated. **rc**: used when the other three color channels are manipulated.

The table below shows the effect of each blend mode, where the yellow rectangle is the source and the blue circle is the destination.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description | Diagram |
| --- | --- | --- | --- |
| CLEAR | 0 | Clear mode, r = 0, set to fully transparent. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/_ZVm_XwIRLaN_5PdzQs5uQ/en-us_image_0000002800112332.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0040A899B4DB96BD435ABBB3F11401D1E1629C8D8C3118466002645507891DE) |
| SRC | 1 | r = s, all four channels of the result are equal to the four channels of the source, that is, the result equals the source. Replaces the destination pixel with the source pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/EJ3slNeoRTiksQM9tIhCfQ/en-us_image_0000002828552225.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CDA0128F4436217DB89C35840AD159B27DD6625E170874CADD11B92A3559F49) |
| DST | 2 | r = d, all four channels of the result are equal to the four channels of the destination, that is, the result equals the destination. Keeps the destination pixel unchanged. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/pz4EFDw0TK6syUZUEmWyMQ/en-us_image_0000002828672159.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7561CF9D5A4500047C3E9A6C1642A26D8DB11C17B1788E5C0E36664FCB2DF6A) |
| SRC_OVER | 3 | r = s + (1 - sa) * d, draws the source pixel above the destination pixel, taking into account the opacity of the source pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/mubdiW9uQ3WqAXJ0dTuYlA/en-us_image_0000002800272270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AFD55CDB69CC3D06D94AF5E9949EED59DA654B42CC9C92930850E95C4BD92EA) |
| DST_OVER | 4 | r = d + (1 - da) * s, draws the destination pixel above the source pixel, taking into account the opacity of the destination pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/pM-AHnazTR6I5RwV1RT4bg/en-us_image_0000002800112334.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFB5A283DCE9B7E7BA66AC2480EB3272167E9037175575456BFBC43D0744F038) |
| SRC_IN | 5 | r = s * da, keeps only the intersection of the source pixel and the opaque part of the destination. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/_4lvsTeaQfiIyjxRQezmsw/en-us_image_0000002828552227.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=36A34F00C6EF5F172EED13F7677D357EAA88FD00EA4ED5BB6F77EC38C2F194CE) |
| DST_IN | 6 | r = d * sa, keeps only the intersection of the destination pixel and the opaque part of the source. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/ImnoJxnTQKSoSpfbl6BuPw/en-us_image_0000002828672161.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D2AE03B76AF6ABD4ED66B393F72F2F4D4172FD4A0931345686B21DA712BD2D1) |
| SRC_OUT | 7 | r = s * (1 - da), keeps the part of the source pixel that does not overlap the destination. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/b-HMpt7nTkuZcjyLXKZLOg/en-us_image_0000002800272272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=660CD497A74820310B305C59901A6BF80799C798EACB861A874480B23FD2DB6F) |
| DST_OUT | 8 | r = d * (1 - sa), keeps the part of the destination pixel that does not overlap the source. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Gmt3kfQVT9WCP7nDp-M1aQ/en-us_image_0000002800112336.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=400E21B7D6B7A74B4DEF028D9E2D7D9C5F26984A8E1F8BB6D584FB9D83D5B889) |
| SRC_ATOP | 9 | r = s * da + d * (1 - sa), the source pixel covers the destination pixel, and the source pixel is displayed only on the opaque part of the destination. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/S_oGvmDjT8aJFmxExa3C4Q/en-us_image_0000002828552229.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4EB33AE4E85CBD242E7E20CD7743CCB87BEFE58A308C65A2BC0916FBF997BD5) |
| DST_ATOP | 10 | r = d * sa + s * (1 - da), the destination pixel covers the source pixel, and the destination pixel is displayed only on the opaque part of the source. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Y5mQoEOHSR-tpdk3cX31lQ/en-us_image_0000002828672163.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=18AD4F58815F3F2F39F23463F966B091112EF8D8A66CE753CF8DFF0C22E99E4C) |
| XOR | 11 | r = s * (1 - da) + d * (1 - sa), displays only the non-overlapping parts of the source pixel and the destination pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/aBYTxyvAQSmfp4y7CAJrGA/en-us_image_0000002800272274.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=00C834B727C6E4AA2ACA5D5C914982BD0F4BC20137FBF711B035A9C70872B747) |
| PLUS | 12 | r = min(s + d, 1), adds the color values of the source and destination pixels. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/33t4B4qMSFm2sdNVzPOf4Q/en-us_image_0000002800112338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E059CEBEF453D3127882D992AAFFAF81506FFF9D63B9B9E64AE5CF42D299FC9) |
| MODULATE | 13 | r = s * d, multiplies the color values of the source and destination pixels. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/5zY81fILSwqRntFtOAeVrw/en-us_image_0000002828552231.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=898093983A7C4CA10B09A495C19A63323AE4CC1B0CA9C26E86E4679E77E0B724) |
| SCREEN | 14 | Screen mode, r = s + d - s * d, inverts the color values of the source and destination pixels, multiplies them, and then inverts the result again, which is usually brighter. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/d5Xop0S5R3OQAbc8O5017g/en-us_image_0000002828672165.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=21E95C491E68D93158A27C1785CD687C380E33C798D1560306694C4F2DDDAE7E) |
| OVERLAY | 15 | Overlay mode, selectively applies the MULTIPLY or SCREEN mode according to the brightness of the destination pixel to enhance contrast. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/eQSfVcWaRPG3BaWLNkMEjA/en-us_image_0000002800272276.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=78BD7FCD677C036DAA63DC9CBE5488C1AA788D02CD947BC7221920368D60211C) |
| DARKEN | 16 | Darken mode, rc = s + d - max(s * da, d * sa), ra = s + (1 - sa) * d, takes the darker color value of the source and destination pixels. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/NsnnfXz_TQOqZitv9c0YHQ/en-us_image_0000002800112340.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE56ED6D9432836F115AA1E7F5D627F42AD812401ED124F517CB779416C7EF97) |
| LIGHTEN | 17 | Lighten mode, rc = s + d - min(s * da, d * sa), ra = s + (1 - sa) * d, takes the lighter color value of the source and destination pixels. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/iJ1jVsT6TbSe18Xv2Y1P_w/en-us_image_0000002828552233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=248162678464CB6604B0F719B6FCA4C39F82F969CF22F9FAEA2F98403DF0C579) |
| COLOR_DODGE | 18 | Color dodge mode, brightens the destination pixel to reflect the source pixel by reducing the contrast. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/0pyIx1n1TpeEOYkVAqVc0w/en-us_image_0000002828672167.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=9778FAEF04D4E3F06B8E42DF513D329027787DF8EE9E8726AD8808A7F84DC410) |
| COLOR_BURN | 19 | Color burn mode, darkens the destination pixel to reflect the source pixel by increasing the contrast. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/JgKD0zduRVqFHiqtzHP12w/en-us_image_0000002800272278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=C72668685E2D76FF72B77869CCF449836897CFD97CE148861FF58D8572564A9D) |
| HARD_LIGHT | 20 | Hard light mode, selectively applies the MULTIPLY or SCREEN mode according to the brightness of the source pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/xPqGWxjETz2GFkbCqwwMVg/en-us_image_0000002800112342.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=035A274B782DBD64A09DE1C63FD39DA626CA157F3BB61A7BC92FF74452B71925) |
| SOFT_LIGHT | 21 | Soft light mode, softly brightens or darkens the destination pixel according to the brightness of the source pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/uDdh6cKdTueHCNQRvKso2A/en-us_image_0000002828552235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B25B3D6F41499EB3C07C0720232890C847D68D1B74371A20F95FB71BE2898DD) |
| DIFFERENCE | 22 | Difference mode, rc = s + d - 2 * (min(s * da, d * sa)), ra = s + (1 - sa) * d, calculates the difference between the color values of the source and destination pixels. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/QWRZe-9vRUuo2CzrbljodA/en-us_image_0000002828672169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=746091AADA84210DC5777AA1BC3240DE314091FE0917FBCB176F5B57CE88699A) |
| EXCLUSION | 23 | Exclusion mode, rc = s + d - 2 * (s * d), ra = s + (1 - sa) * d, similar to DIFFERENCE but with lower contrast. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/dQIjVv5xQpak7u3Mm3atpA/en-us_image_0000002800272280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=62D1CE24EE8D7910C181DFEFD772EC4EB8245EE03800811F9B661DE4D383BA16) |
| MULTIPLY | 24 | Multiply mode, r = s * (1 - da) + d * (1 - sa) + s * d, multiplies the color values of the source and destination pixels, and the result is usually darker. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/geRl_jFRTO-Wxaz9KU3C2g/en-us_image_0000002800112344.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FA27377B32F2E03D2476E1144028AC293C94B6CC4BADABD320A17DAA1D61984) |
| HUE | 25 | Hue mode, uses the hue of the source pixel and the saturation and luminosity of the destination pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/XtlG6f-BRPeQLzrdk-FPEg/en-us_image_0000002828552237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=79B898666EB68520EFF4FD8A4473ED0A5A1285E7B5401FD6245580DEE75A3213) |
| SATURATION | 26 | Saturation mode, uses the saturation of the source pixel and the hue and luminosity of the destination pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/FnLTz_ESTUaopFnHWSop3A/en-us_image_0000002828672171.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB5D6C49E5C4E885CBCE9A794404A7E3B71BC955EA63B3854DEF4D6FDA6F0DB1) |
| COLOR | 27 | Color mode, uses the hue and saturation of the source pixel and the luminosity of the destination pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/ZioAFAqgRkKl00Zol0z8bw/en-us_image_0000002800272282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=E922D34519154EF4B64A018F21400CC81703B5DFC0215CD8AA79A8325EC243BA) |
| LUMINOSITY | 28 | Luminosity mode, uses the luminosity of the source pixel and the hue and saturation of the destination pixel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/H0Rj3EjbRva_hRWB-UAnjQ/en-us_image_0000002800112346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=684ED09432266DCDD8105186D1628B3240A05A33A634AE170DD81EEBA78CB04E) |

#### PathMeasureMatrixFlags12+

Enumerates the matrix information dimensions in path measurement, commonly used in animation scenarios where an object moves along a path. The position matrix contains the coordinate translation information of a point on the path; the tangent matrix contains the rotation transformation information of the tangent direction at a point on the path; the position and tangent matrix contains both position and tangent information, providing complete path geometry information.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| GET_POSITION_MATRIX | 0 | Matrix corresponding to the position information. |
| GET_TANGENT_MATRIX | 1 | Matrix corresponding to the tangent information. |
| GET_POSITION_AND_TANGENT_MATRIX | 2 | Matrix corresponding to the position and tangent information. |

#### SrcRectConstraint12+

Enumerates the source rectangle constraint types, used to specify whether to restrict the sampling range (the range from which image pixels are read) to the source rectangle area when drawing an image on a canvas.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| STRICT | 0 | The sampling range is strictly confined to the source rectangle, resulting in a slow sampling speed. |
| FAST | 1 | The sampling range is not limited to the source rectangle and can extend beyond it, allowing for a high sampling speed. |

#### ShadowFlag12+

Enumerates the shadow drawing behaviors.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No shadow effect is used. |
| TRANSPARENT_OCCLUDER | 1 | The occluder is translucent. |
| GEOMETRIC_ONLY | 2 | Only the geometric shadow effect is used. |
| ALL | 3 | Shadow effects are combined, including the translucent occluder and geometric shadow. |

#### PathOp12+

Enumerates the path operation types. It is often used in path combination and clipping scenarios.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| DIFFERENCE | 0 | Difference operation. Retains the areas of the first path that do not overlap with the second path. Applicable to scenarios where certain areas need to be subtracted from a path. |
| INTERSECT | 1 | Intersection operation. Retains the overlapping areas of the two paths. Applicable to scenarios where the intersection of paths needs to be obtained. |
| UNION | 2 | Union operation. Merges all areas of the two paths. Applicable to scenarios where multiple paths need to be merged. |
| XOR | 3 | Exclusive OR operation. Retains the non-overlapping areas of the two paths. Applicable to scenarios where the non-overlapping parts of paths need to be obtained. |
| REVERSE_DIFFERENCE | 4 | Reverse difference operation. Retains the areas of the second path that do not overlap with the first path. Applicable to scenarios where areas need to be subtracted from a path in reverse. |

#### PathIteratorVerb18+

Enumerates the path operation types contained in an iterator, which can be used to read the operation instructions of a path. It is commonly used in scenarios that require parsing the path composition, such as path analysis, path transformation, and path animation.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| MOVE | 0 | Sets the start point. |
| LINE | 1 | Adds a line segment. |
| QUAD | 2 | Adds a quadratic Bezier curve for smooth transitions. |
| CONIC | 3 | Adds a conic curve. |
| CUBIC | 4 | Adds a cubic Bezier curve for smooth transitions. |
| CLOSE | 5 | Closes a path. |
| DONE | CLOSE + 1 | The path setting is complete. |

#### TextEncoding

Enumerates the text encoding types.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| TEXT_ENCODING_UTF8 | 0 | UTF-8 or ASCII encoding. UTF-8 uses 1 to 4 bytes to represent a character, and ASCII uses 1 byte to represent a character. |
| TEXT_ENCODING_UTF16 | 1 | Uses 2 bytes to represent most Unicode characters. |
| TEXT_ENCODING_UTF32 | 2 | Uses 4 bytes to represent all Unicode characters. |
| TEXT_ENCODING_GLYPH_ID | 3 | Two bytes are used to indicate the glyph index. |

#### ClipOp12+

Enumerates the canvas clipping modes.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description | Diagram |
| --- | --- | --- | --- |
| DIFFERENCE | 0 | Clips a specified area. That is, the difference set is obtained. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/3M42MT5jQhC-iSh9w-RyEQ/en-us_image_0000002828552239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B09217CF10B4128CC28A227A8BA58B9E69664D6CCD4F24A59EE9F45DBB7A4E5) |
| INTERSECT | 1 | Retains a specified area. That is, the intersection is obtained. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/F1mxUo9STBCe6Hgrcs9iSw/en-us_image_0000002828672173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=63C46BD488197C0B825EC39505B743E4E313A2D18F50332F522D306794ACC4C4) |

The diagrams show the result of cropping a circle based on different enumerated values after a rectangle is cropped in INTERSECT mode. The green area is the final area obtained.

#### FilterMode12+

Enumerates the filter modes.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| FILTER_MODE_NEAREST | 0 | Nearest filter mode, which uses the nearest pixel for sampling. |
| FILTER_MODE_LINEAR | 1 | Linear filter mode, which uses the weighted average of surrounding pixels for sampling. |

#### PathDirection12+

Enumerates the directions of a closed contour.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| CLOCKWISE | 0 | Adds a closed contour clockwise. |
| COUNTER_CLOCKWISE | 1 | Adds a closed contour counterclockwise. |

#### PathFillType12+

Enumerates the fill types of a path.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| WINDING | 0 | Specifies that "inside" is computed by a non-zero sum of signed edge crossings. Specifically, draws a point and emits a ray in any direction. A count is used to record the number of intersection points of the ray and path, and the initial count is 0. When encountering a clockwise intersection point (the path passes from the left to the right of the ray), the count increases by 1. When encountering a counterclockwise intersection point (the path passes from the right to the left of the ray), the count decreases by 1. If the final count is not 0, the point is inside the path and needs to be colored. If the final count is 0, the point is not colored. |
| EVEN_ODD | 1 | Specifies that "inside" is computed by an odd number of edge crossings. Specifically, draws a point and emits a ray in any direction. If the number of intersection points of the ray and path is an odd number, the point is considered to be inside the path and needs to be colored. If the number is an even number, the point is not colored. |
| INVERSE_WINDING | 2 | The inverse of the WINDING fill rule. If the final count is not 0, the point is considered inside the path and is not filled; if the count is 0, the point is filled. |
| INVERSE_EVEN_ODD | 3 | The inverse of the EVEN_ODD fill rule. If the count of times the ray intersects the path is odd, the point is considered inside the path and is not filled; if the count is even, the point is filled. |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/FJiMgBk9SQ6L7EnXPLpKFg/en-us_image_0000002800272284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDF9F1500AEBDE43484C6008F6F31F648B0001F860A5FDEBA0A4FB489DF9AEBD)

As shown in the figure, the ring is the path, the arrow indicates the direction of the path, p is an arbitrary point in the area, the blue line is the ray starting from point p, and the black arrow indicates the result of filling the path with blue under the corresponding fill rule. Under the WINDING fill rule, the number of intersections between the ray and the path is 2, which is not 0, so point p is filled; under the EVEN_ODD fill rule, the number of intersections between the ray and the path is 2, which is an even number, so point p is not filled.

#### PointMode12+

Enumerates the ways of drawing an array of points.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| POINTS | 0 | Draws each point separately. |
| LINES | 1 | Draws every two points as a line segment. |
| POLYGON | 2 | Draws an array of points as an open polygon. |

#### FontEdging12+

Enumerates the font edging types.

FontEdging does not support bitmap fonts (such as dot-matrix fonts and emoji).

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| ALIAS | 0 | No anti-aliasing processing is used. |
| ANTI_ALIAS | 1 | Uses anti-aliasing to smooth the jagged edges. |
| SUBPIXEL_ANTI_ALIAS | 2 | Uses sub-pixel anti-aliasing to provide a smoother effect for jagged edges. |

#### FontHinting12+

Enumerates the font hinting types.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No font hinting is used. |
| SLIGHT | 1 | Slight font hinting is used to improve contrast. |
| NORMAL | 2 | Normal font hinting is used to improve contrast. |
| FULL | 3 | Full font hinting is used to improve contrast. |

#### FontMetricsFlags12+

Enumerates the font measurement flags, which indicate whether the data of each field in the font metrics is valid. It is commonly used in scenarios that require obtaining detailed font measurement information, such as precise text layout and custom text rendering.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| UNDERLINE_THICKNESS_VALID | 1 << 0 | Indicates that the underlineThickness (underline thickness) field in the [FontMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#fontmetrics) struct is valid. |
| UNDERLINE_POSITION_VALID | 1 << 1 | The **underlinePosition** field is valid. |
| STRIKETHROUGH_THICKNESS_VALID | 1 << 2 | Indicates that the strikethroughThickness (strikethrough thickness) field in the [FontMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#fontmetrics) struct is valid. |
| STRIKETHROUGH_POSITION_VALID | 1 << 3 | Indicates that the strikethroughPosition (strikethrough position) field in the [FontMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#fontmetrics) struct is valid. |
| BOUNDS_INVALID | 1 << 4 | The boundary measurement values (such as **top**, **bottom**, **xMin**, and **xMax**) are invalid. |

#### RectType12+

Enumerates the rectangle types used to fill the lattices, used to specify the fill mode of each rectangle area when drawing an image by segmentation. Used only in [Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice).

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | Draws an image into the lattice. |
| TRANSPARENT | 1 | Sets the lattice to transparent. |
| FIXEDCOLOR | 2 | Draws the colors in the **fColors** array in [Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice) into a lattice. |

#### PathDashStyle18+

Enumerates the drawing styles for path effects.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| TRANSLATE | 0 | Translates only, not rotating with the path. |
| ROTATE | 1 | Rotates with the path. |
| MORPH | 2 | Rotates with the path and stretches or compresses at turns to enhance smoothness. |

#### TileMode12+

Enumerates the tile modes of the shader effect.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| CLAMP | 0 | Replicates the edge color if the shader effect draws outside of its original boundary. |
| REPEAT | 1 | Repeats the shader effect in both horizontal and vertical directions. |
| MIRROR | 2 | Repeats the shader effect in both horizontal and vertical directions, alternating mirror images. |
| DECAL | 3 | Renders the shader effect only within the original boundary. |

#### JoinStyle12+

Enumerates the join styles of a pen. The join style defines the shape of the joints of a polyline segment drawn by the pen.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description | Diagram |
| --- | --- | --- | --- |
| MITER_JOIN | 0 | The corner type is a miter. If the angle of the polyline is small, the miter is long and must be limited by the miter limit. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/yucrLyFTRHed9ofgozoaGw/en-us_image_0000002800112348.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F5396B65B0DA38A2EDBB38F98DD879FE7EB781B038F6FD295A62114DA19B385) |
| ROUND_JOIN | 1 | The corner type is round. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/1AE-ZjN0TCKj3L6nREuyUQ/en-us_image_0000002828552241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=59124FAD028EB33502EDF730625B55C7AC4059CBCFEA031A506BF5C507B0B18D) |
| BEVEL_JOIN | 2 | The corner type is bevel. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/sFl-576ESnSzjpF5Lo3X_w/en-us_image_0000002828672175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CB0C61B866702A230161C650D3A6BEAECF6A0291771239C68D142A5CCA48E15) |

#### CapStyle12+

Enumerates the cap styles of a pen. The cap style defines the style of both ends of a line segment drawn by the pen.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description | Diagram |
| --- | --- | --- | --- |
| FLAT_CAP | 0 | No line cap style is applied; the line is cut off squarely at the head and tail endpoints. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/DvayJiJ8TTyfarJ8L7g6Og/en-us_image_0000002800272286.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=A75ADC89679715E63FA39196D886DB0C3B2CCD63EB4633CCAA7F86F7541B78D4) |
| SQUARE_CAP | 1 | The line cap style is a square. A square is added at the head and tail endpoints of the line. The square has the same width as the line segment and a height equal to half the line width. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/r6JGPtSORy21xj7sX651fw/en-us_image_0000002800112350.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=E348F05CA699C0C8226A98CA1B0FA92F4313C7C28CF2C58EBDFBF5A46F2654D0) |
| ROUND_CAP | 2 | The line cap style is an arc. A semicircular arc is added at the head and tail endpoints of the line. The diameter of the semicircle is the same as the line segment width. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ADs-g-eaQF6DITSEqL0ELg/en-us_image_0000002828552243.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BBCDBEB94DEC1353706094096522A768037B03B67F109246777866D46F1A4B6) |

#### BlurType12+

Enumerates the operation types in mask filter blur. A mask is used to define the drawable area of an image, and a filter is used to apply visual effects such as blur. This enumeration controls how the blur effect is applied to the area defined by the mask.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description | Diagram |
| --- | --- | --- | --- |
| NORMAL | 0 | Full blur. Both the outer edge and the inner solid area are blurred. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/OyduilWzSseJ32iTwh0CJw/en-us_image_0000002828672177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=8494A34BC1F7DC7512559522F155F334118A48195165870F61E42B1847A61E39) |
| SOLID | 1 | The inner solid area remains unchanged, and only the outer edge is blurred. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/f1iW_-3iTNG8FVDCOQH7eA/en-us_image_0000002800272288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACCFD2B15611706951341D601411FC8D02DB6B899DCCA6C1ADC7DF43990FAF83) |
| OUTER | 2 | Only the outer edge is blurred, and the inner solid area is fully transparent. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/e4u7yBX4TvagG4qz9_xZJA/en-us_image_0000002800112352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=B55D18343F8E300A7F67BA84A77735F02A519719EEAE7B1887ED6275F8240035) |
| INNER | 3 | Only the inner solid area is blurred, and the outer edge remains clear. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/VAH2isAYQNm_4JkHjttpFw/en-us_image_0000002828552245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DD96FA502050790D282746463534E3C1E9698E4CBF5C056E4869F4C9A304CB6) |

#### ScaleToFit12+

Enumerates the modes of scaling a source rectangle into a destination rectangle.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| FILL_SCALE_TO_FIT | 0 | Scales the source rectangle to completely fill the destination rectangle, potentially changing the aspect ratio of the source rectangle. |
| START_SCALE_TO_FIT | 1 | Scales the source rectangle, preserving its aspect ratio, to align it to the upper left corner of the destination rectangle. |
| CENTER_SCALE_TO_FIT | 2 | Scales the source rectangle, preserving its aspect ratio, to align it to the center of the destination rectangle. |
| END_SCALE_TO_FIT | 3 | Scales the source rectangle, preserving its aspect ratio, to align it to the lower right corner of the destination rectangle. |

#### RegionOp12+

Enumerates the operations for combining two regions. It is commonly used in scenarios such as graphics editing and clipping area calculation that require combining multiple areas.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description | Diagram |
| --- | --- | --- | --- |
| DIFFERENCE | 0 | Subtraction of two areas, subtracting the second area from the first. Suitable for scenarios where a specific area needs to be clipped. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/-lLtdt8PRTm_jC33zNvlOg/en-us_image_0000002828672179.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DCA73892C4789625A29B17D187DD8192A97DAC3CEC5ADC5B45D2EAF62A27EC9) |
| INTERSECT | 1 | Intersection of two areas, retaining the overlapping part of the two areas. Suitable for scenarios where the common area needs to be obtained. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/2oBoDDGVQla3a5Y4zuFxRw/en-us_image_0000002800272290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D73F9FD5618F9ED4841ED90B0D1F046B64142345513DD931EBF1972CDE22AFF) |
| UNION | 2 | Union of two areas, merging all parts of the two areas. Suitable for scenarios where areas need to be merged. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/KyD7nT-JQSWDtfbNAkdR7A/en-us_image_0000002800112354.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9BB9DB2C0CE6BBE34E14C807BE9AC9ABDA59A968D3C35B920AF53A043293FF1) |
| XOR | 3 | XOR operation on two areas, retaining the non-overlapping parts of the two areas. Suitable for scenarios where the non-overlapping area needs to be obtained. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/VbbzP9CWQt236_N5NtMgnA/en-us_image_0000002828552247.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB4C731F086F3588051B9CC459FC7516ED1553C71866D540C0CEB8EDE366AE20) |
| REVERSE_DIFFERENCE | 4 | Reverse subtraction of two areas, subtracting the first area from the second. Suitable for scenarios where reverse clipping is needed. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/RxMbJ7bGQFicaF_SMbrd7g/en-us_image_0000002828672181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB86007104C88C97207756BEA81F73C9E0901B65FCFF07B7C8F00CDA0EAAAFD3) |
| REPLACE | 5 | Replacement of two areas, completely replacing the first area with the second. Suitable for scenarios where complete coverage is needed. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/FirNpZMtQ7GonkdBJmIFrg/en-us_image_0000002800272292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AECC64C3B4B51AB1381851A9791B669C1D58BF29115FD70D590AAA486999B55) |

The schematic diagram shows the result obtained by combining a red region with a blue region at different operation mode. The green region is the region obtained.

#### CornerPos12+

Enumerates the corner positions of a rounded rectangle.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description |
| --- | --- | --- |
| TOP_LEFT_POS | 0 | Top left corner of the rounded rectangle. |
| TOP_RIGHT_POS | 1 | Top right corner of the rounded rectangle. |
| BOTTOM_RIGHT_POS | 2 | Bottom right corner of the rounded rectangle. |
| BOTTOM_LEFT_POS | 3 | Bottom left corner of the rounded rectangle. |

#### VertexMode23+

Enumerates the connection modes for vertex drawing.

**System capability**: SystemCapability.Graphics.Drawing

| Name | Value | Description | Diagram |
| --- | --- | --- | --- |
| TRIANGLES_VERTEXMODE | 0 | Vertices are grouped into sets of three in order, each constituting an independent triangle. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/MKy3L5j5T4ekXshWZhAQkA/en-us_image_0000002800112356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=265ED2CC4507B0DDFDA1C0AECEBDF06A0D34598719119EEF72F95150FBF1A82A) |
| TRIANGLESSTRIP_VERTEXMODE | 1 | Consecutive triangles share an edge, which is efficient for continuous surfaces. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/3QWoZKV0RjmctDNP_3oVqA/en-us_image_0000002828552249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=63F7F69F6AC2DB8562601A641D23448C49F509D2206983E623A0124562ECE292) |
| TRIANGLESFAN_VERTEXMODE | 2 | All triangles share a single vertex. This mode is suitable for drawing circles or fan shapes. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/KVvxRd9LSs6BYYNh1vEFNA/en-us_image_0000002828672183.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6B252357C3128321F35FB8250D41ABF0E4474F2B6AB1CFF45A3305961E251C1) |
