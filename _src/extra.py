# Additions to the privacy policy and support pages. 2026-11-27: the full-game purchase and Game Center (version 1.0.2).
# 2026-12-02: the Android version on Google Play (same Full Game purchase billed by Google Play; restore; no Game Center on Android).
# short: the new "short version" paragraph (the old one said "no in-app purchases"); buy, gc: (heading, paragraph) inserted after
# "What stays on your device"; restore: (question, answer) added to the support FAQ; updated: the date line. build.py merges this into langs.L.
X = {}

X['en'] = dict(
 updated='Last updated: 2 December 2026',
 short='Junbi does not ask you to create an account. It has no advertising, no analytics and no tracking. Notemia does not collect, store or sell any personal data about you.',
 buy=('The full game', 'Junbi is free to download; the full game is one in-app purchase. It is made and billed by the store you got the game from: by Apple through your Apple Account on iPhone, iPad and Mac, or by Google Play through your Google account on Android. We never see your name, account or payment details: the app only learns from the store whether the full game was bought, so it can unlock it and restore it on your other devices.'),
 gc=('Game Center (optional)', 'If you are signed in to Game Center, the game sends your ranking points, number of wins and achievements to Apple Game Center, where they appear in its leaderboards and achievements under your Game Center profile. Apple handles this under its own privacy policy; Notemia does not receive your Game Center profile. You can turn Game Center off in the settings of your device. Game Center exists only on Apple devices; the Android version does not use it.'),
 restore=('I bought the full game. How do I get it on another device?', 'Sign in with the same account you bought it with (your Apple Account on iPhone, iPad and Mac, your Google account on Android), open any locked mode and tap “Restore purchase”. On Android the purchase usually comes back by itself. A purchase made through Apple does not carry over to Android, and the other way round.'),
)
X['ru'] = dict(
 updated='Обновлено: 2 декабря 2026',
 short='Junbi не просит создавать аккаунт. В игре нет рекламы, аналитики и слежения. Notemia не собирает, не хранит и не продаёт никаких персональных данных о вас.',
 buy=('Полная игра', 'Junbi скачивается бесплатно, полная игра — одна встроенная покупка. Её проводит и принимает оплату магазин, из которого вы установили игру: Apple через ваш Apple Account на iPhone, iPad и Mac или Google Play через ваш аккаунт Google на Android. Мы не видим ни вашего имени, ни аккаунта, ни платёжных данных: приложение узнаёт от магазина только то, куплена ли полная игра, чтобы открыть её и восстановить на других ваших устройствах.'),
 gc=('Game Center (по желанию)', 'Если вы вошли в Game Center, игра отправляет в Apple Game Center очки рейтинга, число побед и достижения, и они появляются в его таблицах и достижениях под вашим профилем Game Center. Apple обрабатывает их по своей политике конфиденциальности; Notemia ваш профиль Game Center не получает. Game Center можно выключить в настройках устройства. Game Center есть только на устройствах Apple; версия для Android его не использует.'),
 restore=('Я купил полную игру. Как получить её на другом устройстве?', 'Войдите в тот же аккаунт, с которым покупали (Apple Account на iPhone, iPad и Mac, аккаунт Google на Android), откройте любой закрытый режим и нажмите «Восстановить покупку». На Android покупка обычно возвращается сама. Покупка через Apple не переносится на Android, и наоборот.'),
)
X['fr'] = dict(
 updated='Dernière mise à jour : 2 décembre 2026',
 short='Junbi ne vous demande pas de créer de compte. Il n’y a ni publicité, ni analyse, ni suivi. Notemia ne collecte, ne conserve et ne vend aucune donnée personnelle vous concernant.',
 buy=('Le jeu complet', 'Junbi se télécharge gratuitement ; le jeu complet est un achat intégré unique. Il est effectué et facturé par la boutique d’où vient le jeu : Apple via votre compte Apple sur iPhone, iPad et Mac, ou Google Play via votre compte Google sur Android. Nous ne voyons jamais votre nom, votre compte ni vos données de paiement : l’application apprend seulement de la boutique si le jeu complet a été acheté, afin de le débloquer et de le restaurer sur vos autres appareils.'),
 gc=('Game Center (facultatif)', 'Si vous êtes connecté à Game Center, le jeu envoie vos points de classement, votre nombre de victoires et vos succès à Apple Game Center, où ils apparaissent dans ses classements et succès sous votre profil Game Center. Apple les traite selon sa propre politique de confidentialité ; Notemia ne reçoit pas votre profil Game Center. Vous pouvez désactiver Game Center dans les réglages de votre appareil. Game Center n’existe que sur les appareils Apple ; la version Android ne l’utilise pas.'),
 restore=('J’ai acheté le jeu complet. Comment l’obtenir sur un autre appareil ?', 'Connectez-vous avec le compte utilisé pour l’achat (votre compte Apple sur iPhone, iPad et Mac, votre compte Google sur Android), ouvrez un mode verrouillé et touchez « Restaurer l’achat ». Sur Android, l’achat revient généralement tout seul. Un achat fait via Apple ne passe pas sur Android, et inversement.'),
)
X['de'] = dict(
 updated='Zuletzt aktualisiert: 2. Dezember 2026',
 short='Junbi verlangt kein Konto. Es gibt keine Werbung, keine Analyse und kein Tracking. Notemia erhebt, speichert und verkauft keine personenbezogenen Daten über dich.',
 buy=('Das volle Spiel', 'Junbi ist kostenlos; das volle Spiel ist ein einmaliger In-App-Kauf. Er wird von dem Store abgewickelt und abgerechnet, aus dem du das Spiel hast: von Apple über deinen Apple Account auf iPhone, iPad und Mac oder von Google Play über dein Google-Konto auf Android. Wir sehen weder deinen Namen noch dein Konto oder deine Zahlungsdaten: Die App erfährt vom Store nur, ob das volle Spiel gekauft wurde, um es freizuschalten und auf deinen anderen Geräten wiederherzustellen.'),
 gc=('Game Center (optional)', 'Wenn du bei Game Center angemeldet bist, sendet das Spiel deine Ranglistenpunkte, die Zahl deiner Siege und deine Erfolge an Apple Game Center, wo sie in dessen Bestenlisten und Erfolgen unter deinem Game-Center-Profil erscheinen. Apple verarbeitet sie nach seiner eigenen Datenschutzrichtlinie; Notemia erhält dein Game-Center-Profil nicht. Du kannst Game Center in den Einstellungen deines Geräts ausschalten. Game Center gibt es nur auf Apple-Geräten; die Android-Version nutzt es nicht.'),
 restore=('Ich habe das volle Spiel gekauft. Wie bekomme ich es auf ein anderes Gerät?', 'Melde dich mit dem Konto an, mit dem du gekauft hast (Apple Account auf iPhone, iPad und Mac, Google-Konto auf Android), öffne einen gesperrten Modus und tippe auf „Kauf wiederherstellen“. Auf Android kommt der Kauf meist von selbst zurück. Ein Kauf über Apple gilt nicht auf Android und umgekehrt.'),
)
X['es'] = dict(
 updated='Última actualización: 2 de diciembre de 2026',
 short='Junbi no te pide crear una cuenta. No tiene publicidad, analítica ni seguimiento. Notemia no recopila, guarda ni vende ningún dato personal sobre ti.',
 buy=('El juego completo', 'Junbi se descarga gratis; el juego completo es una única compra dentro de la app. La realiza y la cobra la tienda de la que obtuviste el juego: Apple a través de tu cuenta de Apple en iPhone, iPad y Mac, o Google Play a través de tu cuenta de Google en Android. Nunca vemos tu nombre, tu cuenta ni tus datos de pago: la app solo sabe por la tienda si el juego completo está comprado, para desbloquearlo y restaurarlo en tus otros dispositivos.'),
 gc=('Game Center (opcional)', 'Si has iniciado sesión en Game Center, el juego envía tus puntos de clasificación, tu número de victorias y tus logros a Apple Game Center, donde aparecen en sus clasificaciones y logros con tu perfil de Game Center. Apple los trata según su propia política de privacidad; Notemia no recibe tu perfil de Game Center. Puedes desactivar Game Center en los ajustes del dispositivo. Game Center solo existe en dispositivos Apple; la versión para Android no lo usa.'),
 restore=('Compré el juego completo. ¿Cómo lo tengo en otro dispositivo?', 'Inicia sesión con la cuenta con la que compraste (tu cuenta de Apple en iPhone, iPad y Mac, tu cuenta de Google en Android), abre cualquier modo bloqueado y toca «Restaurar compra». En Android la compra suele volver sola. Una compra hecha con Apple no pasa a Android, ni al revés.'),
)
X['pt-br'] = dict(
 updated='Última atualização: 2 de dezembro de 2026',
 short='O Junbi não pede para você criar uma conta. Não tem publicidade, análise nem rastreamento. A Notemia não coleta, não armazena e não vende nenhum dado pessoal sobre você.',
 buy=('O jogo completo', 'O Junbi é gratuito para baixar; o jogo completo é uma única compra dentro do app. Ela é feita e cobrada pela loja de onde você baixou o jogo: pela Apple através da sua Conta Apple no iPhone, iPad e Mac, ou pelo Google Play através da sua conta Google no Android. Nunca vemos seu nome, sua conta nem seus dados de pagamento: o app só sabe pela loja se o jogo completo foi comprado, para desbloqueá-lo e restaurá-lo nos seus outros dispositivos.'),
 gc=('Game Center (opcional)', 'Se você estiver conectado ao Game Center, o jogo envia seus pontos de ranking, seu número de vitórias e suas conquistas para o Apple Game Center, onde aparecem nas classificações e conquistas dele no seu perfil do Game Center. A Apple os trata de acordo com a própria política de privacidade; a Notemia não recebe seu perfil do Game Center. Você pode desativar o Game Center nos ajustes do dispositivo. O Game Center existe apenas em dispositivos Apple; a versão para Android não o usa.'),
 restore=('Comprei o jogo completo. Como tê-lo em outro dispositivo?', 'Entre com a mesma conta usada na compra (sua Conta Apple no iPhone, iPad e Mac, sua conta Google no Android), abra qualquer modo bloqueado e toque em “Restaurar compra”. No Android a compra costuma voltar sozinha. Uma compra feita pela Apple não passa para o Android, nem o contrário.'),
)
X['pl'] = dict(
 updated='Ostatnia aktualizacja: 2 grudnia 2026',
 short='Junbi nie wymaga zakładania konta. Nie ma reklam, analityki ani śledzenia. Notemia nie zbiera, nie przechowuje i nie sprzedaje żadnych Twoich danych osobowych.',
 buy=('Pełna gra', 'Junbi można pobrać za darmo; pełna gra to jeden zakup w aplikacji. Realizuje go i rozlicza sklep, z którego masz grę: Apple przez Twoje konto Apple na iPhonie, iPadzie i Macu albo Google Play przez Twoje konto Google na Androidzie. Nigdy nie widzimy Twojego imienia, konta ani danych płatności: aplikacja dowiaduje się od sklepu tylko tego, czy pełna gra została kupiona, aby ją odblokować i przywrócić na innych Twoich urządzeniach.'),
 gc=('Game Center (opcjonalnie)', 'Jeśli jesteś zalogowany w Game Center, gra wysyła Twoje punkty rankingowe, liczbę zwycięstw i osiągnięcia do Apple Game Center, gdzie pojawiają się w jego rankingach i osiągnięciach w Twoim profilu Game Center. Apple przetwarza je zgodnie z własną polityką prywatności; Notemia nie otrzymuje Twojego profilu Game Center. Game Center możesz wyłączyć w ustawieniach urządzenia. Game Center jest dostępne tylko na urządzeniach Apple; wersja na Androida z niego nie korzysta.'),
 restore=('Kupiłem pełną grę. Jak mieć ją na innym urządzeniu?', 'Zaloguj się kontem, którym dokonano zakupu (konto Apple na iPhonie, iPadzie i Macu, konto Google na Androidzie), otwórz dowolny zablokowany tryb i stuknij „Przywróć zakup”. Na Androidzie zakup zwykle wraca sam. Zakup przez Apple nie przenosi się na Androida i odwrotnie.'),
)
X['tr'] = dict(
 updated='Son güncelleme: 2 Aralık 2026',
 short='Junbi hesap açmanızı istemez. Reklam, analiz ve takip yoktur. Notemia sizinle ilgili hiçbir kişisel veriyi toplamaz, saklamaz ve satmaz.',
 buy=('Tam oyun', 'Junbi ücretsiz indirilir; tam oyun tek bir uygulama içi satın alımdır. Satın alma, oyunu indirdiğiniz mağaza tarafından yapılır ve ücretlendirilir: iPhone, iPad ve Mac’te Apple Hesabınız üzerinden Apple, Android’de Google hesabınız üzerinden Google Play. Adınızı, hesabınızı veya ödeme bilgilerinizi asla görmeyiz: uygulama mağazadan yalnızca tam oyunun satın alınıp alınmadığını öğrenir; böylece onu açabilir ve diğer cihazlarınızda geri yükleyebilir.'),
 gc=('Game Center (isteğe bağlı)', 'Game Center’a giriş yaptıysanız oyun sıralama puanlarınızı, galibiyet sayınızı ve başarılarınızı Apple Game Center’a gönderir; bunlar Game Center profilinizle onun sıralamalarında ve başarılarında görünür. Apple bunları kendi gizlilik politikasına göre işler; Notemia Game Center profilinizi almaz. Game Center’ı cihazınızın ayarlarından kapatabilirsiniz. Game Center yalnızca Apple cihazlarında vardır; Android sürümü onu kullanmaz.'),
 restore=('Tam oyunu satın aldım. Başka bir cihazda nasıl kullanırım?', 'Satın aldığınız hesapla giriş yapın (iPhone, iPad ve Mac’te Apple Hesabı, Android’de Google hesabı), kilitli bir modu açın ve “Satın alımı geri yükle”ye dokunun. Android’de satın alım genellikle kendiliğinden geri gelir. Apple üzerinden yapılan satın alım Android’e geçmez, tersi de geçerlidir.'),
)
X['ar'] = dict(
 updated='آخر تحديث: 2 ديسمبر 2026',
 short='لا يطلب منك Junbi إنشاء حساب. لا توجد إعلانات ولا تحليلات ولا تتبّع. لا تجمع Notemia أي بيانات شخصية عنك ولا تخزّنها ولا تبيعها.',
 buy=('اللعبة الكاملة', 'تنزيل Junbi مجاني، واللعبة الكاملة عملية شراء واحدة داخل التطبيق. يتولى الشراء وتحصيل ثمنه المتجر الذي نزّلت منه اللعبة: Apple من خلال حساب Apple على iPhone وiPad وMac، أو Google Play من خلال حساب Google على Android. لا نرى أبدًا اسمك ولا حسابك ولا بيانات الدفع: يعرف التطبيق من المتجر فقط ما إذا كانت اللعبة الكاملة قد اشتُريت، ليفتحها ويستعيدها على أجهزتك الأخرى.'),
 gc=('Game Center (اختياري)', 'إذا كنت مسجّلًا الدخول إلى Game Center، ترسل اللعبة نقاط التصنيف وعدد الانتصارات والإنجازات إلى Apple Game Center، فتظهر في لوحات الصدارة والإنجازات فيه باسم ملفك في Game Center. تعالج Apple هذه البيانات وفق سياسة الخصوصية الخاصة بها، ولا تتلقى Notemia ملفك في Game Center. يمكنك إيقاف Game Center من إعدادات جهازك. يتوفر Game Center على أجهزة Apple فقط، ولا يستخدمه إصدار Android.'),
 restore=('اشتريت اللعبة الكاملة. كيف أحصل عليها على جهاز آخر؟', 'سجّل الدخول بالحساب الذي اشتريت به (حساب Apple على iPhone وiPad وMac، وحساب Google على Android)، وافتح أي وضع مقفل، ثم اضغط «استعادة الشراء». على Android تعود عملية الشراء عادةً من تلقاء نفسها. الشراء عبر Apple لا ينتقل إلى Android، والعكس كذلك.'),
)
X['ko'] = dict(
 updated='최종 업데이트: 2026년 12월 2일',
 short='Junbi는 계정을 만들라고 요구하지 않습니다. 광고, 분석, 추적이 없습니다. Notemia는 귀하에 관한 어떤 개인 정보도 수집, 저장 또는 판매하지 않습니다.',
 buy=('정식 게임', 'Junbi는 무료로 다운로드할 수 있으며, 정식 게임은 한 번의 앱 내 구입입니다. 구입과 결제는 게임을 받은 스토어가 처리합니다. iPhone, iPad, Mac에서는 Apple이 귀하의 Apple 계정을 통해, Android에서는 Google Play가 귀하의 Google 계정을 통해 처리합니다. 저희는 귀하의 이름, 계정, 결제 정보를 볼 수 없습니다. 앱은 정식 게임을 잠금 해제하고 다른 기기에서 복원하기 위해 스토어에서 구입 여부만 확인합니다.'),
 gc=('Game Center (선택)', 'Game Center에 로그인되어 있으면 게임은 랭킹 점수, 승리 횟수, 도전 과제를 Apple Game Center로 보내며, 이는 귀하의 Game Center 프로필로 리더보드와 도전 과제에 표시됩니다. Apple은 이를 자체 개인정보 처리방침에 따라 처리하며, Notemia는 귀하의 Game Center 프로필을 받지 않습니다. 기기 설정에서 Game Center를 끌 수 있습니다. Game Center는 Apple 기기에만 있으며, Android 버전은 이를 사용하지 않습니다.'),
 restore=('정식 게임을 구입했습니다. 다른 기기에서는 어떻게 하나요?', '구입한 계정(iPhone, iPad, Mac에서는 Apple 계정, Android에서는 Google 계정)으로 로그인한 뒤 잠긴 모드를 열고 ‘구매 복원’을 누르세요. Android에서는 보통 구입이 자동으로 돌아옵니다. Apple에서 한 구입은 Android로 옮겨지지 않으며, 그 반대도 마찬가지입니다.'),
)
X['zh-hans'] = dict(
 updated='最后更新：2026年12月2日',
 short='Junbi 不要求你创建账户。没有广告、没有分析、没有跟踪。Notemia 不收集、不存储、也不出售任何关于你的个人数据。',
 buy=('完整版游戏', 'Junbi 可免费下载，完整版游戏为一次性 App 内购买。购买由你下载游戏的商店完成并收费：在 iPhone、iPad 和 Mac 上由 Apple 通过你的 Apple 账户，在 Android 上由 Google Play 通过你的 Google 账号。我们永远看不到你的姓名、账户或付款信息：App 只从商店得知是否已购买完整版，以便解锁并在你的其他设备上恢复。'),
 gc=('Game Center（可选）', '如果你已登录 Game Center，游戏会将你的排名积分、胜场数和成就发送到 Apple Game Center，并以你的 Game Center 资料显示在其排行榜和成就中。Apple 按照其自身的隐私政策处理这些数据；Notemia 不会获得你的 Game Center 资料。你可以在设备的设置中关闭 Game Center。 Game Center 仅在 Apple 设备上提供；Android 版不使用它。'),
 restore=('我买了完整版游戏，怎样在另一台设备上使用？', '使用购买时的账户登录（iPhone、iPad 和 Mac 上为 Apple 账户，Android 上为 Google 账号），打开任一锁定的模式，然后轻点“恢复购买”。在 Android 上，购买通常会自动恢复。通过 Apple 的购买不能转到 Android，反之亦然。'),
)
X['zh-hant'] = dict(
 updated='最後更新：2026年12月2日',
 short='Junbi 不要求你建立帳號。沒有廣告、沒有分析、沒有追蹤。Notemia 不會收集、儲存或出售任何關於你的個人資料。',
 buy=('完整版遊戲', 'Junbi 可免費下載，完整版遊戲為一次性 App 內購買。購買由你下載遊戲的商店完成並收費：在 iPhone、iPad 和 Mac 上由 Apple 透過你的 Apple 帳號，在 Android 上由 Google Play 透過你的 Google 帳戶。我們永遠看不到你的姓名、帳號或付款資訊：App 只從商店得知是否已購買完整版，以便解鎖並在你的其他裝置上恢復。'),
 gc=('Game Center（選用）', '如果你已登入 Game Center，遊戲會將你的排名積分、勝場數和成就傳送到 Apple Game Center，並以你的 Game Center 個人資料顯示在其排行榜和成就中。Apple 依其自身的隱私權政策處理這些資料；Notemia 不會取得你的 Game Center 個人資料。你可以在裝置的設定中關閉 Game Center。 Game Center 僅在 Apple 裝置上提供；Android 版不使用它。'),
 restore=('我買了完整版遊戲，要怎麼在另一台裝置上使用？', '使用購買時的帳號登入（iPhone、iPad 和 Mac 上為 Apple 帳號，Android 上為 Google 帳戶），打開任一鎖定的模式，然後點一下「恢復購買」。在 Android 上，購買通常會自動恢復。透過 Apple 的購買無法轉到 Android，反之亦然。'),
)
