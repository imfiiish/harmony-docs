---
title: "网页接入密码保险箱"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkweb-access-password-safe
fileName: arkweb-access-password-safe
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > 密码自动填充服务"
updated: "2026-11-30 07:14:09"
---
# 网页接入密码保险箱

网页中的登录表单，登录成功后，用户可将用户名和密码保存到系统密码保险箱中。再次打开该网页时，密码保险箱可以提供用户名、密码的自动填充。

#### 手机使用场景

以下以[https://developer.huawei.com/](https://developer.huawei.com/)网站为例：

1. 在网站中输入用户名、密码，登录成功后，ArkWeb会提示将用户名和密码保存到密码保险箱中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/r0P5x_C3RsCkuLwm2NWAsQ/zh-cn_image_0000002826631923.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEFE92F3A721A2DC7621696D8BE38BC2A0959E05C0739EDB565CEF31BA3987F2)
2. 再次打开相同的网站，点击用户名或者密码框中时，会弹出密码保险箱的填充提示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/N2XuzzhmSvSA_xwbYu1XLQ/zh-cn_image_0000002826511983.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=E838E5A6454861F7C6288F64AE8F306F8E7D7730FD5C040B9904CDD9271DE95A)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/r9SqLew7TziQSnAe-NDMXg/zh-cn_image_0000002798151984.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=56417D4B98F3C43FF548A9F98DF8CBF81F273F1DD91A815E0AE079E63151DD3E)
3. 可以选择提示框中的用户名，通过认证，就能直接在网页中填入之前保存的用户名、密码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/_ezCSumqTTOqRNFubs-2kg/zh-cn_image_0000002797992056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FF65C4108B7E9C0D23BA25EB36FFEDF566D56AF689A0066E152A3CFECE37628)
4. 点击“使用其他账号”，选择密码保险箱中保存的其他账号。认证后在网页中填入选择的用户名、密码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/I2w2whk4R_eio546S3JSMA/zh-cn_image_0000002826631925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B62979BBC2D79D7079555C70D046A2E14CA5F78FC2A6D3D5550D22705031F1A)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/FyZ231wHRRuSLH2MQS8chA/zh-cn_image_0000002826511985.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC061B68F0B39411823C4F53BFE6829AFB043DE84F1206CA92EEB4381CA60070)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/PkEtJEXzSQmDY5NcXDHhJw/zh-cn_image_0000002798151986.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDCB5F280C5C5C9CA9E34457E7452B0E62704E67898A067C810546FC2D7EB7CF)
5. 点击“手动输入”或者提示框之外的地方，会弹出小艺输入法，会提示可用于密码填充的用户名和钥匙图标。
  点击用户名可触发在网页中填入用户名、密码；点击钥匙图标，进入选择账号的界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/SNtpGgQxT0K8PIott2Jj_Q/zh-cn_image_0000002797992058.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=190FEE78963FA440E7992F8E1C5B0208AE0ACEBAC4E4008390C6BA8527E44341)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/hkjI4tqjRlSJPJeoW1CebQ/zh-cn_image_0000002826631927.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=E48DBB5F5A0A4CC2D1747DD0F9BD1D3804DDB5D805B99E1F17D7CBECB95F9DB4)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/GVjSVxA_T3GuDmhvu0xriQ/zh-cn_image_0000002826511987.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=99E3EB0146D0A95A8EA22E1D3A4AF0BA3C6C07314BEFAB403A710D4676603B0D)

#### 2in1使用场景

以下以[https://developer.huawei.com/](https://developer.huawei.com/)网站为例：

1. 在网站中输入用户名、密码，登录成功后，ArkWeb会提示将用户名和密码保存到密码保险箱中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/JEr6eOf0S9OztbsslBMpNg/zh-cn_image_0000002798151988.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=218C0FA6235F5F69068056243FE44F525258414B3BD021B468D542065735ABEC)
2. 再次打开相同的网站，点击用户名或者密码框中时，会弹出密码保险箱的下拉框。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/ONts58c2T_CtFCLsz_DvtQ/zh-cn_image_0000002797992060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA89ECC346FDDB78F391C53B5FD75881659E3F49B8C046B8EF22C5670D946225)
3. 选择下拉框中的用户名，通过认证，就能直接在网页中填入之前保存的用户名、密码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/RkdzLDlxQ7ekM7d_6yJP2g/zh-cn_image_0000002826631929.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF431C8D8B9A2C404EC1D707752CD2E4319A65A2016D4D6F260272EF1990EEA4)
4. 也可以点击下拉框中的“使用其他账号”，选择密码保险箱中保存的其他账号。认证后在网页中填入选择的用户名、密码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/6TJtzwJxRLakUO2R2hkYgQ/zh-cn_image_0000002826511989.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4FF3734EADBC1F4C8423EAEB589DB9616B6BFD9B290C7DBAF50CE18D22C1820)

#### 网页密码保存规格

1、ArkWeb依赖密码表单提交成功后，触发页面跳转到其他页面，才能触发密码保存。

2、Native应用通过ArkWeb实现H5登录，登录成功后请勿立即销毁ArkWeb实例，否则将无法提示密码保存。

#### 网页密码表单规格

ArkWeb使用Chromium智能算法，自动识别网页中的用户名、密码元素。算法对用户名、密码表单的设计，有一定的约束。

#### 推荐的密码登录表单

1. 使用静态的登录页面或登录表单元素，而不是通过js脚本在页面中动态插入<form>、<input>等表单元素。
2. 用户名密码输入框均使用<input>元素实现，并集成在同一个<form>内，默认可编辑，登录场景有且最多有一个type="password"类型的<input>元素。
3. 点击按钮触发登录，登录成功后，应当触发跳转到新的页面。
4. 用户名框携带autocomplete=“username”，携带id或name属性，并采用如下建议的值，便于算法推断用户名元素：
  ```
  const char* const kUsernameLatin[] = {
      "gatti",      "uzantonomo",   "solonanarana",    "nombredeusuario",
      "olumulo",    "nomenusoris",  "enwdefnyddiwr",   "nomdutilisateur",
      "lolowera",   "notandanafn",  "nomedeusuario",   "vartotojovardas",
      "username",   "ahanjirimara", "gebruikersnaam",  "numedeutilizator",
      "brugernavn", "benotzernumm", "jinalamtumiaji",  "erabiltzaileizena",
      "brukernavn", "benutzername", "sunanmaiamfani",  "foydalanuvchinomi",
      "mosebedisi", "kasutajanimi", "ainmcleachdaidh", "igamalomsebenzisi",
      "nomdusuari", "lomsebenzisi", "jenengpanganggo", "ingoakaiwhakamahi",
      "nomeutente", "namapengguna"};
  
  const char* const kUserLatin[] = {
      "user",   "wosuta",   "gebruiker",  "utilizator",
      "usor",   "notandi",  "gumagamit",  "vartotojas",
      "fammi",  "olumulo",  "maiamfani",  "cleachdaidh",
      "utent",  "pemakai",  "mpampiasa",  "umsebenzisi",
      "bruger", "usuario",  "panganggo",  "utilisateur",
      "bruker", "benotzer", "uporabnik",  "doutilizador",
      "numake", "benutzer", "covneegsiv", "erabiltzaile",
      "usuari", "kasutaja", "defnyddiwr", "kaiwhakamahi",
      "utente", "korisnik", "mosebedisi", "foydalanuvchi",
      "uzanto", "pengguna", "mushandisi"};
  
  const char* const kUsernameNonLatin[] = {
   "用户名", "کاتيجونالو", "用戶名", "የተጠቃሚስም",
   "логин", "اسمالمستخدم", "נאמען", "کاصارفکانام",
   "ユーザ名", "όνομα χρήστη", "brûkersnamme", "корисничкоиме",
   "nonitilizatè", "корисничкоиме", "ngaranpamaké", "ຊື່ຜູ້ໃຊ້",
   "användarnamn", "యూజర్పేరు", "korisničkoime", "пайдаланушыаты",
   "שםמשתמש", "ім'якористувача", "کارننوم", "хэрэглэгчийннэр",
   "nomedeusuário", "имяпользователя", "têntruynhập", "பயனர்பெயர்",
   "ainmúsáideora", "ชื่อผู้ใช้", "사용자이름", "імякарыстальніка", "lietotājvārds",
   "потребителскоиме", "uporabniškoime", "колдонуучунунаты", "kullanıcıadı",
   "පරිශීලකනාමය", "istifadəçiadı", "օգտագործողիանունը", "navêbikarhêner", "ಬಳಕೆದಾರಹೆಸರು",
   "emriipërdoruesit", "वापरकर्तानाव", "käyttäjätunnus", "વપરાશકર્તાનામ", "felhasználónév",
   "उपयोगकर्तानाम", "nazwaużytkownika", "ഉപയോക്തൃനാമം", "სახელი", "အသုံးပြုသူအမည်",
   "نامکاربری", "प्रयोगकर्तानाम", "uživatelskéjméno", "ব্যবহারকারীরনাম",
   "užívateľskémeno", "ឈ្មោះអ្នកប្រើប្រាស់"};
  
  const char* const kUserNonLatin[] = {
   "用户", "użytkownik", "tagatafaʻaaogā", "دکارونکيعکس",
   "用戶", "užívateľ", "корисник", "карыстальнік",
   "brûker", "kullanıcı", "истифода", "អ្នកប្រើ",
   "ọrụ", "ተጠቃሚ", "באַניצער", "хэрэглэгчийн",
   "يوزر", "istifadəçi", "ຜູ້ໃຊ້", "пользователь",
   "صارف", "meahoʻohana", "потребител", "वापरकर्ता",
   "uživatel", "ユーザー", "מִשׁתַמֵשׁ", "ผู้ใช้งาน",
   "사용자", "bikaranîvan", "колдонуучу", "વપરાશકર્તા",
   "përdorues", "ngườidùng", "корисникот", "उपयोगकर्ता",
   "itilizatè", "χρήστης", "користувач", "օգտվողիանձնագիրը",
   "használó", "faoiúsáideoir", "შესახებ", "ব্যবহারকারী",
   "lietotājs", "பயனர்", "ಬಳಕೆದಾರ", "ഉപയോക്താവ്",
   "کاربر", "యూజర్", "පරිශීලක", "प्रयोगकर्ता", "användare",
   "المستعمل", "пайдаланушы", "အသုံးပြုသူကို", "käyttäjä"};
  
  const char* const kTechnicalWords[] = {
      "uid",         "newtel",     "uaccount",   "regaccount",  "ureg",
      "loginid",     "laddress",   "accountreg", "regid",       "regname",
      "loginname",   "membername", "uname",      "ucreate",     "loginmail",
      "accountname", "umail",      "loginreg",   "accountid",   "loginaccount",
      "ulogin",      "regemail",   "newmobile",  "accountlogin"};
  
  const char* const kWeakWords[] = {"id", "login", "mail"};
  ```
5. 登录场景，密码框携带autocomplete=“current-password”。
6. 用户名框下面紧挨密码框，中间不要插入其他<input>元素（包括不可见的<input>）。
7. 静态页面中的用户名密码框不可见，则需要确保在静态页面中就存在，而不是跳转页面时插入密码表单。

【案例1】：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Qi87YSQaR1eEqz6d10aY2A/zh-cn_image_0000002798151990.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=DED497CAE1FC167C5114142E56A5390BA1D19C98E4C3AD793862F172623CE344)

【案例2】：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/7G0ekJxuTu2E_AiMSwbisg/zh-cn_image_0000002797992062.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=89578AA8A4716636D27F9CB764CC4033596AD055AC7ADD5B08608B1E5B7B39AB)

#### 不支持自动填充的密码登录表单类型

以下场景不会自动弹出账号密码保存提示，如果当前页面存在账号密码保存记录，点击用户名或密码<input>元素仍会触发自动填充弹窗。此时需手动删除已保存的凭据，此后将不再出现自动保存或自动填充弹窗。

1. 初始页面内无用户名密码表单元素，点击登录跳转页面后，新增非<form>类型的用户名密码表单。
2. 用户名输入框type="number"，验证码输入框type="number"，无密码输入框。
3. 页面加载完成，<input>的type属性不是"password"，点击登录才变成"password"类型。
4. 密码<input>元素的autocomplete="one-time-code"或者"cc-*"。
5. 密码<input>元素在没有autocomplete时，id、name属性上能正则匹配到如下one-time-code或者信用卡标识。
  ```
  inline constexpr char16_t kOneTimePwdRe[] =
      u"one.?time|sms.?(code|token|password|pwd|pass)";
  
  inline constexpr char16_t kCardCvcRe[] =
      u"verification|card.?identification|security.?code|card.?code"
      u"|security.?value"
      u"|security.?number|card.?pin|c-v-v"
      u"|código de segurança"  // pt-BR
      u"|código de seguridad"  // es-MX
      u"|karten.?prüfn"        // de-DE
      u"|(?:cvn|cvv|cvc|csc|cvd|ccv)"
      // We used to match "cid", but it is a substring of "cidade" (Portuguese for
      // "city") and needs to be handled carefully.
      u"|\\bcid\\b|cccid";
  ```

#### 不建议使用的密码登录表单类型

针对期望自动弹出账号密码保存提示的场景，不推荐如下方法，可能存在不符合实现预期的问题。推荐写法见[推荐的密码登录表单](#推荐的密码登录表单)。

1. 密码输入框携带了autocomplete=“new-password”属性。
2. 用户名和密码元素中间存在其他<input>元素，算法推断出的用户名元素，不符合用户预期。
3. 网页通过JavaScript脚本，变更了<input>元素的焦点或者修改<input>元素的value。
4. 用户名<input>元素上id、name、label内容中匹配到如下密码类型标识：
  ```
  const char* const kNegativeLatin[] = {
      "pin",    "parola",   "wagwoord",   "wachtwoord",
      "fake",   "parole",   "givenname",  "achinsinsi",
      "token",  "parool",   "firstname",  "facalfaire",
      "fname",  "lozinka",  "pasahitza",  "focalfaire",
      "lname",  "passord",  "pasiwedhi",  "iphasiwedi",
      "geslo",  "huahuna",  "passwuert",  "katalaluan",
      "heslo",  "fullname", "phasewete",  "adgangskode",
      "parol",  "optional", "wachtwurd",  "contrasenya",
      "sandi",  "lastname", "cyfrinair",  "contrasinal",
      "senha",  "kupuhipa", "katasandi",  "kalmarsirri",
      "password", "loluszais",  "tenimiafina",
      "second", "passwort", "middlename", "paroladordine",
      "codice", "pasvorto", "familyname", "inomboloyokuvula",
      "modpas", "salasana", "motdepasse", "numeraeleiloaesesi",
      "captcha"};
  
  const char* const kNegativeNonLatin[] = {
      "fjalëkalim", "የይለፍቃል", "كلمهالسر", "գաղտնաբառ",
      "пароль", "পাসওয়ার্ড", "парола", "密码", "密碼",
      "დაგავიწყდათ", "κωδικόςπρόσβασης", "પાસવર્ડ", "סיסמה",
      "पासवर्ड", "jelszó", "lykilorð", "paswọọdụ",
      "パスワード", "ಪಾಸ್ವರ್ಡ್", "пароль", "ការពាក្យសម្ងាត់",
      "암호", "şîfre", "купуясөз", "ລະຫັດຜ່ານ",
      "slaptažodis", "лозинка", "पासवर्ड", "нууцүг",
      "စကားဝှက်ကို", "पासवर्ड", "رمز", "کلمهعبور",
      "hasło", "пароль", "лозинка", "پاسورڊ",
      "මුරපදය", "contraseña", "lösenord", "гузарвожа",
      "கடவுச்சொல்", "పాస్వర్డ్", "รหัสผ่าน", "пароль",
      "پاسورڈ", "mậtkhẩu", "פּאַראָל", "ọrọigbaniwọle"};
  ```
