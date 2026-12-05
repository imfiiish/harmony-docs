---
title: "Lightweight and Efficient"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-overview-0000001939183197
fileName: ux-guidelines-overview-0000001939183197
lang: en
section: "Design > App design > Atomic Service Design > Design Principles"
updated: "2025-10-31 09:28:39"
---
# Lightweight and Efficient

#### Clear Navigation and Entry

(1) Navigation should provide clear paths for users to know where they are, and where they will go during the navigation. It is recommended that you directly call the navigation component [AtomicServiceNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicenavigation) provided by atomic services. The following three styles are provided: plain text/graphic text, brand logo, and brand logo+name text.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172835.44684449171940747039128483369758:50001231000000:2800:D6658F785F8185797DDAC0E2C6353B1086FA28677791BA5FFFF30585C53DA2F3.png)

If you choose to design the navigation style by yourself, ensure that the navigation is simple and clear and avoid the following design:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172835.35043029348003189657878548338574:50001231000000:2800:C498DB300464D488EA017667BE1305EC3DA4BFE4001795ECE0232D822E6BAE12.png)

(2) The interaction behavior of the back key in the upper-left corner of the secondary page is defined as "back to the primary page" instead of "back to the previous page."

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172835.40672502551765184794044942706863:50001231000000:2800:45D2738A5816C4752BADE5270C20EE2A2FE71650B2A3521B5F5729DCFA30153E.png)

(3) Menubar, the atomic service capsule, is placed on the right of the title bar of all atomic service UIs. During UI design, it is recommended that you place elements in areas other than the right area of the title bar to avoid function conflicts. The information displayed in the title bar area must be concise and legible. Avoid placing function icons on the left of the atomic service capsule.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172836.44123680762134518239873680842129:50001231000000:2800:BB3F6B8154CB89769CB694A13AD536118C66507A3014909AC8152FBFAE161AA3.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172836.46184515710995062314220536818830:50001231000000:2800:BB96DCF3D3D11EACDF259D51B7B9E7F9F15438DFFCD5A3F591F9EF5A2C353878.png)

(4) The entries and exits of functions on each UI must be clear and stable. With the use of UI elements, users can clearly understand the UI level and current locations.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172836.29692232486782371760422767612321:50001231000000:2800:0C78EE4EB3E9C2BFE5F54EA3F3C4D27A50448AA60AB29F1B2A7F19EA6543816F.png)

#### Lightweight Architecture for Efficient Access

(1) Lightweight architecture: The information architecture of atomic services should be simple and lightweight, and only content that holds core value to users should be provided on the UI.

1. On level-1 pages, when using tabs at the bottom to organize content, you are not advised using multiple tabs on the top to classify content.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172836.05377150345404507837330018289830:50001231000000:2800:9668F394D72297D1A3677BE63D39B2532C4A0605C102DBAB9298EF429D6B8FAC.png)

2. The number of bottom tabs of an atomic service ranges from 2 to 5. If there are more than five tabs, you are advised re-organizing the atomic service information architecture. It is recommended that you directly call the bottom tab component [AtomicServiceTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-atomicservice-atomicservicetabs) provided by atomic services and customize the icon and text styles as required.

Operations icon configuration rule: Operations icons can be configured on the bottom tab page. A maximum of one icon operations position can be configured. If the number of bottom tabs is an odd number, the operations position must be located on the tab in the middle. If the number of bottom tabs is even, the operations slot can be placed on any tab.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172837.19270372556743440887464204246442:50001231000000:2800:695C987F347FDC26AA65D3D495F97F953D881AE4A25BFB982DAAC8EC46B2407C.png)

(2) Efficient function access: Key operations of core functions can be found on the home screen and are easy to operate.

When designing function operation entries that are easy to find, consider the following aspects to ensure usability and accessibility: whether there are prompts for complex operation entries and the difficulty of finding entries.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172837.67012561251698785077369970967117:50001231000000:2800:A3F28757E2DB24D4A068A9705D1C2265E6A4E2FF5A8637609B83BAF72F0E550B.png)

(3) Reasonable page hierarchy: The interface navigation relationships and transition effects adhere to hierarchical logic, with minimal interface jumps for shallow-level operations.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172837.10553587421406677858095815018669:50001231000000:2800:FF2290D2E230D46FD1698F30D3B4FD3C4B0C3F76DD342AF1E116804F8DC2DAF6.png)

#### Intuitive Interactions and Meeting Expectations

(1) Following the basic interactions and gestures, for example, swiping left or right from the screen edge to return or exit.

(2) Reasonableness of operations:

1. Follow the basic interactions and gestures. Swiping left or right from the screen edge to return or exit.

2. Real-time visible feedback must be provided for any operation to ensure status, change, and content visibility.

3. Design simple and easy-to-understand operations instead of operations that require users to rely on inference to complete.

4. Design in line with the user's mental model and ensure that the behavior and purpose of interactive components match user cognition.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172837.19671313385100565024547103279571:50001231000000:2800:3017F84F3CA24A817E1A9C77E014E22D310B327BCFE5C7D2886B19B640390CBD.png)

(3) Easy to understand: The icons and prompt messages on the UI must be easy to comprehend, being intuitively clear at a glance.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172838.27579076810343139253036672806059:50001231000000:2800:8367F51DC4CA5314EDBF580EF042800C3D9170211DE3EEC8150426C6C5933E0D.png)

(4) Experience continuity: The main process should not be interrupted by dialog boxes or page redirections.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172838.56857576512295602421159813993646:50001231000000:2800:70D4F51A141CA5463788FE84B1A45C4E178D35F882B50D37459956E4FFE80993.png)

#### Fault-Tolerance and Fool-proofing to Eliminate Ambiguity

(1) Provide easy-to-learn guidance and prompts for users to reduce the operation failures.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172838.47286154655567378866371279209992:50001231000000:2800:18BD2D2A4E3844D4A8E04A97C520ACDF6FE70DA37DDDA765E56B2278F4EBEDD9.png)

(2) If an error is inevitable, provide a solution in addition to notifying the operation failure. For example, if no network is available, instruct users to set the network. If the content fails to be accessed, instruct users to touch the screen to try again.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172838.05101291040888304730321234725365:50001231000000:2800:187DDE05084CC83F298EB47985FF04525B932D7745B863565A13EFD8BA6D3679.png)

(3) Any operation that requires user waiting can be paused or canceled.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172839.23776567854947058544000763694900:50001231000000:2800:597E74BE1C76C2A524A6AAFA7BA51ACDA9B418977428B010655C978D47953A90.png)

#### Friendly Expression and Easy to Understand

(1) Use natural languages that are easy to understand and avoid technical terms and uncommon abbreviations.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172839.56011718442366615897531845168616:50001231000000:2800:36FCC9C7609E638422779BD11BB22B9E26EA8BD1E21F97EAEE4BA9F2EEA2620A.png)

(2) For operations-oriented UIs, avoid inducing words to guide users to tap.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172839.06988097098120073008565568442990:50001231000000:2800:FE4B565DCB06376470D4BD37BE580F7B583B3EF41B7F362A141454D00AA1FF7C.png)

#### Timely Feedback to Ease Waiting

The duration for accessing and loading data must be as short as possible to avoid long-time waiting. When loading delays are unavoidable, timely feedback must be offered to alleviate users' wait-related stress.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172839.29201114174499579548024715133037:50001231000000:2800:51E37A852BFC46B9B1007B8C4EC95C2B8A05AEFB2F2FE5F74EF3F423E30303F4.png)
