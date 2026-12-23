"""Copy of the landing page, one dict per language of the game. Names, countries, places, belts and technique names are not here:
they come from the game's own tables (game.json, made by pull_game.py), so the page says what the game says.
A | in a heading is where its line may break (languages without spaces). free / full: what is on the belts' tags. soon: shown only while the language is not in the released game yet (page.py, SOON)."""
C = {}
C['en'] = dict(
 title='Junbi: Olympic Taekwondo Game for iPhone, iPad and Mac', desc='A taekwondo fighting game under World Taekwondo rules: 10 fighters, 17 arenas, belt exams from white to black. Free to start, no ads. iPhone, iPad and Mac.',
 h1='Olympic taekwondo fighting game', lead='Bouts follow World Taekwondo rules. If you see the kick land, it scores. If it falls short, it doesn’t.',
 cta='Play free on the App Store', plat='iPhone, iPad and Mac. No ads, no subscription.', replay='Video replay', drag='Drag to see the kick frame by frame', verdict='Back kick to the body',
 belts='From white belt to black belt', white='Kicks to the trunk and head, plus the punch', green='Combinations and your fighter’s signature move', free='Free', full='Full game',
 faq='Questions', qa=[
  ('Is Junbi free?', 'Yes, to start. You play as Marcus Reed, take the yellow belt exam, fight the first tournament bout and play a friend. The full game is one purchase with no subscription: all 10 fighters, 17 arenas and every belt up to 3rd dan.'),
  ('Are the taekwondo rules real?', 'Yes, they are the 2026 World Taekwondo rules. Electronic protectors register the hits, and the referee gives commands in Korean. {score}'),
  ('Can I play offline?', 'Yes. Solo play needs no internet, and your progress is saved on your device. Only a bout with a friend needs a connection.'),
  ('How do I fight a friend?', 'Create a bout in the game and send your friend the six-character code. No sign-up needed.'),
  ('What do I need to play?', 'An iPhone or iPad with iOS 15 or later (touch controls), or a Mac with Apple silicon (keyboard or gamepad).')],
 junbi='“Junbi” means “get ready”', junbi_p='The referee says it before every bout. Next comes “sijak” and the clock starts.', qr='Point your iPhone camera here', lang='Language',
 alt='Junbi taekwondo game: Kim Yuna knocks Park Jin-woo down with a back kick to the body in a hanok arena in Seoul')
C['ru'] = dict(
 title='Junbi — игра про тхэквондо для iPhone, iPad и Mac', desc='Файтинг про олимпийское тхэквондо по правилам World Taekwondo: 10 бойцов, 17 арен, экзамены от белого пояса до чёрного. Начните бесплатно, рекламы нет.',
 h1='Файтинг про олимпийское тхэквондо', lead='Бои идут по правилам World Taekwondo. Видно, что удар дошёл, — очки ваши. Не достал — очков нет.',
 cta='Скачать бесплатно в App Store', plat='iPhone, iPad и Mac. Без рекламы и подписки.', replay='Видеоповтор', drag='Потяните, чтобы посмотреть удар по кадрам', verdict='Удар ногой назад в корпус',
 belts='От белого пояса до чёрного', white='Удары ногами в корпус и голову, удар рукой', green='Связки и коронка вашего бойца', free='Бесплатно', full='Полная игра',
 faq='Вопросы', qa=[
  ('Junbi — бесплатная игра?', 'Начать можно бесплатно: вы играете за Маркуса Рида, сдаёте экзамен на жёлтый пояс, проводите первый бой турнира и сражаетесь с другом. Полная игра — одна покупка без подписки: все 10 бойцов, 17 арен и все пояса до 3-го дана.'),
  ('Правила тхэквондо в игре настоящие?', 'Да, это правила World Taekwondo 2026 года. Попадания фиксирует электронный жилет, рефери подаёт команды на корейском. {score}'),
  ('Можно играть без интернета?', 'Да. Для одиночной игры интернет не нужен, прогресс хранится на устройстве. Связь понадобится только для боя с другом.'),
  ('Как сыграть с другом?', 'Создайте бой в игре и отправьте другу код из шести символов. Регистрация не нужна.'),
  ('На чём играть?', 'На iPhone или iPad с iOS 15 и новее, управление сенсорное. На Mac с процессором Apple — с клавиатуры или геймпада.')],
 junbi='Junbi значит «приготовиться»', junbi_p='Рефери говорит «чунби» перед каждым боем. Следующая команда — «сиджак», и время пошло.', qr='Наведите камеру iPhone', lang='Язык',
 alt='Игра про тхэквондо Junbi: Ким Юна сбивает с ног Пак Джин-у ударом ногой назад в корпус на арене-ханоке в Сеуле')
C['fr'] = dict(
 title='Junbi : jeu de taekwondo olympique sur iPhone, iPad et Mac', desc='Jeu de combat selon les règles de World Taekwondo : 10 combattants, 17 arènes, examens de la ceinture blanche à la noire. Commencez gratuitement, sans pub.',
 h1='Jeu de combat de taekwondo olympique', lead='Les combats suivent les règles de World Taekwondo. Si vous voyez le coup toucher, il compte. S’il est trop court, il ne compte pas.',
 cta='Gratuit sur l’App Store', plat='iPhone, iPad et Mac. Sans publicité ni abonnement.', replay='Arbitrage vidéo', drag='Faites glisser pour revoir le coup image par image', verdict='Coup de pied arrière au corps',
 belts='De la ceinture blanche à la noire', white='Coups de pied au tronc et à la tête, coup de poing', green='Les enchaînements et le coup signature de votre combattant', free='Gratuit', full='Jeu complet',
 faq='Questions', qa=[
  ('Junbi est-il gratuit ?', 'Oui, pour commencer. Vous incarnez Marcus Reed, passez l’examen de ceinture jaune, disputez le premier combat d’un tournoi et affrontez un ami. Le jeu complet est un achat unique, sans abonnement : les 10 combattants, les 17 arènes et toutes les ceintures jusqu’au 3e dan.'),
  ('Les règles sont-elles celles du vrai taekwondo ?', 'Oui, ce sont les règles 2026 de World Taekwondo. Un plastron électronique enregistre les touches et l’arbitre donne ses commandements en coréen. {score}'),
  ('Peut-on jouer hors ligne ?', 'Oui. Le jeu en solo se passe d’Internet et votre progression est enregistrée sur l’appareil. Seul le combat contre un ami demande une connexion.'),
  ('Comment affronter un ami ?', 'Créez un combat dans le jeu et envoyez-lui le code de six caractères. Aucune inscription.'),
  ('Que faut-il pour jouer ?', 'Un iPhone ou un iPad sous iOS 15 ou version ultérieure (commandes tactiles), ou un Mac avec puce Apple (clavier ou manette).')],
 junbi='« Junbi » veut dire « prêt »', junbi_p='L’arbitre le dit avant chaque combat. Vient ensuite « sijak », et le chrono démarre.', qr='Scannez ce code avec votre iPhone', lang='Langue',
 alt='Jeu de taekwondo Junbi : Kim Yuna envoie Park Jin-woo au sol d’un coup de pied arrière au corps dans une arène hanok à Séoul')
C['de'] = dict(
 title='Junbi: olympisches Taekwondo-Spiel für iPhone, iPad, Mac', desc='Kampfspiel nach den Regeln von World Taekwondo: 10 Kämpfer, 17 Arenen, Gürtelprüfungen von Weiß bis Schwarz. Kostenlos starten, ohne Werbung.',
 h1='Olympisches Taekwondo als Kampfspiel', lead='Gekämpft wird nach den Regeln von World Taekwondo. Wenn du siehst, dass der Tritt sitzt, gibt es Punkte. Ist er zu kurz, gibt es keine.',
 cta='Kostenlos im App Store', plat='iPhone, iPad und Mac. Keine Werbung, kein Abo.', replay='Videobeweis', drag='Ziehen und den Tritt Bild für Bild ansehen', verdict='Rückwärtstritt zum Körper',
 belts='Vom weißen zum schwarzen Gürtel', white='Tritte zum Rumpf und zum Kopf, Fauststoß', green='Kombinationen und die Spezialtechnik deines Kämpfers', free='Kostenlos', full='Vollversion',
 faq='Fragen', qa=[
  ('Ist Junbi kostenlos?', 'Ja, der Einstieg ist kostenlos. Du spielst Marcus Reed, legst die Prüfung zum gelben Gürtel ab, bestreitest den ersten Turnierkampf und trittst gegen einen Freund an. Die Vollversion ist ein einmaliger Kauf ohne Abo: alle 10 Kämpfer, 17 Arenen und alle Gürtel bis zum 3. Dan.'),
  ('Sind die Taekwondo-Regeln echt?', 'Ja, es sind die Regeln von World Taekwondo, Stand 2026. Eine elektronische Schutzweste registriert die Treffer, und der Kampfrichter gibt die Kommandos auf Koreanisch. {score}'),
  ('Kann ich offline spielen?', 'Ja. Solo brauchst du kein Internet, und dein Fortschritt wird auf deinem Gerät gespeichert. Nur für den Kampf gegen einen Freund ist eine Verbindung nötig.'),
  ('Wie kämpfe ich gegen einen Freund?', 'Erstelle im Spiel einen Kampf und schick deinem Freund den sechsstelligen Code. Keine Registrierung nötig.'),
  ('Was brauche ich zum Spielen?', 'Ein iPhone oder iPad ab iOS 15 mit Touch-Steuerung oder einen Mac mit Apple-Chip und Tastatur oder Gamepad.')],
 junbi='„Junbi“ heißt „bereit machen“', junbi_p='Das sagt der Kampfrichter vor jedem Kampf. Dann kommt „Sijak“, und die Uhr läuft.', qr='Mit der iPhone-Kamera scannen', lang='Sprache',
 alt='Taekwondo-Spiel Junbi: Kim Yuna schickt Park Jin-woo in einer Hanok-Arena in Seoul mit einem Rückwärtstritt zum Körper zu Boden')
C['es'] = dict(
 title='Junbi: juego de taekwondo olímpico para iPhone, iPad y Mac', desc='Juego de peleas con las reglas de World Taekwondo: 10 luchadores, 17 arenas y exámenes del cinturón blanco al negro. Empieza gratis y sin anuncios.',
 h1='Juego de peleas de taekwondo olímpico', lead='Los combates siguen las reglas de World Taekwondo. Si ves que la patada llega, puntúa. Si se queda corta, no.',
 cta='Juega gratis en el App Store', plat='iPhone, iPad y Mac. Sin anuncios ni suscripción.', replay='Videoarbitraje', drag='Arrastra para ver la patada fotograma a fotograma', verdict='Patada hacia atrás al cuerpo',
 belts='Del cinturón blanco al negro', white='Patadas al tronco y a la cabeza, y golpe de puño', green='Combinaciones y la especialidad de tu luchador', free='Gratis', full='Juego completo',
 faq='Preguntas', qa=[
  ('¿Junbi es gratis?', 'Sí, puedes empezar gratis: juegas con Marcus Reed, te presentas al examen de cinturón amarillo, disputas el primer combate de un torneo y te enfrentas a un amigo. El juego completo es una sola compra, sin suscripción: los 10 luchadores, las 17 arenas y todos los cinturones hasta el 3.er dan.'),
  ('¿Son reales las reglas de taekwondo?', 'Sí, son las reglas de World Taekwondo de 2026. Un peto electrónico registra los golpes y el árbitro da las órdenes en coreano. {score}'),
  ('¿Se puede jugar sin conexión?', 'Sí. Para jugar solo no hace falta internet y el progreso se guarda en tu dispositivo. Solo el combate con un amigo necesita conexión.'),
  ('¿Cómo me enfrento a un amigo?', 'Crea un combate en el juego y envíale el código de seis caracteres. No hace falta registrarse.'),
  ('¿Qué necesito para jugar?', 'Un iPhone o iPad con iOS 15 o posterior y control táctil, o un Mac con chip de Apple y teclado o mando.')],
 junbi='«Junbi» significa «preparados»', junbi_p='El árbitro lo dice antes de cada combate. Después viene «sijak» y el reloj echa a andar.', qr='Apunta aquí con la cámara del iPhone', lang='Idioma',
 alt='Juego de taekwondo Junbi: Kim Yuna derriba a Park Jin-woo con una patada hacia atrás al cuerpo en una arena hanok de Seúl')
C['es-mx'] = dict(C['es'],
 title='Junbi: juego de peleas de taekwondo para iPhone, iPad y Mac', desc='Juego de peleas de taekwondo olímpico con las reglas de World Taekwondo: 10 peleadores, 17 arenas y exámenes de cinturón. Empieza gratis y sin anuncios.',
 h1='Juego de peleas de taekwondo olímpico', lead='Los combates siguen las reglas de World Taekwondo. Si ves que la patada conecta, suma puntos. Si se queda corta, no.',
 cta='Juega gratis en el App Store', replay='Videorrepetición', drag='Desliza para ver la patada cuadro por cuadro', white='Patadas al tronco y a la cabeza, y golpe de puño',
 qa=[
  ('¿Junbi es gratis?', 'Sí, puedes empezar gratis: juegas con Marcus Reed, presentas el examen de cinturón amarillo, peleas el primer combate de un torneo y te enfrentas a un amigo. El juego completo es una sola compra, sin suscripción: los 10 luchadores, las 17 arenas y todos los cinturones hasta el 3.er dan.'),
  ('¿Las reglas de taekwondo son reales?', 'Sí, son las reglas de World Taekwondo de 2026. Un peto electrónico registra los golpes y el árbitro da las órdenes en coreano. {score}'),
  ('¿Se puede jugar sin internet?', 'Sí. Para jugar solo no necesitas internet y tu progreso se guarda en tu dispositivo. Solo el combate con un amigo necesita conexión.'),
  ('¿Cómo peleo contra un amigo?', 'Crea un combate en el juego y mándale el código de seis caracteres. No necesitas registrarte.'),
  ('¿Qué necesito para jugar?', 'Un iPhone o iPad con iOS 15 o posterior y controles táctiles, o una Mac con chip de Apple y teclado o control.')],
 junbi='“Junbi” significa “prepárense”', junbi_p='El árbitro lo dice antes de cada combate. Luego viene “sijak” y empieza a correr el tiempo.', qr='Apunta aquí la cámara de tu iPhone',
 alt='Juego de taekwondo Junbi: Kim Yuna derriba a Park Jin-woo con una patada hacia atrás al cuerpo en una arena hanok de Seúl')
C['pt-br'] = dict(
 title='Junbi: jogo de taekwondo olímpico para iPhone, iPad e Mac', desc='Jogo de luta com as regras da World Taekwondo: 10 lutadores, 17 arenas e exames da faixa branca à preta. Comece de graça, sem anúncios.',
 h1='Jogo de luta de taekwondo olímpico', lead='As lutas seguem as regras da World Taekwondo. Se você viu o chute acertar, ele pontua. Se ficou curto, não.',
 cta='Jogue de graça na App Store', plat='iPhone, iPad e Mac. Sem anúncios e sem assinatura.', replay='Vídeo replay', drag='Arraste para ver o chute quadro a quadro', verdict='Chute para trás no corpo',
 belts='Da faixa branca à faixa preta', white='Chutes no tronco e na cabeça, além do soco', green='Combinações e o golpe especial do seu lutador', free='Grátis', full='Jogo completo',
 faq='Perguntas', qa=[
  ('O Junbi é grátis?', 'Sim, dá para começar de graça: você joga com Marcus Reed, faz o exame de faixa amarela, disputa a primeira luta de um torneio e enfrenta um amigo. O jogo completo é uma compra única, sem assinatura: os 10 lutadores, as 17 arenas e todas as faixas até o 3º dan.'),
  ('As regras de taekwondo são reais?', 'Sim, são as regras da World Taekwondo de 2026. Um colete eletrônico registra os golpes e o árbitro dá os comandos em coreano. {score}'),
  ('Dá para jogar offline?', 'Sim. Para jogar sozinho, não precisa de internet, e o progresso fica salvo no aparelho. Só a luta com um amigo precisa de conexão.'),
  ('Como enfrento um amigo?', 'Crie uma luta no jogo e envie o código de seis caracteres. Não precisa de cadastro.'),
  ('Do que eu preciso para jogar?', 'De um iPhone ou iPad com iOS 15 ou mais recente e controles por toque, ou de um Mac com chip da Apple e teclado ou controle.')],
 junbi='“Junbi” quer dizer “preparar”', junbi_p='O árbitro diz isso antes de cada luta. Depois vem “sijak”, e o relógio começa a correr.', qr='Aponte a câmera do iPhone para cá', lang='Idioma',
 alt='Jogo de taekwondo Junbi: Kim Yuna derruba Park Jin-woo com um chute para trás no corpo em uma arena hanok em Seul')
C['pl'] = dict(
 title='Junbi: gra o olimpijskim taekwondo na iPhone’a, iPada i Maca', desc='Bijatyka według zasad World Taekwondo: 10 zawodników, 17 aren i egzaminy od białego do czarnego pasa. Zacznij za darmo, bez reklam.',
 h1='Olimpijskie taekwondo jako gra walki', lead='Walki toczą się według zasad World Taekwondo. Jeśli widzisz, że kopnięcie trafiło, są punkty. Jeśli było za krótkie, punktów nie ma.',
 cta='Pobierz za darmo z App Store', plat='iPhone, iPad i Mac. Bez reklam i subskrypcji.', replay='Wideoweryfikacja', drag='Przeciągnij i obejrzyj kopnięcie klatka po klatce', verdict='Kopnięcie w tył w korpus',
 belts='Od białego pasa do czarnego', white='Kopnięcia w tułów i głowę, cios ręką', green='Kombinacje i koronny cios twojego zawodnika', free='Za darmo', full='Pełna gra',
 faq='Pytania', qa=[
  ('Czy Junbi jest za darmo?', 'Na początek tak. Grasz jako Marcus Reed, zdajesz egzamin na żółty pas, toczysz pierwszą walkę w turnieju i mierzysz się ze znajomym. Pełna gra to jednorazowy zakup bez subskrypcji: wszystkich 10 zawodników, 17 aren i wszystkie pasy do 3. dana.'),
  ('Czy zasady taekwondo są prawdziwe?', 'Tak, to zasady World Taekwondo z 2026 roku. Trafienia rejestruje elektroniczny ochraniacz, a sędzia wydaje komendy po koreańsku. {score}'),
  ('Czy można grać offline?', 'Tak. Do gry solo internet nie jest potrzebny, a postępy zapisują się na urządzeniu. Połączenia wymaga tylko walka ze znajomym.'),
  ('Jak zawalczyć ze znajomym?', 'Utwórz walkę w grze i wyślij znajomemu sześcioznakowy kod. Rejestracja nie jest potrzebna.'),
  ('Na czym można grać?', 'Na iPhonie lub iPadzie z iOS 15 lub nowszym (sterowanie dotykowe) albo na Macu z procesorem Apple (klawiatura lub pad).')],
 junbi='„Junbi” znaczy „przygotuj się”', junbi_p='Sędzia mówi to przed każdą walką. Potem pada „sijak” i rusza zegar.', qr='Skieruj tu aparat iPhone’a', lang='Język',
 alt='Gra taekwondo Junbi: Kim Yuna powala Parka Jin-woo kopnięciem w tył w korpus na arenie hanok w Seulu')
C['tr'] = dict(
 title='Junbi: iPhone, iPad ve Mac için olimpik taekwondo oyunu', desc='World Taekwondo kurallarıyla dövüş oyunu: 10 dövüşçü, 17 arena, beyazdan siyaha kuşak sınavları. Ücretsiz başla, reklam yok.',
 h1='Olimpik taekwondo dövüş oyunu', lead='Maçlar World Taekwondo kurallarıyla oynanır. Tekmenin değdiğini görüyorsan puan gelir. Kısa kaldıysa puan yok.',
 cta='App Store’dan ücretsiz indir', plat='iPhone, iPad ve Mac. Reklam yok, abonelik yok.', replay='Video tekrarı', drag='Sürükle, tekmeyi kare kare izle', verdict='Gövdeye geri tekme',
 belts='Beyaz kuşaktan siyah kuşağa', white='Gövdeye ve kafaya tekmeler, yumruk', green='Kombinasyonlar ve dövüşçünün imza hareketi', free='Ücretsiz', full='Tam oyun',
 faq='Sorular', qa=[
  ('Junbi ücretsiz mi?', 'Başlamak ücretsiz. Marcus Reed ile oynar, sarı kuşak sınavına girer, turnuvanın ilk maçına çıkar ve arkadaşınla dövüşürsün. Tam oyun tek seferlik satın alınır, abonelik yoktur: 10 dövüşçünün hepsi, 17 arena ve 3. dan seviyesine kadar tüm kuşaklar.'),
  ('Taekwondo kuralları gerçek mi?', 'Evet, World Taekwondo’nun 2026 kuralları geçerli. İsabetleri elektronik gövde koruyucusu kaydeder, hakem komutları Korece verir. {score}'),
  ('İnternetsiz oynanır mı?', 'Evet. Tek kişilik oyun için internet gerekmez, ilerlemen cihazında saklanır. Yalnızca arkadaşla maç için bağlantı gerekir.'),
  ('Arkadaşımla nasıl dövüşürüm?', 'Oyunda bir maç oluştur ve arkadaşına altı karakterlik kodu gönder. Kayıt gerekmez.'),
  ('Oynamak için ne gerekir?', 'iOS 15 veya üstü yüklü bir iPhone ya da iPad (dokunmatik kontrol) veya Apple çipli bir Mac (klavye ya da oyun kolu).')],
 junbi='“Junbi”, “hazır ol” demek', junbi_p='Hakem bunu her maçtan önce söyler. Ardından “sijak” gelir ve süre başlar.', qr='iPhone kameranı buraya tut', lang='Dil',
 alt='Junbi taekwondo oyunu: Kim Yuna, Seul’deki hanok arenasında gövdeye geri tekmeyle Park Jin-woo’yu yere seriyor')
C['ar'] = dict(
 title='Junbi: لعبة تايكوندو أولمبي على iPhone وiPad وMac', desc='لعبة قتال بقواعد الاتحاد العالمي للتايكوندو: 10 مقاتلين و17 ساحة واختبارات من الحزام الأبيض إلى الأسود. ابدأ مجانًا وبلا إعلانات.',
 h1='لعبة قتال عن التايكوندو الأولمبي', lead='تجري النزالات وفق قواعد الاتحاد العالمي للتايكوندو. إن رأيت الركلة تصيب هدفها احتُسبت النقاط، وإن لم تصل فلا نقاط.',
 cta='حمّلها مجانًا من App Store', plat='على iPhone وiPad وMac. بلا إعلانات ولا اشتراك.', replay='الإعادة بالفيديو', drag='اسحب لمشاهدة الركلة لقطةً بلقطة', verdict='ركلة خلفية إلى الجذع',
 belts='من الحزام الأبيض إلى الأسود', white='الركلات إلى الجذع والرأس، واللكمة', green='سلاسل الضربات والضربة المميّزة لمقاتلك', free='مجانًا', full='اللعبة الكاملة',
 faq='أسئلة', qa=[
  ('هل لعبة Junbi مجانية؟', 'البداية مجانية: تلعب بشخصية ماركوس ريد، وتخوض اختبار الحزام الأصفر والنزال الأول في البطولة، وتُنازل صديقًا. أما اللعبة الكاملة فبعملية شراء واحدة بلا اشتراك: المقاتلون العشرة جميعًا و17 ساحة وكل الأحزمة حتى الدان الثالث.'),
  ('هل قواعد التايكوندو حقيقية؟', 'نعم، إنها قواعد الاتحاد العالمي للتايكوندو لعام 2026. يسجّل الواقي الإلكتروني الضربات، ويعطي الحكم الأوامر بالكورية. {score}'),
  ('هل يمكن اللعب دون إنترنت؟', 'نعم. لا يحتاج اللعب المنفرد إلى الإنترنت، ويُحفظ تقدمك على جهازك. الاتصال مطلوب فقط لنزال مع صديق.'),
  ('كيف أنازل صديقًا؟', 'أنشئ نزالًا في اللعبة وأرسل إلى صديقك الرمز المكوّن من ستة أحرف وأرقام. لا حاجة إلى التسجيل.'),
  ('ما الذي أحتاج إليه للعب؟', 'جهاز iPhone أو iPad بنظام iOS 15 أو أحدث مع التحكم باللمس، أو جهاز Mac بشريحة Apple مع لوحة مفاتيح أو ذراع تحكم.')],
 junbi='«جونبي» تعني «استعدّ»', junbi_p='يقولها الحكم قبل كل نزال، ثم تأتي «شيجاك» ويبدأ الوقت.', qr='وجّه كاميرا iPhone إلى هنا', lang='اللغة',
 alt='لعبة التايكوندو Junbi: كيم يونا تُسقط بارك جين-وو بركلة خلفية إلى الجذع في ساحة هانوك في سيول')
C['ko'] = dict(
 title='Junbi 준비: 올림픽 태권도 게임 | iPhone, iPad, Mac', desc='세계태권도연맹(WT) 규칙으로 겨루는 태권도 격투게임. 선수 10명, 경기장 17곳, 흰띠부터 검은띠까지 이어지는 심사. 무료로 시작하고 광고도 없습니다.',
 h1='올림픽 태권도 |격투게임', lead='경기는 세계태권도연맹(WT) 규칙을 따릅니다. 발차기가 맞는 것이 보이면 점수가 나고, 닿지 않으면 점수가 없습니다.',
 cta='App Store에서 무료로 시작', plat='iPhone, iPad, Mac. 광고도 구독도 없습니다.', replay='비디오 판독', drag='밀어서 발차기를 한 프레임씩 보세요', verdict='뒤차기 몸통 득점',
 belts='흰띠에서 검은띠까지', white='몸통과 머리 발차기, 주먹 지르기', green='연결 기술과 선수의 주특기', free='무료', full='정식 버전',
 faq='자주 묻는 질문', qa=[
  ('Junbi는 무료인가요?', '무료로 시작할 수 있습니다. 마커스 리드로 노란띠 심사를 보고, 대회 첫 경기를 치르고, 친구와 겨룰 수 있습니다. 정식 버전은 구독 없는 1회 구매이며 선수 10명, 경기장 17곳, 3단까지의 모든 띠가 포함됩니다.'),
  ('실제 태권도 규칙인가요?', '네, 2026년 세계태권도연맹(WT) 경기규칙입니다. 전자호구가 타격을 감지하고, 주심은 한국어로 구령을 내립니다. {score}'),
  ('오프라인으로 할 수 있나요?', '네. 혼자 하는 플레이에는 인터넷이 필요 없고, 진행 상황은 기기에 저장됩니다. 친구와 겨룰 때만 연결이 필요합니다.'),
  ('친구와는 어떻게 겨루나요?', '게임에서 경기를 만들고 여섯 자리 코드를 친구에게 보내세요. 회원 가입은 필요 없습니다.'),
  ('어떤 기기가 필요한가요?', 'iOS 15 이상의 iPhone이나 iPad에서는 터치로, Apple 칩이 탑재된 Mac에서는 키보드나 게임패드로 플레이합니다.')],
 junbi='준비, 시작!', junbi_p='경기마다 주심이 외치는 “준비” 구령이 게임의 이름입니다. “시작” 구령이 떨어지면 시계가 돌아갑니다.', qr='iPhone 카메라로 비춰 보세요', lang='언어',
 alt='태권도 게임 Junbi: 서울의 한옥 경기장에서 김유나가 몸통 뒤차기로 박진우를 쓰러뜨리는 장면')
C['zh-hans'] = dict(
 title='Junbi：奥运跆拳道格斗游戏，支持 iPhone、iPad 和 Mac', desc='按世界跆拳道联盟（WT）规则对战的跆拳道游戏：10 位选手、17 座场馆，从白带考到黑带。可免费试玩，没有广告。',
 h1='奥运跆拳道|格斗游戏', lead='比赛遵循世界跆拳道联盟（WT）规则。画面上踢中，就得分；距离不够，就不得分。',
 cta='在 App Store 免费下载', plat='iPhone、iPad 和 Mac。无广告，无订阅。', replay='录像审议', drag='拖动，逐帧回看这一踢', verdict='后踢击中躯干',
 belts='从白带到黑带', white='踢躯干、踢头部，还有直拳', green='组合技和选手专属绝招', free='免费', full='完整版',
 faq='常见问题', qa=[
  ('Junbi 免费吗？', '可以先免费试玩：你将操控马库斯·里德，参加黄带考级，出战赛事的首场比赛，还能和好友对战。完整版只需购买一次，无需订阅，包含全部 10 位选手、17 座场馆，以及直到黑带三段的所有带级。'),
  ('游戏采用真实的跆拳道规则吗？', '是的，采用世界跆拳道联盟（WT）2026 年竞赛规则。是否击中由电子护具判定，裁判用韩语喊口令。{score}'),
  ('可以离线玩吗？', '可以。单人游戏无需联网，进度保存在你的设备上。只有和好友对战时才需要网络。'),
  ('怎么和好友对战？', '在游戏里创建比赛，把 6 位代码发给好友即可，无需注册。'),
  ('需要什么设备？', '运行 iOS 15 或更高版本的 iPhone 或 iPad，触控操作；或搭载 Apple 芯片的 Mac，使用键盘或手柄。')],
 junbi='“Junbi”（准备）|是裁判的口令', junbi_p='每场比赛开始前，裁判都会喊这一声。接着是“Sijak”（开始），计时随即启动。', qr='用 iPhone 相机扫一扫', lang='语言',
 alt='跆拳道游戏 Junbi：金有娜在首尔韩屋赛场用后踢击中躯干，将朴真宇踢倒')
C['zh-hant'] = dict(
 title='Junbi：奧運跆拳道格鬥遊戲，支援 iPhone、iPad 和 Mac', desc='依世界跆拳道總會（WT）規則對戰的跆拳道遊戲：10 位選手、17 座場館，從白帶考到黑帶。可免費試玩，沒有廣告。',
 h1='奧運跆拳道|格鬥遊戲', lead='比賽遵循世界跆拳道總會（WT）規則。畫面上踢中，就得分；距離不夠，就不得分。',
 cta='在 App Store 免費下載', plat='iPhone、iPad 和 Mac。無廣告，無訂閱。', replay='錄影審議', drag='拖曳，逐格回看這一踢', verdict='後踢擊中軀幹',
 belts='從白帶到黑帶', white='踢軀幹、踢頭部，還有正拳', green='組合技和選手專屬招牌技', free='免費', full='完整版',
 faq='常見問題', qa=[
  ('Junbi 免費嗎？', '可以先免費試玩：你將操控馬庫斯·里德，參加黃帶考試，出戰賽事的首場比賽，還能和好友對戰。完整版只需購買一次，無需訂閱，包含全部 10 位選手、17 座場館，以及直到黑帶三段的所有帶級。'),
  ('遊戲採用真實的跆拳道規則嗎？', '是的，採用世界跆拳道總會（WT）2026 年競賽規則。是否擊中由電子護具判定，裁判以韓語喊口令。{score}'),
  ('可以離線玩嗎？', '可以。單人遊戲無需連網，進度儲存在你的裝置上。只有和好友對戰時才需要網路。'),
  ('怎麼和好友對戰？', '在遊戲裡建立比賽，把 6 位代碼傳給好友即可，無需註冊。'),
  ('需要什麼裝置？', '執行 iOS 15 或以上版本的 iPhone 或 iPad，觸控操作；或搭載 Apple 晶片的 Mac，使用鍵盤或遊戲控制器。')],
 junbi='「Junbi」（準備）|是裁判的口令', junbi_p='每場比賽開始前，裁判都會喊這一聲。接著是「Sijak」（開始），計時隨即啟動。', qr='用 iPhone 相機掃描', lang='語言',
 alt='跆拳道遊戲 Junbi：金有娜在首爾韓屋賽場以後踢擊中軀幹，將朴真宇踢倒')
C['ja'] = dict(
 title='Junbi：テコンドー格闘ゲーム（iPhone・iPad・Mac）', desc='ワールドテコンドーのルールで戦うテコンドーゲーム。選手10人、17のアリーナ、白帯から黒帯までの昇級・昇段審査。無料で始められ、広告はありません。',
 h1='オリンピック|テコンドーの|格闘ゲーム', lead='試合はワールドテコンドーのルールで進みます。当たるのが見えた蹴りは得点になり、届かなかった蹴りは得点になりません。',
 cta='App Storeで無料ダウンロード', plat='iPhone、iPad、Mac対応。広告もサブスクもなし。', replay='ビデオ判定', drag='ドラッグで蹴りをコマ送り', verdict='胴への後ろ蹴り',
 belts='白帯から黒帯へ', white='胴と頭への蹴り、パンチ', green='コンボと選手の必殺技', free='無料', full='完全版',
 faq='よくある質問', qa=[
  ('Junbiは無料ですか？', '無料で始められます。Marcus Reedを操作して黄帯の審査を受け、大会の初戦に出て、友だちとも対戦できます。完全版は買い切りで、選手10人全員、17のアリーナ、三段までのすべての帯が含まれます。'),
  ('テコンドーのルールは本物ですか？', 'はい。2026年のワールドテコンドー競技規則に沿っています。電子防具がヒットを判定し、主審は韓国語で号令をかけます。得点は、{score}'),
  ('オフラインで遊べますか？', 'はい。一人で遊ぶときはインターネット不要で、進行状況は端末に保存されます。通信が必要なのは友だちとの対戦だけです。'),
  ('友だちと対戦するには？', 'ゲーム内で試合を作り、6文字のコードを友だちに送ってください。登録は不要です。'),
  ('必要な環境は？', 'iOS 15以降のiPhoneまたはiPad（タッチ操作）、またはAppleシリコン搭載のMac（キーボードかゲームパッド）です。')],
 junbi='「Junbi」は|「用意」の|号令', junbi_p='試合の前に、主審が必ず「チュンビ」と声をかけます。続く「シジャク」で時計が動き出します。', qr='iPhoneのカメラをかざしてください', lang='言語', soon='日本語は次のアップデートで追加されます。現在のバージョンは英語で遊べます。',
 alt='テコンドーゲームJunbi：ソウルの韓屋アリーナでKim Yunaが胴への後ろ蹴りでPark Jin-wooを倒す場面')
C['vi'] = dict(
 title='Junbi: game taekwondo Olympic trên iPhone, iPad và Mac', desc='Game đối kháng theo luật World Taekwondo: 10 võ sĩ, 17 sân đấu, thi lên đai từ trắng đến đen. Bắt đầu miễn phí, không quảng cáo.',
 h1='Game đối kháng taekwondo Olympic', lead='Trận đấu theo luật World Taekwondo. Thấy cú đá chạm đích là có điểm. Đá chưa tới thì không.',
 cta='Chơi miễn phí trên App Store', plat='iPhone, iPad và Mac. Không quảng cáo, không gói đăng ký.', replay='Xem lại video', drag='Kéo để xem cú đá theo từng khung hình', verdict='Đá sau vào thân',
 belts='Từ đai trắng đến đai đen', white='Các đòn đá vào thân, đá vào đầu và đòn đấm', green='Combo và tuyệt chiêu của võ sĩ bạn chọn', free='Miễn phí', full='Bản đầy đủ',
 faq='Câu hỏi thường gặp', qa=[
  ('Junbi có miễn phí không?', 'Có, phần đầu miễn phí: bạn vào vai Marcus Reed, thi lên đai vàng, đấu trận đầu tiên của giải đấu và đấu với bạn bè. Bản đầy đủ chỉ mua một lần, không cần đăng ký gói: đủ 10 võ sĩ, 17 sân đấu và mọi cấp đai đến đai đen 3 đẳng.'),
  ('Luật taekwondo trong game có phải luật thật không?', 'Đúng vậy, đó là luật World Taekwondo năm 2026. Áo giáp điện tử ghi nhận đòn trúng, trọng tài hô khẩu lệnh bằng tiếng Hàn. {score}'),
  ('Có chơi offline được không?', 'Được. Chơi một mình không cần internet và tiến trình được lưu trên máy. Chỉ khi đấu với bạn bè mới cần kết nối.'),
  ('Đấu với bạn bè thế nào?', 'Tạo trận trong game rồi gửi mã gồm sáu ký tự cho bạn bè. Không cần đăng ký tài khoản.'),
  ('Cần thiết bị gì để chơi?', 'iPhone hoặc iPad chạy iOS 15 trở lên, điều khiển cảm ứng, hoặc máy Mac dùng chip Apple với bàn phím hay tay cầm.')],
 junbi='“Junbi” nghĩa là “chuẩn bị”', junbi_p='Trọng tài hô khẩu lệnh này trước mỗi trận. Tiếp theo là “sijak”, và đồng hồ bắt đầu chạy.', qr='Hướng camera iPhone vào đây', lang='Ngôn ngữ', soon='Tiếng Việt sẽ có trong bản cập nhật tới. Bản hiện tại chơi bằng tiếng Anh.',
 alt='Game taekwondo Junbi: Kim Yuna hạ gục Park Jin-woo bằng cú đá sau vào thân tại đấu trường hanok ở Seoul')
C['th'] = dict(
 title='Junbi: เกมเทควันโดโอลิมปิกบน iPhone, iPad และ Mac', desc='เกมต่อสู้ตามกติกา World Taekwondo นักสู้ 10 คน 17 สนาม สอบเลื่อนสายจากขาวถึงดำ เริ่มเล่นฟรี ไม่มีโฆษณา',
 h1='เกมต่อสู้|เทควันโด|โอลิมปิก', lead='แข่งตามกติกา World Taekwondo เห็นว่าเตะโดนก็ได้คะแนน เตะไม่ถึงก็ไม่ได้',
 cta='เล่นฟรีบน App Store', plat='iPhone, iPad และ Mac ไม่มีโฆษณา ไม่ต้องสมัครสมาชิก', replay='วิดีโอรีเพลย์', drag='ลากเพื่อดูลูกเตะทีละเฟรม', verdict='เตะหลังเข้าลำตัว',
 belts='จากสายขาวสู่สายดำ', white='เตะลำตัว เตะศีรษะ และชก', green='คอมโบและท่าไม้ตายของนักสู้ที่คุณเลือก', free='ฟรี', full='เกมเต็ม',
 faq='คำถามที่พบบ่อย', qa=[
  ('Junbi เล่นฟรีไหม', 'เริ่มเล่นได้ฟรี คุณเล่นเป็น Marcus Reed สอบสายเหลือง ลงแข่งไฟต์แรกของทัวร์นาเมนต์ และสู้กับเพื่อนได้ เกมเต็มซื้อครั้งเดียว ไม่ต้องสมัครสมาชิก ได้นักสู้ครบ 10 คน 17 สนาม และทุกสายจนถึงดั้ง 3'),
  ('กติกาเทควันโดในเกมเป็นของจริงไหม', 'จริง ใช้กติกา World Taekwondo ปี 2026 เกราะไฟฟ้าเป็นตัวจับคะแนน และกรรมการออกคำสั่งเป็นภาษาเกาหลี คะแนน: {score}'),
  ('เล่นแบบออฟไลน์ได้ไหม', 'ได้ เล่นคนเดียวไม่ต้องใช้อินเทอร์เน็ต ความคืบหน้าเก็บไว้ในเครื่อง ต้องต่อเน็ตเฉพาะตอนสู้กับเพื่อน'),
  ('สู้กับเพื่อนอย่างไร', 'สร้างไฟต์ในเกมแล้วส่งรหัส 6 ตัวให้เพื่อน ไม่ต้องสมัครบัญชี'),
  ('ต้องใช้อุปกรณ์อะไร', 'iPhone หรือ iPad ที่ใช้ iOS 15 ขึ้นไป เล่นผ่านหน้าจอสัมผัส หรือ Mac ที่ใช้ชิป Apple เล่นด้วยคีย์บอร์ดหรือจอยเกม')],
 junbi='“จุนบี” แปลว่า “เตรียมพร้อม”', junbi_p='กรรมการพูดคำนี้ก่อนทุกไฟต์ ตามด้วย “ชีจัก” แล้วนาฬิกาก็เริ่มเดิน', qr='ใช้กล้อง iPhone สแกนที่นี่', lang='ภาษา', soon='ภาษาไทยจะมาในอัปเดตถัดไป เวอร์ชันปัจจุบันเล่นเป็นภาษาอังกฤษ',
 alt='เกมเทควันโด Junbi: Kim Yuna เตะหลังเข้าลำตัวจน Park Jin-woo ล้มลงในสนามฮันอกที่โซล')
C['id'] = dict(
 title='Junbi: game taekwondo Olimpiade untuk iPhone, iPad, dan Mac', desc='Game pertarungan dengan aturan World Taekwondo: 10 petarung, 17 arena, ujian sabuk dari putih sampai hitam. Mulai gratis, tanpa iklan.',
 h1='Game pertarungan taekwondo Olimpiade', lead='Laga mengikuti aturan World Taekwondo. Kalau tendangan terlihat kena, poinnya masuk. Kalau tidak sampai, tidak ada poin.',
 cta='Main gratis di App Store', plat='iPhone, iPad, dan Mac. Tanpa iklan, tanpa langganan.', replay='Tayangan ulang', drag='Geser untuk melihat tendangan frame demi frame', verdict='Tendangan belakang ke badan',
 belts='Dari sabuk putih ke sabuk hitam', white='Tendangan ke badan dan kepala, pukulan', green='Kombo dan jurus andalan petarungmu', free='Gratis', full='Game lengkap',
 faq='Pertanyaan', qa=[
  ('Apakah Junbi gratis?', 'Untuk memulai, ya. Kamu bermain sebagai Marcus Reed, mengikuti ujian sabuk kuning, menjalani laga pertama turnamen, dan melawan teman. Game lengkap cukup sekali beli tanpa langganan: semua 10 petarung, 17 arena, dan semua sabuk sampai Dan 3.'),
  ('Apakah aturan taekwondonya asli?', 'Ya, ini aturan World Taekwondo tahun 2026. Pelindung badan elektronik mencatat serangan yang masuk dan wasit memberi aba-aba dalam bahasa Korea. {score}'),
  ('Bisa dimainkan offline?', 'Bisa. Main sendiri tidak butuh internet dan progresmu tersimpan di perangkat. Koneksi hanya diperlukan untuk laga melawan teman.'),
  ('Bagaimana cara melawan teman?', 'Buat laga di dalam game, lalu kirim kode enam karakter ke temanmu. Tidak perlu mendaftar.'),
  ('Perangkat apa yang dibutuhkan?', 'iPhone atau iPad dengan iOS 15 atau versi lebih baru (kontrol sentuh), atau Mac dengan chip Apple (keyboard atau gamepad).')],
 junbi='“Junbi” artinya “bersiap”', junbi_p='Wasit mengucapkannya sebelum setiap laga. Setelah itu “sijak”, dan waktu mulai berjalan.', qr='Arahkan kamera iPhone ke sini', lang='Bahasa', soon='Bahasa Indonesia hadir di pembaruan berikutnya. Versi saat ini berbahasa Inggris.',
 alt='Game taekwondo Junbi: Kim Yuna menjatuhkan Park Jin-woo dengan tendangan belakang ke badan di arena hanok di Seoul')
C['it'] = dict(
 title='Junbi: gioco di taekwondo olimpico per iPhone, iPad e Mac', desc='Picchiaduro con le regole della World Taekwondo: 10 atleti, 17 arene, esami dalla cintura bianca alla nera. Inizia gratis, senza pubblicità.',
 h1='Picchiaduro di taekwondo olimpico', lead='Gli incontri seguono le regole della World Taekwondo. Se vedi il calcio andare a segno, fa punti. Se è corto, niente punti.',
 cta='Scarica gratis dall’App Store', plat='iPhone, iPad e Mac. Niente pubblicità né abbonamenti.', replay='Video replay', drag='Trascina per vedere il calcio fotogramma per fotogramma', verdict='Calcio all’indietro al corpo',
 belts='Dalla cintura bianca alla nera', white='Calci al tronco e alla testa, pugno', green='Le combo e il colpo speciale del tuo atleta', free='Gratis', full='Gioco completo',
 faq='Domande', qa=[
  ('Junbi è gratis?', 'Per iniziare, sì. Giochi con Marcus Reed, sostieni l’esame di cintura gialla, disputi il primo incontro di un torneo e sfidi un amico. Il gioco completo è un acquisto unico, senza abbonamento: tutti e 10 gli atleti, le 17 arene e tutte le cinture fino al 3° dan.'),
  ('Le regole del taekwondo sono quelle vere?', 'Sì, sono le regole 2026 della World Taekwondo. Una corazza elettronica registra i colpi e l’arbitro dà i comandi in coreano. {score}'),
  ('Si può giocare offline?', 'Sì. Per giocare da solo non serve internet e i progressi restano sul tuo dispositivo. La connessione serve solo per sfidare un amico.'),
  ('Come sfido un amico?', 'Crea un incontro nel gioco e mandagli il codice di sei caratteri. Nessuna registrazione.'),
  ('Che cosa serve per giocare?', 'Un iPhone o un iPad con iOS 15 o successivo e comandi touch, oppure un Mac con chip Apple e tastiera o gamepad.')],
 junbi='«Junbi» vuol dire «pronti»', junbi_p='L’arbitro lo dice prima di ogni incontro. Poi arriva «sijak» e parte il cronometro.', qr='Inquadra il codice con l’iPhone', lang='Lingua', soon='L’italiano arriva con il prossimo aggiornamento. La versione attuale è in inglese.',
 alt='Gioco di taekwondo Junbi: Kim Yuna atterra Park Jin-woo con un calcio all’indietro al corpo in un’arena hanok a Seul')

# the belts' lines are cut out of longer sentences of the game ("New kicks: …"); these do not stand alone there
O = {
 'ru': dict(red='Удары в прыжке', black='Удары с оборотом на 360° и вертушка в прыжке'),
 'es': dict(yellow='Patadas de hacha, de gancho y hacia atrás', blue='Gancho giratorio y patada tornado', red='Patadas en salto', black='Patada con giro de 360° y gancho giratorio en salto'),
 'pl': dict(yellow='Kopnięcie z góry, hakowe i w tył', red='Kopnięcia w wyskoku', black='Kopnięcie z obrotem 360° i hak z obrotu w wyskoku'),
 'vi': dict(red='Các đòn đá bay', black='Đá xoay 360° và nhảy đá xoay sau'),
 'id': dict(yellow='Tendangan cangkul, kait, dan belakang', blue='Kait putar dan tendangan tornado', black='Tendangan putar 360° dan kait putar lompat'),
 'it': dict(yellow='Calci ad ascia, a gancio e all’indietro', red='Calci in salto'),
}
O['de'] = dict(yellow='Axttritt, Hakentritt und Rückwärtstritt')
O['es-mx'] = O['es']
# lines about the fighters corrected here by the proofreading (2026-12-22) until the game's own tables are: a missing object (de), the spelling (ar), Latin letters (ja)
BIO = {
 ('ja', 'yuna'): 'マット最速。上段蹴りの直後に後ろ蹴りが飛んでくる。',
 ('ja', 'amara'): '大会一の足の長さと、爆発的な後ろ蹴り。',
 ('ja', 'rafael'): '罠：ミスを待ち、後ろ蹴りで仕留める。',
 ('de', 'rafael'): 'Die Falle: wartet auf deinen Fehler und bestraft ihn mit Dwi Chagi.',
 ('ar', 'lucia'): 'مقاتلة الهجوم المضاد: تقرؤك وتردّ بركلة دوّارة.',
}
