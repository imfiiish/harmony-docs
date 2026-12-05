---
title: "Adding Password Vault for Web Pages"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkweb-access-password-safe
fileName: arkweb-access-password-safe
lang: en
section: "Guides and API references > Guides > System > Security > Password Vault Service"
updated: "2026-12-02 11:52:45"
---
# Adding Password Vault for Web Pages

After a successful login on a web page, the user can save the user name and password to the Password Vault. When the web page is opened again, the Password Vault can automatically fill in the user name and password.

#### On a Mobile Phone

The following uses the [HUAWEI Developers](https://developer.huawei.com/en/) website as an example:

1. Once the user successfully logs in with their user name and password, ArkWeb prompts the user to save the user name and password to the Password Vault.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/RsHfVbAtSWWviJYOEaTyRQ/en-us_image_0000002800109782.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=0287A2838F51F76962A368DDD39075305FB4F9B8DBC4F101C71305D01F9ED2A8)
2. On the next visit to the website, touching the user name or password text box brings up a dialog box, asking the user to log in with a previously saved account.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/ZmuXEemmQdWzmdO3FfNqVw/en-us_image_0000002828549677.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=97AACF172BD2F3F0D26C98BC6762615E0BE36C08AE5D3064FAAB9DA363401CD4)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/nQo6ERf7SWKk99DYMfjZAg/en-us_image_0000002828669603.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B235B279EC2F72BCB7E72DC617B3D21BC8B0DE544FD0D3550C4F732303DCB7B)
3. If the user chooses to log in with the suggested account, ArkWeb automatically fills in the previously saved user name and password once the user is authenticated successfully.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/i9_7H7d1SliW4drO2KlXWw/en-us_image_0000002800269720.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=7789BD584AFFBE3DB25EB501EF43E9DF198EDDF59015FB31051BA0536525C674)
4. If the user opts for **Use another account**, they can select another account saved in the Password Vault. After the authentication, the user name and password are entered on the web page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/D9j7-5nHRM2ZzF6RdoSmgA/en-us_image_0000002800109784.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=C66B036E029F9EBBAA3806F7502C60DD1FBA3D40B7A5A2A2A3907E03C2EF1CEE)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/nf5qDyE1QrWbW3q3xdYK5Q/en-us_image_0000002828549679.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9BF13D59AF909741323B0A522935C556EE962ED33C87B6E1A157610BBC92E68)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/8T8TjYz2RBW8ECx7rw667A/en-us_image_0000002828669605.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=28B190062E7FCF66FE0BA0DC25A82180948347158AF7C3557B8F7A613AB3D7EF)
5. When **Enter manually** or any place outside the dialog box is touched, the Celia Keyboard is displayed, showing the user name and key icon that can be used to fill in the password.
  The user can touch the user name to enter the user name and password on the web page or touch the key icon to select a saved account.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/frwhbSbbQ52I9bF5T7iV-g/en-us_image_0000002800269722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=47C9364BB6F34FBFB3E79D395456449088DF30FA0AA33456A308B0F4843A245B)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/3HzuFNo9SJS__meWlMRzKw/en-us_image_0000002800109786.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCB929DD5A88A1CF519CD496415825965653A341AD80B15024BE22D561B2B538)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/jnncrs0QRCWvjgMQ1ByQMw/en-us_image_0000002828549681.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC072AA13EF166C2A52A97773DC12255BFABB196E15CDC4A24D1EAA7A0E81B3F)

#### On a 2-in-1 Device

The following uses the [HUAWEI Developers](https://developer.huawei.com/en/) website as an example:

1. Once the user successfully logs in with their user name and password, ArkWeb prompts the user to save the user name and password to the Password Vault.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/5HmyFNXzSKyUt4K4LPXLjg/en-us_image_0000002828669607.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B40AF6A373A57C77D1FCB6B92A08ED34D4210422AA5DD815A1AA168769EED66)
2. On the next visit to the website, touching the user name or password text box brings up the Password Vault drop-down list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/Kye1KmgkSiSkgaM_F8thHw/en-us_image_0000002800269724.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=576F51E0B53B38112265061D01CB0EDC8150FEC37759530C7F7799BB87B60A38)
3. If the user chooses to log in with the suggested account, ArkWeb automatically fills in the previously saved user name and password once the user is authenticated successfully.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/6A2n-pKkT26LzIO9Mcvc4Q/en-us_image_0000002800109788.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=92CF83E57E3FC35DA70646565575277A0D0722F9B9F6BA8AFC46AC2E4E71C7AC)
4. The user can also touch **Use another account** in the drop-down list to select another account saved in the Password Vault. After the authentication, the user name and password are entered on the web page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/8IJFWI39RwS1yoQJYLSRFQ/en-us_image_0000002828549683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1F5BD62A375A920D0895765708E1FCF9AA3723709F8F289F2D90AC8CCBA399B)

#### Storage Specifications of Web Page Passwords

1. After the password form is successfully submitted, ArkWeb triggers page redirection to another page to trigger password saving.
2. When using ArkWeb to implement HTML5 login in a native application, do not destroy the ArkWeb instance immediately after successful login. Otherwise, the system will not be able to prompt users to save the password.

#### Specifications of the Web Page Password Form

ArkWeb uses the Chromium intelligent algorithm to automatically identify user names and passwords on web pages. The algorithm has certain restrictions on the design of the user name and password form.

#### Recommended Password Login Form

1. Use static login pages or login form elements instead of dynamically inserting form elements such as **<form>** and **<input>** to pages using JS scripts.
2. Use the **<input>** element to implement the user name and password text boxes and integrate them into the same **<form>** element. By default, the user name and password text boxes are editable, and the login scenario has exactly one **<input>** element whose type is **"password"** .
3. Logins are triggered by buttons, and a successful login should bring up a new page.
4. The username box carries the **autocomplete="username"** and **id** or **name** attributes, and the following recommended values are used, which facilitates the algorithm to infer the username element.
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
   "用户名", "کاتيجونالو", "用户名", "የተጠቃሚስም",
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
5. In the login scenario, the password text box carries the **autocomplete="current-password"** attribute.
6. Set the password text box immediately next to the user name text box. Do not insert other **<input>** elements (including invisible ones) between them.
7. If the user name and password text boxes are invisible on the static page, ensure that they exist on the static page instead of inserting the password form during page redirection.

Example 1:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/ufdBnXJPRoG3q5KxxSDIHA/en-us_image_0000002828669609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=766B3883A15F79AB379C1DB4E31E8EEF7B7C667E48775F404F3368DB95107C96)

Example 2:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/JUwCWDk-SXGiGZwZ-q-MNg/en-us_image_0000002800269726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EF078FE844A3296D0DF82AB708F0AF6BEC0D27321C646FF0AB1343784BB0A7A)

#### Password Login Form Types That Do Not Support Automatic Filling

1. The initial page does not contain the user name and password form element. After the login page is displayed, a user name and password form of the non- **<form>** type is added.
2. The password text box carries the **autocomplete="new-password"** attribute.
3. The user name and verification code text boxes carry the **type="number"** attribute. No password text box is provided.
4. There is an **<input>** element between the user name and password text boxes. As a result, the user name element inferred by the algorithm does not meet the user expectation.
5. The focused state or value of the **<input>** element is changed on the web page using a javascript script.
6. The following password type identifiers are matched in the **id**, **name**, and **label** of the user name **<input>** element:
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
7. In the **<input>** element of the user name, the value of **autocomplete** is **"one-time-code"** or **"cc-*"** , or the regular expression of the **id** and **name** attributes can match the following one-time-code or credit card identifier:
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
8. After the page is loaded, the **type** attribute of **<input>** is changed to **"password"** only after the login button is touched.
