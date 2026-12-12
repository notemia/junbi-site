# 2026-12-12: anonymous usage statistics through TelemetryDeck (the game's Telemetry.cs). Overrides the date line and the
# "short version" of extra.py; `stats` (heading, paragraph) goes after Game Center; '{td}' becomes the TelemetryDeck privacy link
# with the text `td_label`. build.py merges this after extra.py.
S = {}

S['en'] = dict(
 updated='Last updated: 12 December 2026',
 short='Junbi does not ask you to create an account. It has no advertising and no tracking. Notemia does not collect, store or sell personal data about you: the game only sends anonymous usage statistics, described below.',
 stats=('Anonymous usage statistics', 'To see which parts of the game are used and to find and fix errors, the game sends anonymous events to TelemetryDeck (TelemetryDeck GmbH, Germany), an analytics service built for privacy: for example that the game was opened, a bout ended, the purchase screen was shown or the full game was bought, together with the app version, device model, operating system and language, and the type of a program error. You are counted only as a random number created on your device the first time the game opens, hashed before it is sent. It is not linked to your name, nickname, store account, Game Center profile or any other app, and it is not used for advertising or tracking. Notemia does not receive your IP address. See also the {td}.'),
 td_label='TelemetryDeck privacy policy',
)
S['ru'] = dict(
 updated='Обновлено: 12 декабря 2026',
 short='Junbi не просит создавать аккаунт. В игре нет рекламы и слежения. Notemia не собирает, не хранит и не продаёт ваши персональные данные: игра отправляет только анонимную статистику использования, о ней ниже.',
 stats=('Анонимная статистика', 'Чтобы видеть, какими частями игры пользуются, и находить ошибки, игра отправляет анонимные события в TelemetryDeck (TelemetryDeck GmbH, Германия) — сервис аналитики, созданный с упором на приватность: например, что игра открыта, бой закончен, показан экран покупки или куплена полная игра, а также версию приложения, модель устройства, операционную систему, язык и тип программной ошибки. Вас учитывают только как случайное число, созданное на вашем устройстве при первом запуске игры и захэшированное перед отправкой. Оно не связано с вашим именем, ником, аккаунтом магазина, профилем Game Center или другими приложениями и не используется для рекламы и слежения. Notemia не получает ваш IP-адрес. См. также {td}.'),
 td_label='политику конфиденциальности TelemetryDeck',
)
S['fr'] = dict(
 updated='Dernière mise à jour : 12 décembre 2026',
 short='Junbi ne vous demande pas de créer de compte. Il n’y a ni publicité ni suivi. Notemia ne collecte, ne conserve et ne vend aucune donnée personnelle vous concernant : le jeu envoie seulement des statistiques d’utilisation anonymes, décrites ci-dessous.',
 stats=('Statistiques d’utilisation anonymes', 'Pour savoir quelles parties du jeu sont utilisées et pour trouver et corriger les erreurs, le jeu envoie des événements anonymes à TelemetryDeck (TelemetryDeck GmbH, Allemagne), un service d’analyse conçu pour la confidentialité : par exemple que le jeu a été ouvert, qu’un combat s’est terminé, que l’écran d’achat a été affiché ou que le jeu complet a été acheté, avec la version de l’application, le modèle de l’appareil, le système d’exploitation, la langue et le type d’une erreur du programme. Vous n’êtes compté que comme un nombre aléatoire créé sur votre appareil au premier lancement du jeu et haché avant l’envoi. Il n’est lié ni à votre nom, ni à votre pseudo, ni à votre compte de boutique, ni à votre profil Game Center, ni à aucune autre application, et il ne sert ni à la publicité ni au suivi. Notemia ne reçoit pas votre adresse IP. Voir aussi la {td}.'),
 td_label='politique de confidentialité de TelemetryDeck',
)
S['de'] = dict(
 updated='Zuletzt aktualisiert: 12. Dezember 2026',
 short='Junbi verlangt kein Konto. Es gibt keine Werbung und kein Tracking. Notemia erhebt, speichert und verkauft keine personenbezogenen Daten über dich: Das Spiel sendet nur anonyme Nutzungsstatistiken, siehe unten.',
 stats=('Anonyme Nutzungsstatistik', 'Um zu sehen, welche Teile des Spiels genutzt werden, und um Fehler zu finden und zu beheben, sendet das Spiel anonyme Ereignisse an TelemetryDeck (TelemetryDeck GmbH, Deutschland), einen auf Datenschutz ausgelegten Analysedienst: zum Beispiel, dass das Spiel geöffnet, ein Kampf beendet, der Kaufbildschirm gezeigt oder das volle Spiel gekauft wurde, dazu App-Version, Gerätemodell, Betriebssystem, Sprache und die Art eines Programmfehlers. Gezählt wirst du nur als Zufallszahl, die beim ersten Start des Spiels auf deinem Gerät erzeugt und vor dem Senden gehasht wird. Sie ist nicht mit deinem Namen, Spitznamen, Store-Konto, Game-Center-Profil oder anderen Apps verknüpft und wird weder für Werbung noch für Tracking verwendet. Notemia erhält deine IP-Adresse nicht. Siehe auch die {td}.'),
 td_label='Datenschutzerklärung von TelemetryDeck',
)
S['es'] = dict(
 updated='Última actualización: 12 de diciembre de 2026',
 short='Junbi no te pide crear una cuenta. No tiene publicidad ni seguimiento. Notemia no recopila, guarda ni vende datos personales sobre ti: el juego solo envía estadísticas de uso anónimas, descritas abajo.',
 stats=('Estadísticas de uso anónimas', 'Para saber qué partes del juego se usan y para encontrar y corregir errores, el juego envía eventos anónimos a TelemetryDeck (TelemetryDeck GmbH, Alemania), un servicio de analítica pensado para la privacidad: por ejemplo, que se abrió el juego, terminó un combate, se mostró la pantalla de compra o se compró el juego completo, junto con la versión de la app, el modelo del dispositivo, el sistema operativo, el idioma y el tipo de un error del programa. Solo se te cuenta como un número aleatorio creado en tu dispositivo la primera vez que abres el juego y cifrado con hash antes de enviarse. No está vinculado a tu nombre, apodo, cuenta de la tienda, perfil de Game Center ni a ninguna otra app, y no se usa para publicidad ni seguimiento. Notemia no recibe tu dirección IP. Consulta también la {td}.'),
 td_label='política de privacidad de TelemetryDeck',
)
S['pt-br'] = dict(
 updated='Última atualização: 12 de dezembro de 2026',
 short='O Junbi não pede para você criar uma conta. Não tem publicidade nem rastreamento. A Notemia não coleta, não armazena e não vende dados pessoais sobre você: o jogo só envia estatísticas de uso anônimas, descritas abaixo.',
 stats=('Estatísticas de uso anônimas', 'Para saber quais partes do jogo são usadas e para encontrar e corrigir erros, o jogo envia eventos anônimos para o TelemetryDeck (TelemetryDeck GmbH, Alemanha), um serviço de análise feito para a privacidade: por exemplo, que o jogo foi aberto, uma luta terminou, a tela de compra foi mostrada ou o jogo completo foi comprado, junto com a versão do app, o modelo do aparelho, o sistema operacional, o idioma e o tipo de um erro do programa. Você é contado apenas como um número aleatório criado no seu aparelho na primeira vez que o jogo é aberto e transformado em hash antes do envio. Ele não está ligado ao seu nome, apelido, conta da loja, perfil do Game Center nem a nenhum outro app, e não é usado para publicidade nem rastreamento. A Notemia não recebe seu endereço IP. Veja também a {td}.'),
 td_label='política de privacidade do TelemetryDeck',
)
S['pl'] = dict(
 updated='Ostatnia aktualizacja: 12 grudnia 2026',
 short='Junbi nie wymaga zakładania konta. Nie ma reklam ani śledzenia. Notemia nie zbiera, nie przechowuje i nie sprzedaje Twoich danych osobowych: gra wysyła tylko anonimowe statystyki użycia, opisane poniżej.',
 stats=('Anonimowe statystyki użycia', 'Aby wiedzieć, z których części gry się korzysta, oraz znajdować i naprawiać błędy, gra wysyła anonimowe zdarzenia do TelemetryDeck (TelemetryDeck GmbH, Niemcy) — usługi analitycznej zaprojektowanej z myślą o prywatności: na przykład że gra została otwarta, walka się skończyła, pokazano ekran zakupu lub kupiono pełną grę, razem z wersją aplikacji, modelem urządzenia, systemem operacyjnym, językiem i rodzajem błędu programu. Jesteś liczony tylko jako losowa liczba utworzona na Twoim urządzeniu przy pierwszym uruchomieniu gry i zahaszowana przed wysłaniem. Nie jest powiązana z Twoim imieniem, pseudonimem, kontem w sklepie, profilem Game Center ani inną aplikacją i nie służy do reklam ani śledzenia. Notemia nie otrzymuje Twojego adresu IP. Zobacz też {td}.'),
 td_label='politykę prywatności TelemetryDeck',
)
S['tr'] = dict(
 updated='Son güncelleme: 12 Aralık 2026',
 short='Junbi hesap açmanızı istemez. Reklam ve takip yoktur. Notemia sizinle ilgili kişisel veri toplamaz, saklamaz ve satmaz: oyun yalnızca aşağıda açıklanan anonim kullanım istatistikleri gönderir.',
 stats=('Anonim kullanım istatistikleri', 'Oyunun hangi bölümlerinin kullanıldığını görmek ve hataları bulup düzeltmek için oyun, gizlilik odaklı bir analiz hizmeti olan TelemetryDeck’e (TelemetryDeck GmbH, Almanya) anonim olaylar gönderir: örneğin oyunun açıldığı, bir maçın bittiği, satın alma ekranının gösterildiği veya tam oyunun satın alındığı; ayrıca uygulama sürümü, cihaz modeli, işletim sistemi, dil ve bir program hatasının türü. Siz yalnızca oyun ilk açıldığında cihazınızda oluşturulan ve gönderilmeden önce karma (hash) işlemine tabi tutulan rastgele bir sayı olarak sayılırsınız. Bu sayı adınızla, takma adınızla, mağaza hesabınızla, Game Center profilinizle veya başka bir uygulamayla ilişkilendirilmez; reklam veya takip için kullanılmaz. Notemia IP adresinizi almaz. Ayrıca bkz. {td}.'),
 td_label='TelemetryDeck Gizlilik Politikası',
)
S['ar'] = dict(
 updated='آخر تحديث: 12 ديسمبر 2026',
 short='لا يطلب منك Junbi إنشاء حساب. لا توجد إعلانات ولا تتبّع. لا تجمع Notemia بياناتك الشخصية ولا تخزّنها ولا تبيعها: ترسل اللعبة فقط إحصاءات استخدام مجهولة الهوية، موضّحة أدناه.',
 stats=('إحصاءات استخدام مجهولة الهوية', 'لمعرفة أجزاء اللعبة المستخدمة والعثور على الأخطاء وإصلاحها، ترسل اللعبة أحداثًا مجهولة الهوية إلى TelemetryDeck ‏(TelemetryDeck GmbH، ألمانيا)، وهي خدمة تحليلات مصمّمة لحماية الخصوصية: مثل فتح اللعبة أو انتهاء نزال أو عرض شاشة الشراء أو شراء اللعبة الكاملة، مع إصدار التطبيق وطراز الجهاز ونظام التشغيل واللغة ونوع خطأ البرنامج. لا تُحتسب إلا كرقم عشوائي يُنشأ على جهازك عند أول فتح للعبة ويُجزَّأ (hash) قبل إرساله. ولا يرتبط باسمك أو لقبك أو حساب المتجر أو ملفك في Game Center أو أي تطبيق آخر، ولا يُستخدم للإعلانات أو التتبّع. لا تتلقّى Notemia عنوان IP الخاص بك. انظر أيضًا {td}.'),
 td_label='سياسة الخصوصية لدى TelemetryDeck',
)
S['ko'] = dict(
 updated='최종 업데이트: 2026년 12월 12일',
 short='Junbi는 계정을 만들 필요가 없습니다. 광고와 추적이 없습니다. Notemia는 개인정보를 수집, 저장, 판매하지 않습니다. 게임은 아래에 설명된 익명 사용 통계만 보냅니다.',
 stats=('익명 사용 통계', '게임의 어떤 부분이 쓰이는지 알고 오류를 찾아 고치기 위해, 게임은 개인정보 보호를 중심으로 만든 분석 서비스 TelemetryDeck(TelemetryDeck GmbH, 독일)에 익명 이벤트를 보냅니다. 예를 들어 게임을 열었다, 경기가 끝났다, 구매 화면이 표시되었다, 정식 버전을 구매했다는 사실과 함께 앱 버전, 기기 모델, 운영체제, 언어, 프로그램 오류의 종류를 보냅니다. 사용자는 게임을 처음 열 때 기기에서 만들어지고 전송 전에 해시 처리되는 임의의 번호로만 집계됩니다. 이 번호는 이름, 닉네임, 스토어 계정, Game Center 프로필이나 다른 앱과 연결되지 않으며 광고나 추적에 쓰이지 않습니다. Notemia는 IP 주소를 받지 않습니다. {td}도 참고하세요.'),
 td_label='TelemetryDeck 개인정보 처리방침',
)
S['zh-hans'] = dict(
 updated='最后更新：2026 年 12 月 12 日',
 short='Junbi 不要求你创建账户。没有广告，没有追踪。Notemia 不收集、存储或出售任何关于你的个人数据：游戏只发送下文所述的匿名使用统计。',
 stats=('匿名使用统计', '为了了解游戏的哪些部分被使用，并发现和修复错误，游戏会向注重隐私的分析服务 TelemetryDeck（TelemetryDeck GmbH，德国）发送匿名事件：例如游戏被打开、一场比赛结束、显示了购买界面或购买了完整版游戏，以及应用版本、设备型号、操作系统、语言和程序错误的类型。你只会被记为一个随机编号：它在游戏首次打开时在你的设备上生成，发送前经过哈希处理。它不与你的姓名、昵称、商店账户、Game Center 个人资料或任何其他应用关联，也不用于广告或追踪。Notemia 不会收到你的 IP 地址。另请参阅{td}。'),
 td_label='TelemetryDeck 隐私政策',
)
S['zh-hant'] = dict(
 updated='最後更新：2026 年 12 月 12 日',
 short='Junbi 不要求你建立帳號。沒有廣告，沒有追蹤。Notemia 不會收集、儲存或出售任何關於你的個人資料：遊戲只傳送下文所述的匿名使用統計。',
 stats=('匿名使用統計', '為了了解遊戲的哪些部分被使用，並找出和修正錯誤，遊戲會向注重隱私的分析服務 TelemetryDeck（TelemetryDeck GmbH，德國）傳送匿名事件：例如遊戲被開啟、一場比賽結束、顯示了購買畫面或購買了完整版遊戲，以及 App 版本、裝置型號、作業系統、語言和程式錯誤的類型。你只會被記為一個隨機編號：它在遊戲首次開啟時於你的裝置上產生，傳送前經過雜湊處理。它不與你的姓名、暱稱、商店帳號、Game Center 個人資料或任何其他 App 連結，也不用於廣告或追蹤。Notemia 不會收到你的 IP 位址。另請參閱{td}。'),
 td_label='TelemetryDeck 隱私權政策',
)
