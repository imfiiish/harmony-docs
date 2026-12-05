---
title: "News and Reading Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples4-0000001746657290
fileName: responsive-design-examples4-0000001746657290
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-04 01:57:40"
---
# News and Reading Applications

News and reading applications are essentially about information aggregation. Typical scenarios for such applications are about the design of the home page, details page, and novel reading page. On wide-screen devices, the home page needs to be adapted to the extended layout or repetition layout to ensure higher browsing efficiency. The left-right layout can be used for the details page to implement commenting while browsing, offering users a more comfortable reading experience. The novel reading page should automatically adjust its layout based on the screen size to ensure user reading experience across various devices.

#### News Applications

#### Home Page

**Responsive layout**

You are advised leveraging the advantages of wide-screen devices to display more content of the news feed page and offer better wide-screen browsing experience by employing the extended layout, repetition layout, or waterfall layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095733.36945107278306175878097157376016:50001231000000:2800:EA8684C3A8BDD12D4C86477DB913229BC4B31FFEA8559F2A955630229DCB6B99.jpg)

For details, see [Home Page Recommendations](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-news-read#section14315171817575).

**News on the top**: Use the orientation layout to move the news below to the right, and add one column (display in two columns for foldable devices and three columns for tablets) to the top of the screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095734.06112040010311716528947411472167:50001231000000:2800:391A12537D41E3AAEACACD051D66A6CB095AE08F9889E0A1F4A49A9237EDDBA3.jpg)

**News card with a large image**:

Paradigm 1: Use the extended layout with the image aspect ratio adapting to the screen size and more cards displayed.

Paradigm 2: Use the magazine-based cards to directly display the news title and summary on foldable devices. More wide cards can be displayed on tablets.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095734.22279186917250070635754866700414:50001231000000:2800:BDAD914E2442B6BFBC862CF72D8A3CF525490E7ABB9C7AA055B11861CA7E8E34.jpg)

**Text-above-image card**: The original layout is retained on foldable devices, and the repetition layout is used on tablets and wider devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095734.32062800844242604456733711244266:50001231000000:2800:4DD0B345CDBF2A6A8E7D6218C2A27747BC0B854A33ED828F2711E607D19D306B.jpg)

**Left text and right image card**: Information is displayed in a single column on bar phones while in repetition layout on foldable devices and tablets.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095734.17877632038283257457957412964581:50001231000000:2800:FFD10CBA8576542C064B19AB6625071B373F8A210F6592B301F7DF50886411B6.jpg)

**Vertical video card**: For cards displayed in the left image and right text style on bar phones, the layout expands to show more columns on foldable devices and tablets.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095734.34386961863428060775955801653611:50001231000000:2800:0569AA97F725100FC39075580FB70AE80FEA132899B0AE924D8120ED9D0C7712.jpg)

**Long video news**:

Paradigm 1: Display long video news cards in two columns on foldable devices and three columns on tablets to ensure the screen space utilization.

Paradigm 2: Use the orientation layout and add an abstract to the card on large screens to automatically switch from the up-down structure to the left-right structure.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095735.16673463888897298895677336369922:50001231000000:2800:387FC1B02F43133488534D65E1E8CD37190FB2564787D5985B082818E9B37E16.jpg)

**Horizontal swiping of short videos**: For the structure supporting horizontal swiping of short videos, you are advised using the extended layout to display more short videos on a larger screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095735.47536195705890476059658666569092:50001231000000:2800:777B9EFE45CADE49F5FF49130807CF1D82D67412D10FD2243DEA4CB13472E742.jpg)

**Innovative layout**

**List-to-waterfall layout**

The layout of an image-text list on bar phones, in the text-above-image or left text and right image style, is switched to the waterfall layout on foldable devices and tablets.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095735.19901378247640466449998044750289:50001231000000:2800:5442E7593C15E0F1B090E3478F0EC95274551CEB9C6A82A6F49FAD14B880EB70.jpg)

For details, see [Featured News](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-news-read#section195858247711).

**List-to-grid layout**

News in the list structure on bar phones is switched to the grid layout on wide-screen devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095735.42504279251967110712319053249544:50001231000000:2800:8BE9DCF3778D5F96962CAFF36F51E7EC3C8428C24B1272E7303EDA1519467017.jpg)

**Full-screen-to-waterfall layout**

Swiping through news is a new type of news reading mode that has emerged in recent years, allowing users to read news in an immersive manner. However, on wide-screen devices, directly enlarging images can lead to excessively tall images and too little information displayed on a single screen. In such scenarios, the news is automatically switched from the full-screen mode on bar phones to the waterfall layout on wide-screen devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095736.11661208087980860742059223853733:50001231000000:2800:BEAB5634A20BBF466DAC31D16304542F06B8E0783FFEDE858F8F42A5043D27CC.jpg)

For details, see [News Browsing](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-news-read#section16811756205811).

#### News Details Page

**Commenting while viewing**

When users read news details, the images and text are displayed in full-screen mode by default to ensure immersive reading experience. You must design moderate margins on both sides to avoid blanks left on the left and right sides of the images and text. To ensure a higher screen space usage, it is recommended that the comment area be moved to the right of the news through the orientation layout to implement commenting while viewing. It is recommended that you allow users to manually switch the layout to offer a more free news reading experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095736.34447700980249028736810705782763:50001231000000:2800:5AC3657FE4D662CFCDDB3BD82544FFA75D2EDB37D816E6A345DD04EE8C49BA90.jpg)

It is recommended that the width ratio of the text to the comment be about 6:4 on foldable devices and that the width of the comment area on the right be fixed at 480 vp on tablets or devices with a larger screen.

The following is an example of switching the layout using buttons:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095737.83641273928675748905346586943251:50001231000000:2800:200677067184FC6851BE93907ABA2D1AB83E4FA3878D5056D50C205FD9B1306D.jpg)

The following is an example of displaying more relevant content below comments with the comment content taking up a small portion of the display area:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095737.45946167259916514443959404613846:50001231000000:2800:FBD043E784A77A2C4A49D53EA2219CACC2BBD97071398FC0CC6577BE0E864AD1.jpg)

On foldable devices and tablets, vertical or square images are often displayed incompletely on one screen because they are too high, which severely affects the browsing efficiency. In this case, it is recommended that the vertical image height be about 0.6 times the screen height (except for ultra-long images).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095737.23973291232952828737117434735556:50001231000000:2800:8F0CCEA2154492EE197D0F390CCAC884C2AB255669B878E35990A5EF029510C4.jpg)

For details, see [News Details](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-news-read#section14945393581).

**Immersive browsing**

On the news details page, it is recommended that news application interfaces support the functionality of hiding the title bar and toolbar upon swiping up and displaying them upon swiping down or after a certain period of time for a more immersive browsing experience.

**Font size adjustment**

To meet the requirements of different user groups on the font size and browsing efficiency, it is recommended that news applications allow users to adjust the font size with pinch gestures.

#### Reading Applications

During reading application development, it is crucial to prioritize multi-device compatibility and deliver a comfortable, convenient reading experience. You should identify the most suitable layout solutions for each page scenario to optimize the user experience across all devices.

#### Bookshelf

**Repetition layout**

The bookshelf is a common page within reading applications. Its layout and element sizes should adapt based on the screen size of different devices. For foldable devices and tablets, you are advised to employ the repetition layout to increase the number of books displayed per screen and accommodate more information.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095737.25131064296274499508178171986845:50001231000000:2800:F47A1DB6C67A4CA7BD187CB81A70010F2CC8F17B12032A878189B3D9E530E2A0.png)

**Immersive browsing**

For the book list browsing experience, you are advised to implement an immersive mode where the title bar and toolbar are hidden when the user swipes up, and reappear when the user swipes down or after a period of inactivity. This provides a more immersive, distraction-free viewing experience.

#### Book Synopsis

The synopsis provides a core overview of the book's content, helping readers quickly understand its theme, style, and plot. On foldable devices and tablets, consider a two-column layout for the synopsis (that is, left and right reading areas) to enhance reading efficiency.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095738.48326672194775904112090931700332:50001231000000:2800:86488A8DDD21C8EAC9D55C7C50A953FBC288AFAF6400098AAB937879430D11BD.png)

#### Reader

**Reader page**

As the screen widens, use a two-page layout for the content to prevent individual lines of text from becoming excessively long, which impedes readability.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095738.14875255422932008219881871578739:50001231000000:2800:18EBAAD87D29924B0390E180CA30AC159446CC0FCF11863B5563FC2C3FC05297.png)

On foldable devices, the reader should default to a two-page layout but must support a user-initiated manual switch to a single-page view. On tablets, the reader should maintain a persistent two-page layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095739.94020755715586898498371325363446:50001231000000:2800:71D027A3E3ABFF9529F5C63F9C4BF737E5A5DC9EEB7047B74FF0C549914910A8.png)

**Font size adjustment**

Text comfort is paramount in the reader. The reader view should support pinch-to-zoom gestures, allowing users to cycle through predefined font size levels for rapid adjustment.

#### Search

The presentation of search recommendations must adapt automatically across devices. For instance, on smartphones and foldable devices, search recommendations should be presented in a full-screen mode. On tablets, they should be displayed in a shallow window anchored directly below the search box.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095739.07286799735722050031019286292674:50001231000000:2800:6AFF2B169345DC00E73E2C85CBE777D42BBD3AA598CAF618262B9202D212B7D8.png)
