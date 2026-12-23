"""Copy of the landing page, one dict per language of the game. Names, countries, places, belts and technique names are not here:
they come from the game's own tables (game.json, made by pull_game.py), so the page says what the game says.
A | in a heading is where its line may break (languages without spaces). free / full: what is on the belts' tags. soon: shown only while the language is not in the released game yet (page.py, SOON)."""
C = {}
C['en'] = dict(
 title='Junbi: Olympic Taekwondo Game for iPhone, iPad and Mac', desc='A taekwondo fighting game under World Taekwondo rules: 10 fighters, 17 arenas, belt exams from white to black. Free to start, no ads. iPhone, iPad and Mac.',
 h1='Olympic taekwondo fighting game', lead='Fights under World Taekwondo rules.',
 cta='Play free on the App Store', plat='iPhone, iPad and Mac. No ads, no subscription.', replay='Video replay', drag='Drag to see the kick frame by frame', verdict='Back kick to the body',
 belts='From white belt to black belt', white='Kicks to the body and head, plus the punch', green='Combinations and your fighter’s signature move', free='Free', full='Full game',
 faq='Questions', qa=[
  ('Is Junbi free?', 'You can start for free: play as Marcus Reed, take the yellow belt exam, fight the first tournament bout and play a friend. The full game is one purchase: all 10 fighters, 17 arenas and every belt up to 3rd dan.'),
  ('Are the taekwondo rules real?', 'Yes, the 2026 World Taekwondo rules. A punch to the body scores 1 point, a kick to the body 2, a kick to the head 3, a turning kick 4 or 6. The referee gives commands in Korean.'),
  ('Can I play offline?', 'Yes. You only need a connection to play a friend.'),
  ('How do I fight a friend?', 'Create a bout in the game and send your friend the six-character code. No sign-up needed.'),
  ('What do I need to play?', 'An iPhone or iPad with iOS 15 or later, or a Mac with Apple silicon. On a Mac you play with a keyboard or gamepad.')],
 junbi='“Junbi” means “get ready”', junbi_p='The referee says it before every bout.', qr='Point your iPhone camera here', lang='Language',
 alt='Junbi taekwondo game: Kim Yuna knocks Park Jin-woo down with a back kick to the body in a hanok arena in Seoul')
C['ru'] = dict(
 title='Junbi — игра про тхэквондо для iPhone, iPad и Mac', desc='Файтинг про олимпийское тхэквондо по правилам World Taekwondo: 10 бойцов, 17 арен, экзамены от белого пояса до чёрного. Начните бесплатно, рекламы нет.',
 h1='Файтинг про олимпийское тхэквондо', lead='Бои по правилам World Taekwondo.',
 cta='Скачать бесплатно в App Store', plat='iPhone, iPad и Mac. Без рекламы и подписки.', replay='Видеоповтор', drag='Потяните, чтобы посмотреть удар по кадрам', verdict='Удар ногой назад в корпус',
 belts='От белого пояса до чёрного', white='Удары ногами в корпус и голову, удар рукой', green='Связки и коронный приём вашего бойца', free='Бесплатно', full='Полная игра',
 faq='Вопросы', qa=[
  ('Junbi — бесплатная игра?', 'Начать можно бесплатно: играете за Маркуса Рида, сдаёте экзамен на жёлтый пояс, проводите первый бой турнира и сражаетесь с другом. Полная игра — одна покупка: все 10 бойцов, 17 арен и пояса до 3-го дана.'),
  ('Правила тхэквондо в игре настоящие?', 'Да, это правила World Taekwondo 2026 года. Удар рукой в корпус — 1 очко, ногой в корпус — 2, ногой в голову — 3, с разворотом — 4 или 6. Рефери подаёт команды на корейском.'),
  ('Можно играть без интернета?', 'Да. Интернет нужен только для боя с другом.'),
  ('Как сыграть с другом?', 'Создайте бой в игре и отправьте другу код из шести символов. Регистрация не нужна.'),
  ('На чём играть?', 'На iPhone и iPad с iOS 15 и новее или на Mac с процессором Apple. На Mac нужна клавиатура или геймпад.')],
 junbi='Junbi значит «приготовиться»', junbi_p='Рефери говорит «чунби» перед каждым боем.', qr='Наведите камеру iPhone', lang='Язык',
 alt='Игра про тхэквондо Junbi: Ким Юна сбивает с ног Пак Джин-у ударом ногой назад в корпус на арене-ханоке в Сеуле')
C['fr'] = dict(
 title='Junbi : jeu de taekwondo olympique sur iPhone, iPad et Mac', desc='Jeu de combat selon les règles de World Taekwondo : 10 combattants, 17 arènes, examens de la ceinture blanche à la noire. Commencez gratuitement, sans pub.',
 h1='Jeu de combat de taekwondo olympique', lead='Des combats selon les règles de World Taekwondo.',
 cta='Gratuit sur l’App Store', plat='iPhone, iPad et Mac. Sans publicité ni abonnement.', replay='Replay vidéo', drag='Faites glisser pour revoir le coup image par image', verdict='Coup de pied arrière au corps',
 belts='De la ceinture blanche à la noire', white='Coups de pied au corps et à la tête, coup de poing', green='Les enchaînements et le coup signature de votre combattant', free='Gratuit', full='Jeu complet',
 faq='Questions', qa=[
  ('Junbi est-il gratuit ?', 'Vous pouvez commencer gratuitement : jouez avec Marcus Reed, passez l’examen de ceinture jaune, disputez le premier combat d’un tournoi et affrontez un ami. Le jeu complet est un achat unique : les 10 combattants, les 17 arènes et toutes les ceintures jusqu’au 3e dan.'),
  ('Les règles sont-elles celles du vrai taekwondo ?', 'Oui, ce sont les règles 2026 de World Taekwondo. Un coup de poing au corps vaut 1 point, un coup de pied au corps 2, à la tête 3, un coup de pied tournant 4 ou 6. L’arbitre donne ses commandements en coréen.'),
  ('Peut-on jouer hors ligne ?', 'Oui. La connexion ne sert qu’à affronter un ami.'),
  ('Comment affronter un ami ?', 'Créez un combat dans le jeu et envoyez-lui le code de six caractères. Aucune inscription.'),
  ('Que faut-il pour jouer ?', 'Un iPhone ou un iPad sous iOS 15 ou version ultérieure, ou un Mac avec puce Apple. Sur Mac, on joue au clavier ou à la manette.')],
 junbi='« Junbi » veut dire « prêt »', junbi_p='L’arbitre le dit avant chaque combat.', qr='Scannez ce code avec votre iPhone', lang='Langue',
 alt='Jeu de taekwondo Junbi : Kim Yuna envoie Park Jin-woo au sol d’un coup de pied arrière au corps dans une arène hanok à Séoul')
C['de'] = dict(
 title='Junbi: olympisches Taekwondo-Spiel für iPhone, iPad, Mac', desc='Kampfspiel nach den Regeln von World Taekwondo: 10 Kämpfer, 17 Arenen, Gürtelprüfungen von Weiß bis Schwarz. Kostenlos starten, ohne Werbung.',
 h1='Olympisches Taekwondo als Kampfspiel', lead='Kämpfe nach den Regeln von World Taekwondo.',
 cta='Kostenlos im App Store', plat='iPhone, iPad und Mac. Keine Werbung, kein Abo.', replay='Video-Replay', drag='Ziehen und den Tritt Bild für Bild ansehen', verdict='Rückwärtstritt zum Körper',
 belts='Vom weißen zum schwarzen Gürtel', white='Tritte zum Körper und zum Kopf, Fauststoß', green='Kombinationen und die Spezialtechnik deines Kämpfers', free='Kostenlos', full='Vollversion',
 faq='Fragen', qa=[
  ('Ist Junbi kostenlos?', 'Der Einstieg ist kostenlos: Du spielst Marcus Reed, legst die Prüfung zum gelben Gürtel ab, bestreitest den ersten Turnierkampf und trittst gegen einen Freund an. Die Vollversion ist ein einmaliger Kauf: alle 10 Kämpfer, 17 Arenen und alle Gürtel bis zum 3. Dan.'),
  ('Sind die Taekwondo-Regeln echt?', 'Ja, es sind die Regeln von World Taekwondo, Stand 2026. Ein Fauststoß zum Körper zählt 1 Punkt, ein Tritt zum Körper 2, zum Kopf 3, ein Drehtritt 4 oder 6. Der Kampfrichter gibt die Kommandos auf Koreanisch.'),
  ('Kann ich offline spielen?', 'Ja. Internet brauchst du nur für den Kampf gegen einen Freund.'),
  ('Wie kämpfe ich gegen einen Freund?', 'Erstelle im Spiel einen Kampf und schick deinem Freund den sechsstelligen Code. Keine Registrierung nötig.'),
  ('Was brauche ich zum Spielen?', 'Ein iPhone oder iPad ab iOS 15 oder einen Mac mit Apple-Chip. Am Mac spielst du mit Tastatur oder Gamepad.')],
 junbi='„Junbi“ heißt „bereit machen“', junbi_p='Das sagt der Kampfrichter vor jedem Kampf.', qr='Mit der iPhone-Kamera scannen', lang='Sprache',
 alt='Taekwondo-Spiel Junbi: Kim Yuna schickt Park Jin-woo in einer Hanok-Arena in Seoul mit einem Rückwärtstritt zum Körper zu Boden')
C['es'] = dict(
 title='Junbi: juego de taekwondo olímpico para iPhone, iPad y Mac', desc='Juego de peleas con las reglas de World Taekwondo: 10 luchadores, 17 arenas y exámenes del cinturón blanco al negro. Empieza gratis y sin anuncios.',
 h1='Juego de peleas de taekwondo olímpico', lead='Combates con las reglas de World Taekwondo.',
 cta='Juega gratis en el App Store', plat='iPhone, iPad y Mac. Sin anuncios ni suscripción.', replay='Repetición en vídeo', drag='Arrastra para ver la patada fotograma a fotograma', verdict='Patada hacia atrás al cuerpo',
 belts='Del cinturón blanco al negro', white='Patadas al cuerpo y a la cabeza, y puñetazo', green='Combinaciones y la especialidad de tu luchador', free='Gratis', full='Juego completo',
 faq='Preguntas', qa=[
  ('¿Junbi es gratis?', 'Puedes empezar gratis: juegas con Marcus Reed, te presentas al examen de cinturón amarillo, disputas el primer combate de un torneo y te enfrentas a un amigo. El juego completo es una sola compra: los 10 luchadores, las 17 arenas y todos los cinturones hasta el 3.er dan.'),
  ('¿Son reales las reglas de taekwondo?', 'Sí, son las reglas de World Taekwondo de 2026. Un puñetazo al cuerpo vale 1 punto; una patada al cuerpo, 2; a la cabeza, 3; una patada con giro, 4 o 6. El árbitro da las órdenes en coreano.'),
  ('¿Se puede jugar sin conexión?', 'Sí. Solo necesitas conexión para enfrentarte a un amigo.'),
  ('¿Cómo me enfrento a un amigo?', 'Crea un combate en el juego y envíale el código de seis caracteres. No hace falta registrarse.'),
  ('¿Qué necesito para jugar?', 'Un iPhone o iPad con iOS 15 o posterior, o un Mac con chip de Apple. En el Mac se juega con teclado o mando.')],
 junbi='«Junbi» significa «preparados»', junbi_p='El árbitro lo dice antes de cada combate.', qr='Apunta aquí con la cámara del iPhone', lang='Idioma',
 alt='Juego de taekwondo Junbi: Kim Yuna derriba a Park Jin-woo con una patada hacia atrás al cuerpo en una arena hanok de Seúl')
C['es-mx'] = dict(C['es'], green='Combinaciones y la especialidad de tu peleador',
 title='Junbi: juego de peleas de taekwondo para iPhone, iPad y Mac', desc='Juego de peleas de taekwondo olímpico con las reglas de World Taekwondo: 10 peleadores, 17 arenas y exámenes de cinturón. Empieza gratis y sin anuncios.',
 h1='Juego de peleas de taekwondo olímpico', lead='Combates con las reglas de World Taekwondo.',
 cta='Juega gratis en el App Store', replay='Videorrepetición', drag='Desliza para ver la patada cuadro por cuadro', white='Patadas al cuerpo y a la cabeza, y golpe de puño',
 qa=[
  ('¿Junbi es gratis?', 'Puedes empezar gratis: juegas con Marcus Reed, presentas el examen de cinturón amarillo, peleas el primer combate de un torneo y te enfrentas a un amigo. El juego completo es una sola compra: los 10 peleadores, las 17 arenas y todos los cinturones hasta el 3.er dan.'),
  ('¿Las reglas de taekwondo son reales?', 'Sí, son las reglas de World Taekwondo de 2026. Un golpe de puño al cuerpo vale 1 punto; una patada al cuerpo, 2; a la cabeza, 3; una patada con giro, 4 o 6. El árbitro da las órdenes en coreano.'),
  ('¿Se puede jugar sin internet?', 'Sí. Solo necesitas conexión para enfrentarte a un amigo.'),
  ('¿Cómo peleo contra un amigo?', 'Crea un combate en el juego y envíale el código de seis caracteres. No necesitas registrarte.'),
  ('¿Qué necesito para jugar?', 'Un iPhone o iPad con iOS 15 o posterior, o una Mac con chip de Apple. En la Mac se juega con teclado o control.')],
 junbi='“Junbi” significa “prepárense”', junbi_p='El árbitro lo dice antes de cada combate.', qr='Apunta aquí la cámara de tu iPhone',
 alt='Juego de taekwondo Junbi: Kim Yuna derriba a Park Jin-woo con una patada hacia atrás al cuerpo en una arena hanok de Seúl')
C['pt-br'] = dict(
 title='Junbi: jogo de taekwondo olímpico para iPhone, iPad e Mac', desc='Jogo de luta com as regras da World Taekwondo: 10 lutadores, 17 arenas e exames da faixa branca à preta. Comece de graça, sem anúncios.',
 h1='Jogo de luta de taekwondo olímpico', lead='Lutas com as regras da World Taekwondo.',
 cta='Jogue de graça na App Store', plat='iPhone, iPad e Mac. Sem anúncios e sem assinatura.', replay='Replay em vídeo', drag='Arraste para ver o chute quadro a quadro', verdict='Chute para trás no corpo',
 belts='Da faixa branca à faixa preta', white='Chutes no corpo e na cabeça, além do soco', green='Combinações e o golpe especial do seu lutador', free='Grátis', full='Jogo completo',
 faq='Perguntas', qa=[
  ('O Junbi é grátis?', 'Dá para começar de graça: você joga com Marcus Reed, faz o exame de faixa amarela, disputa a primeira luta de um torneio e enfrenta um amigo. O jogo completo é uma compra única: os 10 lutadores, as 17 arenas e todas as faixas até o 3º dan.'),
  ('As regras de taekwondo são reais?', 'Sim, são as regras da World Taekwondo de 2026. Soco no corpo vale 1 ponto; chute no corpo, 2; na cabeça, 3; chute com giro, 4 ou 6. O árbitro dá os comandos em coreano.'),
  ('Dá para jogar offline?', 'Sim. Você só precisa de conexão para enfrentar um amigo.'),
  ('Como enfrento um amigo?', 'Crie uma luta no jogo e envie o código de seis caracteres. Não precisa de cadastro.'),
  ('Do que eu preciso para jogar?', 'De um iPhone ou iPad com iOS 15 ou mais recente, ou de um Mac com chip da Apple. No Mac, você joga com teclado ou controle.')],
 junbi='“Junbi” quer dizer “preparar”', junbi_p='O árbitro diz isso antes de cada luta.', qr='Aponte a câmera do iPhone para cá', lang='Idioma',
 alt='Jogo de taekwondo Junbi: Kim Yuna derruba Park Jin-woo com um chute para trás no corpo em uma arena hanok em Seul')
C['pl'] = dict(
 title='Junbi: gra o olimpijskim taekwondo na iPhone’a, iPada i Maca', desc='Bijatyka według zasad World Taekwondo: 10 zawodników, 17 aren i egzaminy od białego do czarnego pasa. Zacznij za darmo, bez reklam.',
 h1='Olimpijskie taekwondo jako gra walki', lead='Walki według zasad World Taekwondo.',
 cta='Pobierz za darmo z App Store', plat='iPhone, iPad i Mac. Bez reklam i subskrypcji.', replay='Powtórka wideo', drag='Przeciągnij i obejrzyj kopnięcie klatka po klatce', verdict='Kopnięcie w tył w korpus',
 belts='Od białego pasa do czarnego', white='Kopnięcia w korpus i głowę, cios ręką', green='Kombinacje i koronna technika twojego zawodnika', free='Za darmo', full='Pełna gra',
 faq='Pytania', qa=[
  ('Czy Junbi jest za darmo?', 'Możesz zacząć za darmo: grasz jako Marcus Reed, zdajesz egzamin na żółty pas, toczysz pierwszą walkę w turnieju i mierzysz się ze znajomym. Pełna gra to jednorazowy zakup: wszystkich 10 zawodników, 17 aren i wszystkie pasy do 3. dana.'),
  ('Czy zasady taekwondo są prawdziwe?', 'Tak, to zasady World Taekwondo z 2026 roku. Cios ręką w korpus to 1 punkt, kopnięcie w korpus 2, w głowę 3, z obrotu 4 lub 6. Sędzia wydaje komendy po koreańsku.'),
  ('Czy można grać offline?', 'Tak. Internet jest potrzebny tylko do walki ze znajomym.'),
  ('Jak zawalczyć ze znajomym?', 'Utwórz walkę w grze i wyślij znajomemu sześcioznakowy kod. Rejestracja nie jest potrzebna.'),
  ('Na czym można grać?', 'Na iPhonie lub iPadzie z iOS 15 lub nowszym albo na Macu z procesorem Apple. Na Macu grasz na klawiaturze lub padzie.')],
 junbi='„Junbi” znaczy „przygotuj się”', junbi_p='Sędzia mówi to przed każdą walką.', qr='Skieruj tu aparat iPhone’a', lang='Język',
 alt='Gra taekwondo Junbi: Kim Yuna powala Parka Jin-woo kopnięciem w tył w korpus na arenie hanok w Seulu')
C['tr'] = dict(
 title='Junbi: iPhone, iPad ve Mac için olimpik taekwondo oyunu', desc='World Taekwondo kurallarıyla dövüş oyunu: 10 dövüşçü, 17 arena, beyazdan siyaha kuşak sınavları. Ücretsiz başla, reklam yok.',
 h1='Olimpik taekwondo dövüş oyunu', lead='World Taekwondo kurallarıyla dövüşler.',
 cta='App Store’dan ücretsiz indir', plat='iPhone, iPad ve Mac. Reklam yok, abonelik yok.', replay='Video tekrarı', drag='Sürükle, tekmeyi kare kare izle', verdict='Gövdeye geri tekme',
 belts='Beyaz kuşaktan siyah kuşağa', white='Gövdeye ve kafaya tekmeler, yumruk', green='Kombinasyonlar ve dövüşçünün imza hareketi', free='Ücretsiz', full='Tam oyun',
 faq='Sorular', qa=[
  ('Junbi ücretsiz mi?', 'Ücretsiz başlayabilirsin: Marcus Reed ile oynar, sarı kuşak sınavına girer, turnuvanın ilk maçına çıkar ve arkadaşınla dövüşürsün. Tam oyun tek seferlik satın alınır: 10 dövüşçünün hepsi, 17 arena ve 3. dan’a kadar tüm kuşaklar.'),
  ('Taekwondo kuralları gerçek mi?', 'Evet, World Taekwondo’nun 2026 kuralları geçerli. Gövdeye yumruk 1 puan, gövdeye tekme 2, kafaya tekme 3, dönüşlü tekme 4 veya 6 puandır. Hakem komutları Korece verir.'),
  ('İnternetsiz oynanır mı?', 'Evet. İnternet yalnızca arkadaşınla maç yapmak için gerekir.'),
  ('Arkadaşımla nasıl dövüşürüm?', 'Oyunda bir maç oluştur ve arkadaşına altı karakterlik kodu gönder. Kayıt gerekmez.'),
  ('Oynamak için ne gerekir?', 'iOS 15 veya üstü yüklü bir iPhone ya da iPad veya Apple çipli bir Mac. Mac’te klavye ya da oyun koluyla oynanır.')],
 junbi='“Junbi”, “hazır ol” demek', junbi_p='Hakem bunu her maçtan önce söyler.', qr='iPhone kameranı buraya tut', lang='Dil',
 alt='Junbi taekwondo oyunu: Kim Yuna, Seul’deki hanok arenasında gövdeye geri tekmeyle Park Jin-woo’yu yere seriyor')
C['ar'] = dict(
 title='Junbi: لعبة تايكوندو أولمبي على iPhone وiPad وMac', desc='لعبة قتال بقواعد الاتحاد العالمي للتايكوندو: 10 مقاتلين و17 ساحة واختبارات من الحزام الأبيض إلى الأسود. ابدأ مجانًا وبلا إعلانات.',
 h1='لعبة قتال عن التايكوندو الأولمبي', lead='نزالات وفق قواعد الاتحاد العالمي للتايكوندو.',
 cta='حمّلها مجانًا من App Store', plat='على iPhone وiPad وMac. بلا إعلانات ولا اشتراك.', replay='الإعادة بالفيديو', drag='اسحب لمشاهدة الركلة لقطةً بلقطة', verdict='ركلة خلفية إلى الجذع',
 belts='من الحزام الأبيض إلى الأسود', white='الركلات إلى الجذع والرأس، واللكمة', green='سلاسل الضربات والضربة المميّزة لمقاتلك', free='مجانًا', full='اللعبة الكاملة',
 faq='أسئلة', qa=[
  ('هل لعبة Junbi مجانية؟', 'يمكنك البدء مجانًا: تلعب بشخصية ماركوس ريد، وتخوض اختبار الحزام الأصفر والنزال الأول في البطولة، وتُنازل صديقًا. أما اللعبة الكاملة فبعملية شراء واحدة: المقاتلون العشرة جميعًا و17 ساحة وكل الأحزمة حتى الدان الثالث.'),
  ('هل قواعد التايكوندو حقيقية؟', 'نعم، إنها قواعد الاتحاد العالمي للتايكوندو لعام 2026. اللكمة إلى الجذع بنقطة واحدة، والركلة إلى الجذع بنقطتين، وإلى الرأس بثلاث نقاط، والركلة الدوّارة بأربع نقاط أو ست. ويعطي الحكم الأوامر بالكورية.'),
  ('هل يمكن اللعب دون إنترنت؟', 'نعم. تحتاج إلى الإنترنت فقط لمنازلة صديق.'),
  ('كيف أنازل صديقًا؟', 'أنشئ نزالًا في اللعبة وأرسل إلى صديقك الرمز المكوّن من ستة أحرف وأرقام. لا حاجة إلى التسجيل.'),
  ('ما الذي أحتاج إليه للعب؟', 'جهاز iPhone أو iPad بنظام iOS 15 أو أحدث، أو جهاز Mac بشريحة Apple. على Mac تلعب بلوحة المفاتيح أو ذراع التحكم.')],
 junbi='«جونبي» تعني «استعدّ»', junbi_p='يقولها الحكم قبل كل نزال.', qr='وجّه كاميرا iPhone إلى هنا', lang='اللغة',
 alt='لعبة التايكوندو Junbi: كيم يونا تُسقط بارك جين-وو بركلة خلفية إلى الجذع في ساحة هانوك في سيول')
C['ko'] = dict(
 title='Junbi 준비: 올림픽 태권도 게임 | iPhone, iPad, Mac', desc='세계태권도연맹(WT) 규칙으로 겨루는 태권도 격투게임. 선수 10명, 경기장 17곳, 흰띠부터 검은띠까지 이어지는 심사. 무료로 시작하고 광고도 없습니다.',
 h1='올림픽 태권도 |격투게임', lead='세계태권도연맹(WT) 규칙으로 겨룹니다.',
 cta='App Store에서 무료로 시작', plat='iPhone, iPad, Mac. 광고도 구독도 없습니다.', replay='비디오 판독', drag='밀어서 발차기를 한 프레임씩 보세요', verdict='뒤차기 몸통 득점',
 belts='흰띠에서 검은띠까지', white='몸통과 머리 발차기, 주먹 지르기', green='연결 기술과 선수의 주특기', free='무료', full='정식 버전',
 faq='자주 묻는 질문', qa=[
  ('Junbi는 무료인가요?', '무료로 시작할 수 있습니다. 마커스 리드로 노란띠 심사를 보고, 대회 첫 경기를 치르고, 친구와 겨룰 수 있습니다. 정식 버전은 한 번만 구매하면 되며 선수 10명, 경기장 17곳, 3단까지의 모든 띠가 포함됩니다.'),
  ('실제 태권도 규칙인가요?', '네, 2026년 세계태권도연맹(WT) 경기규칙입니다. 몸통 지르기는 1점, 몸통 발차기는 2점, 머리 발차기는 3점, 회전 발차기는 4점 또는 6점입니다. 주심은 한국어로 구령을 내립니다.'),
  ('오프라인으로 할 수 있나요?', '네. 친구와 겨룰 때만 인터넷이 필요합니다.'),
  ('친구와는 어떻게 겨루나요?', '게임에서 경기를 만들고 여섯 자리 코드를 친구에게 보내세요. 회원 가입은 필요 없습니다.'),
  ('어떤 기기가 필요한가요?', 'iOS 15 이상의 iPhone이나 iPad, 또는 Apple 칩이 탑재된 Mac이 필요합니다. Mac에서는 키보드나 게임패드로 플레이합니다.')],
 junbi='준비, 시작!', junbi_p='경기마다 주심이 외치는 “준비” 구령이 게임의 이름입니다.', qr='iPhone 카메라로 비춰 보세요', lang='언어',
 alt='태권도 게임 Junbi: 서울의 한옥 경기장에서 김유나가 몸통 뒤차기로 박진우를 쓰러뜨리는 장면')
C['zh-hans'] = dict(
 title='Junbi：奥运跆拳道格斗游戏，支持 iPhone、iPad 和 Mac', desc='按世界跆拳道联盟（WT）规则对战的跆拳道游戏：10 位选手、17 座场馆，从白带考到黑带。可免费试玩，没有广告。',
 h1='奥运跆拳道|格斗游戏', lead='采用世界跆拳道联盟（WT）规则对战。',
 cta='在 App Store 免费下载', plat='iPhone、iPad 和 Mac。无广告，无订阅。', replay='录像审议', drag='拖动，逐帧回看这一踢', verdict='后踢击中躯干',
 belts='从白带到黑带', white='踢躯干、踢头部，还有直拳', green='组合技和选手专属绝招', free='免费', full='完整版',
 faq='常见问题', qa=[
  ('Junbi 免费吗？', '可以免费试玩：使用马库斯·里德，参加黄带考级，打赛事的首场比赛，还能和好友对战。完整版只需购买一次，包含全部 10 位选手、17 座场馆，以及直到黑带三段的所有带级。'),
  ('游戏采用真实的跆拳道规则吗？', '是的，采用世界跆拳道联盟（WT）2026 年竞赛规则。用拳击中躯干得 1 分，踢躯干 2 分，踢头 3 分，转身踢 4 分或 6 分。裁判用韩语喊口令。'),
  ('可以离线玩吗？', '可以。只有和好友对战时才需要网络。'),
  ('怎么和好友对战？', '在游戏里创建比赛，把 6 位代码发给好友即可，无需注册。'),
  ('需要什么设备？', '运行 iOS 15 或更高版本的 iPhone 或 iPad，或搭载 Apple 芯片的 Mac。在 Mac 上使用键盘或手柄。')],
 junbi='“Junbi”（准备）|是裁判的口令', junbi_p='每场比赛开始前，裁判都会喊这一声。', qr='用 iPhone 相机扫一扫', lang='语言',
 alt='跆拳道游戏 Junbi：金有娜在首尔韩屋赛场用后踢击中躯干，将朴真宇踢倒')
C['zh-hant'] = dict(
 title='Junbi：奧運跆拳道格鬥遊戲，支援 iPhone、iPad 和 Mac', desc='依世界跆拳道總會（WT）規則對戰的跆拳道遊戲：10 位選手、17 座場館，從白帶考到黑帶。可免費試玩，沒有廣告。',
 h1='奧運跆拳道|格鬥遊戲', lead='採用世界跆拳道總會（WT）規則對戰。',
 cta='在 App Store 免費下載', plat='iPhone、iPad 和 Mac。無廣告，無訂閱。', replay='錄影審議', drag='拖曳，逐格回看這一踢', verdict='後踢擊中軀幹',
 belts='從白帶到黑帶', white='踢軀幹、踢頭部，還有正拳', green='組合技和選手專屬招牌技', free='免費', full='完整版',
 faq='常見問題', qa=[
  ('Junbi 免費嗎？', '可以免費試玩：使用馬庫斯·里德，參加黃帶考試，打賽事的首場比賽，還能和好友對戰。完整版只需購買一次，包含全部 10 位選手、17 座場館，以及直到黑帶三段的所有帶級。'),
  ('遊戲採用真實的跆拳道規則嗎？', '是的，採用世界跆拳道總會（WT）2026 年競賽規則。用拳擊中軀幹得 1 分，踢軀幹 2 分，踢頭 3 分，轉身踢 4 分或 6 分。裁判以韓語喊口令。'),
  ('可以離線玩嗎？', '可以。只有和好友對戰時才需要網路。'),
  ('怎麼和好友對戰？', '在遊戲裡建立比賽，把 6 位代碼傳給好友即可，無需註冊。'),
  ('需要什麼裝置？', '執行 iOS 15 或以上版本的 iPhone 或 iPad，或搭載 Apple 晶片的 Mac。在 Mac 上使用鍵盤或遊戲控制器。')],
 junbi='「Junbi」（準備）|是裁判的口令', junbi_p='每場比賽開始前，裁判都會喊這一聲。', qr='用 iPhone 相機掃描', lang='語言',
 alt='跆拳道遊戲 Junbi：金有娜在首爾韓屋賽場以後踢擊中軀幹，將朴真宇踢倒')
C['ja'] = dict(
 title='Junbi：テコンドー格闘ゲーム（iPhone・iPad・Mac）', desc='ワールドテコンドーのルールで戦うテコンドーゲーム。選手10人、17のアリーナ、白帯から黒帯までの昇級・昇段審査。無料で始められ、広告はありません。',
 h1='オリンピック|テコンドーの|格闘ゲーム', lead='ワールドテコンドーのルールで戦います。',
 cta='App Storeで無料ダウンロード', plat='iPhone、iPad、Mac対応。広告もサブスクもなし。', replay='ビデオ判定', drag='ドラッグで蹴りをコマ送り', verdict='胴への後ろ蹴り',
 belts='白帯から黒帯へ', white='胴と頭への蹴り、パンチ', green='コンボと選手の必殺技', free='無料', full='完全版',
 faq='よくある質問', qa=[
  ('Junbiは無料ですか？', '無料で始められます。Marcus Reedを操作して黄帯の審査を受け、大会の初戦に出て、友だちとも対戦できます。完全版は買い切りで、選手10人全員、17のアリーナ、三段までのすべての帯が含まれます。'),
  ('テコンドーのルールは本物ですか？', 'はい。2026年のワールドテコンドー競技規則です。胴へのパンチは1点、胴への蹴りは2点、頭への蹴りは3点、回転蹴りは4点または6点。主審は韓国語で号令をかけます。'),
  ('オフラインで遊べますか？', 'はい。通信が必要なのは友だちとの対戦だけです。'),
  ('友だちと対戦するには？', 'ゲーム内で試合を作り、6文字のコードを友だちに送ってください。登録は不要です。'),
  ('必要な環境は？', 'iOS 15以降のiPhoneかiPad、またはAppleシリコン搭載のMacです。Macではキーボードかゲームパッドで操作します。')],
 junbi='「Junbi」は|「用意」の|号令', junbi_p='試合の前に、主審が必ず「チュンビ」と声をかけます。', qr='iPhoneのカメラをかざしてください', lang='言語', soon='日本語は次のアップデートで追加されます。現在のバージョンは英語で遊べます。',
 alt='テコンドーゲームJunbi：ソウルの韓屋アリーナでKim Yunaが胴への後ろ蹴りでPark Jin-wooを倒す場面')
C['vi'] = dict(
 title='Junbi: game taekwondo Olympic trên iPhone, iPad và Mac', desc='Game đối kháng theo luật World Taekwondo: 10 võ sĩ, 17 sân đấu, thi lên đai từ trắng đến đen. Bắt đầu miễn phí, không quảng cáo.',
 h1='Game đối kháng taekwondo Olympic', lead='Thi đấu theo luật World Taekwondo.',
 cta='Chơi miễn phí trên App Store', plat='iPhone, iPad và Mac. Không quảng cáo, không gói đăng ký.', replay='Xem lại video', drag='Kéo để xem cú đá theo từng khung hình', verdict='Đá hậu vào thân',
 belts='Từ đai trắng đến đai đen', white='Các đòn đá vào thân, đá vào đầu và đòn đấm', green='Combo và tuyệt chiêu của võ sĩ bạn chọn', free='Miễn phí', full='Bản đầy đủ',
 faq='Câu hỏi thường gặp', qa=[
  ('Junbi có miễn phí không?', 'Bạn có thể bắt đầu miễn phí: vào vai Marcus Reed, thi lên đai vàng, đấu trận đầu tiên của giải và đấu với bạn bè. Bản đầy đủ chỉ mua một lần: đủ 10 võ sĩ, 17 sân đấu và mọi cấp đai đến đai đen 3 đẳng.'),
  ('Luật taekwondo trong game có phải luật thật không?', 'Đúng vậy, đó là luật World Taekwondo năm 2026. Đấm vào thân được 1 điểm, đá vào thân 2 điểm, đá vào đầu 3 điểm, đá xoay 4 hoặc 6 điểm. Trọng tài hô khẩu lệnh bằng tiếng Hàn.'),
  ('Có chơi offline được không?', 'Được. Chỉ khi đấu với bạn bè mới cần kết nối mạng.'),
  ('Đấu với bạn bè thế nào?', 'Tạo trận trong game rồi gửi mã gồm sáu ký tự cho bạn bè. Không cần đăng ký tài khoản.'),
  ('Cần thiết bị gì để chơi?', 'iPhone hoặc iPad chạy iOS 15 trở lên, hoặc máy Mac dùng chip Apple. Trên Mac, bạn chơi bằng bàn phím hoặc tay cầm.')],
 junbi='“Junbi” nghĩa là “chuẩn bị”', junbi_p='Trọng tài hô khẩu lệnh này trước mỗi trận.', qr='Hướng camera iPhone vào đây', lang='Ngôn ngữ', soon='Tiếng Việt sẽ có trong bản cập nhật tới. Bản hiện tại chơi bằng tiếng Anh.',
 alt='Game taekwondo Junbi: Kim Yuna hạ gục Park Jin-woo bằng cú đá hậu vào thân tại đấu trường hanok ở Seoul')
C['th'] = dict(
 title='Junbi: เกมเทควันโดโอลิมปิกบน iPhone, iPad และ Mac', desc='เกมต่อสู้ตามกติกา World Taekwondo นักสู้ 10 คน 17 สนาม สอบเลื่อนสายจากขาวถึงดำ เริ่มเล่นฟรี ไม่มีโฆษณา',
 h1='เกมต่อสู้|เทควันโด|โอลิมปิก', lead='ต่อสู้ตามกติกา World Taekwondo',
 cta='เล่นฟรีบน App Store', plat='iPhone, iPad และ Mac ไม่มีโฆษณา ไม่ต้องสมัครสมาชิก', replay='วิดีโอรีเพลย์', drag='ลากเพื่อดูลูกเตะทีละเฟรม', verdict='ถีบกลับหลังเข้าลำตัว',
 belts='จากสายขาวสู่สายดำ', white='เตะลำตัว เตะศีรษะ และชก', green='คอมโบและท่าไม้ตายของนักสู้ที่คุณเลือก', free='ฟรี', full='เกมเต็ม',
 faq='คำถามที่พบบ่อย', qa=[
  ('Junbi เล่นฟรีไหม', 'เริ่มเล่นได้ฟรี คุณเล่นเป็น Marcus Reed สอบสายเหลือง ลงแข่งไฟต์แรกของทัวร์นาเมนต์ และสู้กับเพื่อนได้ เกมเต็มซื้อครั้งเดียว ได้นักสู้ครบ 10 คน 17 สนาม และทุกสายจนถึงดั้ง 3'),
  ('กติกาเทควันโดในเกมเป็นของจริงไหม', 'จริง ใช้กติกา World Taekwondo ปี 2026 ชกลำตัวได้ 1 คะแนน เตะลำตัว 2 คะแนน เตะศีรษะ 3 คะแนน เตะหมุนตัว 4 หรือ 6 คะแนน กรรมการออกคำสั่งเป็นภาษาเกาหลี'),
  ('เล่นแบบออฟไลน์ได้ไหม', 'ได้ ต้องต่อเน็ตเฉพาะตอนสู้กับเพื่อน'),
  ('สู้กับเพื่อนอย่างไร', 'สร้างไฟต์ในเกมแล้วส่งรหัส 6 ตัวให้เพื่อน ไม่ต้องสมัครบัญชี'),
  ('ต้องใช้อุปกรณ์อะไร', 'iPhone หรือ iPad ที่ใช้ iOS 15 ขึ้นไป หรือ Mac ที่ใช้ชิป Apple บน Mac เล่นด้วยคีย์บอร์ดหรือจอยเกม')],
 junbi='“จุนบี” แปลว่า “เตรียมพร้อม”', junbi_p='กรรมการพูดคำนี้ก่อนทุกไฟต์', qr='ใช้กล้อง iPhone สแกนที่นี่', lang='ภาษา', soon='ภาษาไทยจะมาในอัปเดตถัดไป เวอร์ชันปัจจุบันเล่นเป็นภาษาอังกฤษ',
 alt='เกมเทควันโด Junbi: Kim Yuna ถีบกลับหลังเข้าลำตัวจน Park Jin-woo ล้มลงในสนามฮันอกที่โซล')
C['id'] = dict(
 title='Junbi: game taekwondo Olimpiade untuk iPhone, iPad, dan Mac', desc='Game pertarungan dengan aturan World Taekwondo: 10 petarung, 17 arena, ujian sabuk dari putih sampai hitam. Mulai gratis, tanpa iklan.',
 h1='Game pertarungan taekwondo Olimpiade', lead='Pertarungan dengan aturan World Taekwondo.',
 cta='Main gratis di App Store', plat='iPhone, iPad, dan Mac. Tanpa iklan, tanpa langganan.', replay='Tayangan ulang', drag='Geser untuk melihat tendangan frame demi frame', verdict='Tendangan belakang ke badan',
 belts='Dari sabuk putih ke sabuk hitam', white='Tendangan ke badan dan kepala, pukulan', green='Kombo dan jurus andalan petarungmu', free='Gratis', full='Game lengkap',
 faq='Pertanyaan', qa=[
  ('Apakah Junbi gratis?', 'Kamu bisa mulai gratis: bermain sebagai Marcus Reed, mengikuti ujian sabuk kuning, menjalani laga pertama turnamen, dan melawan teman. Game lengkap cukup sekali beli: semua 10 petarung, 17 arena, dan semua sabuk sampai Dan 3.'),
  ('Apakah aturan taekwondonya asli?', 'Ya, ini aturan World Taekwondo tahun 2026. Pukulan ke badan bernilai 1 poin, tendangan ke badan 2, tendangan ke kepala 3, tendangan putar 4 atau 6. Wasit memberi aba-aba dalam bahasa Korea.'),
  ('Bisa dimainkan offline?', 'Bisa. Internet hanya diperlukan untuk melawan teman.'),
  ('Bagaimana cara melawan teman?', 'Buat laga di dalam game, lalu kirim kode enam karakter ke temanmu. Tidak perlu mendaftar.'),
  ('Perangkat apa yang dibutuhkan?', 'iPhone atau iPad dengan iOS 15 atau versi lebih baru, atau Mac dengan chip Apple. Di Mac, kamu bermain dengan keyboard atau gamepad.')],
 junbi='“Junbi” artinya “bersiap”', junbi_p='Wasit mengucapkannya sebelum setiap laga.', qr='Arahkan kamera iPhone ke sini', lang='Bahasa', soon='Bahasa Indonesia hadir di pembaruan berikutnya. Versi saat ini berbahasa Inggris.',
 alt='Game taekwondo Junbi: Kim Yuna menjatuhkan Park Jin-woo dengan tendangan belakang ke badan di arena hanok di Seoul')
C['it'] = dict(
 title='Junbi: gioco di taekwondo olimpico per iPhone, iPad e Mac', desc='Picchiaduro con le regole della World Taekwondo: 10 atleti, 17 arene, esami dalla cintura bianca alla nera. Inizia gratis, senza pubblicità.',
 h1='Picchiaduro di taekwondo olimpico', lead='Combattimenti con le regole della World Taekwondo.',
 cta='Scarica gratis dall’App Store', plat='iPhone, iPad e Mac. Niente pubblicità né abbonamenti.', replay='Video replay', drag='Trascina per vedere il calcio fotogramma per fotogramma', verdict='Calcio all’indietro al corpo',
 belts='Dalla cintura bianca alla nera', white='Calci al corpo e alla testa, pugno', green='Le combo e il colpo speciale del tuo atleta', free='Gratis', full='Gioco completo',
 faq='Domande', qa=[
  ('Junbi è gratis?', 'Puoi iniziare gratis: giochi con Marcus Reed, sostieni l’esame di cintura gialla, disputi il primo incontro di un torneo e sfidi un amico. Il gioco completo è un acquisto unico: tutti e 10 gli atleti, le 17 arene e tutte le cinture fino al 3° dan.'),
  ('Le regole del taekwondo sono quelle vere?', 'Sì, sono le regole 2026 della World Taekwondo. Un pugno al corpo vale 1 punto, un calcio al corpo 2, alla testa 3, un calcio girato 4 o 6. L’arbitro dà i comandi in coreano.'),
  ('Si può giocare offline?', 'Sì. La connessione serve solo per sfidare un amico.'),
  ('Come sfido un amico?', 'Crea un incontro nel gioco e mandagli il codice di sei caratteri. Nessuna registrazione.'),
  ('Che cosa serve per giocare?', 'Un iPhone o un iPad con iOS 15 o successivo, oppure un Mac con chip Apple. Sul Mac si gioca con tastiera o gamepad.')],
 junbi='«Junbi» vuol dire «pronti»', junbi_p='L’arbitro lo dice prima di ogni incontro.', qr='Inquadra il codice con l’iPhone', lang='Lingua', soon='L’italiano arriva con il prossimo aggiornamento. La versione attuale è in inglese.',
 alt='Gioco di taekwondo Junbi: Kim Yuna atterra Park Jin-woo con un calcio all’indietro al corpo in un’arena hanok a Seul')

FIGHTERS = 'yuna astrid lucia amara valeria tommy gleb rafael kerem marcus'.split()
# one plain fact about each fighter, in the order of FIGHTERS; the moves are listed beside it
_BIO = {
 'en': 'The fastest fighter in the game.|179 cm. Keeps opponents away with her front leg.|Counter-attacks with turning kicks.|The longest legs in the tournament and a strong back kick.|Keeps attacking and kicks in series.|The reigning champion. Good at everything.|190 cm. Stops attacks with his front leg.|Waits for a mistake and answers with a back kick.|Attacks with full 360° turns.|188 cm. Reaches the head from a distance.',
 'ru': 'Самая быстрая из всех.|179 см. Держит соперника на расстоянии передней ногой.|Контратакует ударами с разворота.|Самые длинные ноги турнира и сильный удар назад.|Всё время атакует, бьёт сериями.|Действующий чемпион. Умеет всё.|190 см. Останавливает атаки передней ногой.|Ждёт ошибки и отвечает ударом назад.|Атакует с полным оборотом на 360°.|188 см. Достаёт до головы издалека.',
 'fr': 'La plus rapide de tous.|179 cm. Tient l’adversaire à distance avec la jambe avant.|Contre-attaque avec des coups de pied tournants.|Les plus longues jambes du tournoi et un coup de pied arrière puissant.|Attaque sans cesse et enchaîne les coups.|Le champion en titre. Bon partout.|190 cm. Arrête les attaques avec la jambe avant.|Attend l’erreur et répond d’un coup de pied arrière.|Attaque avec des tours complets à 360°.|188 cm. Touche la tête de loin.',
 'de': 'Die Schnellste von allen.|179 cm. Hält Gegner mit dem vorderen Bein auf Abstand.|Kontert mit Drehtritten.|Die längsten Beine im Turnier und ein starker Rückwärtstritt.|Greift ständig an und tritt in Serie.|Der amtierende Champion. Kann alles.|190 cm. Stoppt Angriffe mit dem vorderen Bein.|Wartet auf einen Fehler und antwortet mit einem Rückwärtstritt.|Greift mit vollen 360°-Drehungen an.|188 cm. Erreicht den Kopf aus der Distanz.',
 'es': 'La más rápida de todos.|179 cm. Mantiene a distancia al rival con la pierna delantera.|Contraataca con patadas giratorias.|Las piernas más largas del torneo y una fuerte patada hacia atrás.|Ataca sin parar y encadena patadas.|El vigente campeón. Bueno en todo.|190 cm. Frena los ataques con la pierna delantera.|Espera el error y responde con una patada hacia atrás.|Ataca con giros completos de 360°.|188 cm. Llega a la cabeza desde lejos.',
 'pt-br': 'A mais rápida de todos.|179 cm. Mantém o adversário longe com a perna da frente.|Contra-ataca com chutes giratórios.|As pernas mais longas do torneio e um forte chute para trás.|Ataca sem parar e chuta em sequência.|O atual campeão. Bom em tudo.|190 cm. Interrompe os ataques com a perna da frente.|Espera o erro e responde com um chute para trás.|Ataca com giros completos de 360°.|188 cm. Alcança a cabeça de longe.',
 'pl': 'Najszybsza ze wszystkich.|179 cm. Trzyma rywali na dystans przednią nogą.|Kontruje kopnięciami z obrotu.|Najdłuższe nogi w turnieju i mocne kopnięcie w tył.|Ciągle atakuje i kopie seriami.|Obecny mistrz. Dobry we wszystkim.|190 cm. Zatrzymuje ataki przednią nogą.|Czeka na błąd i odpowiada kopnięciem w tył.|Atakuje z pełnym obrotem o 360°.|188 cm. Sięga głowy z daleka.',
 'tr': 'Oyunun en hızlı dövüşçüsü.|179 cm. Rakibi ön bacağıyla uzakta tutar.|Dönüşlü tekmelerle karşı atak yapar.|Turnuvanın en uzun bacakları ve güçlü bir geri tekme.|Durmadan saldırır, art arda tekme atar.|Son şampiyon. Her konuda iyi.|190 cm. Atakları ön bacağıyla durdurur.|Rakibinin hatasını bekler ve geri tekmeyle karşılık verir.|Tam 360° dönüşlerle saldırır.|188 cm. Kafaya uzaktan yetişir.',
 'ar': 'الأسرع بين الجميع.|179 سم. تُبقي الخصم بعيدًا بساقها الأمامية.|ترد على الهجوم بركلات دوّارة.|أطول ساقين في البطولة وركلة خلفية قوية.|تهاجم باستمرار وتسدّد ركلات متتالية.|حامل اللقب. بارع في كل شيء.|190 سم. يوقف الهجمات بساقه الأمامية.|ينتظر الخطأ ويرد بركلة خلفية.|يهاجم بدورات كاملة 360°.|188 سم. يصل إلى الرأس من بعيد.',
 'ko': '가장 빠른 선수입니다.|179cm. 앞발로 상대와 거리를 둡니다.|회전 발차기로 받아칩니다.|대회에서 가장 긴 다리와 강한 뒤차기.|쉬지 않고 공격하며 연속으로 찹니다.|현 챔피언. 모든 기술에 능합니다.|190cm. 앞발로 공격을 끊습니다.|실수를 기다렸다가 뒤차기로 받아칩니다.|360° 회전으로 공격합니다.|188cm. 먼 거리에서도 머리를 찹니다.',
 'zh-hans': '所有选手中速度最快。|179 厘米。用前腿与对手保持距离。|用转身踢反击。|全场最长的腿，后踢有力。|不停进攻，连续出腿。|现任冠军，样样都强。|190 厘米。用前腿截停进攻。|等对手失误，再用后踢反击。|用 360° 转身进攻。|188 厘米。远距离也能踢到头部。',
 'zh-hant': '所有選手中速度最快。|179 公分。用前腿與對手保持距離。|用轉身踢反擊。|全場最長的腿，後踢有力。|不停進攻，連續出腿。|現任冠軍，樣樣都強。|190 公分。用前腿截停進攻。|等對手失誤，再用後踢反擊。|用 360° 轉身進攻。|188 公分。遠距離也能踢到頭部。',
 'ja': '全選手の中で最速。|179cm。前足で相手を遠ざける。|回転蹴りでカウンターを狙う。|大会一長い脚と、強い後ろ蹴り。|休まず攻め、連続で蹴る。|現王者。何でもこなす。|190cm。前足で攻撃を止める。|ミスを待ち、後ろ蹴りで返す。|360°の回転で攻める。|188cm。遠くからでも頭に届く。',
 'vi': 'Võ sĩ nhanh nhất trong game.|179 cm. Dùng chân trước giữ khoảng cách với đối thủ.|Phản công bằng các đòn đá xoay.|Đôi chân dài nhất giải và cú đá hậu mạnh.|Tấn công liên tục, ra đòn đá liên hoàn.|Đương kim vô địch. Giỏi mọi mặt.|190 cm. Dùng chân trước chặn đòn tấn công.|Chờ đối thủ mắc lỗi rồi đáp trả bằng cú đá hậu.|Tấn công bằng những cú xoay 360°.|188 cm. Đá tới đầu từ xa.',
 'th': 'เร็วที่สุดในบรรดานักสู้ทั้งหมด|179 ซม. ใช้ขาหน้ากันคู่ต่อสู้ให้อยู่ห่าง|สวนกลับด้วยลูกเตะหมุนตัว|ขายาวที่สุดในรายการ ถีบกลับหลังได้แรง|บุกไม่หยุดและเตะต่อเนื่อง|แชมป์คนปัจจุบัน เก่งทุกด้าน|190 ซม. ใช้ขาหน้าหยุดการบุก|รอให้คู่ต่อสู้พลาดแล้วสวนด้วยลูกถีบกลับหลัง|บุกด้วยการหมุนตัว 360°|188 ซม. เตะถึงศีรษะจากระยะไกล',
 'id': 'Yang tercepat di antara semua petarung.|179 cm. Menjaga jarak dari lawan dengan kaki depan.|Menyerang balik dengan tendangan putar.|Kaki terpanjang di turnamen dan tendangan belakang yang kuat.|Terus menyerang dan menendang beruntun.|Juara bertahan. Hebat dalam segala hal.|190 cm. Menghentikan serangan dengan kaki depan.|Menunggu kesalahan lalu membalas dengan tendangan belakang.|Menyerang dengan putaran penuh 360°.|188 cm. Bisa menendang kepala dari jauh.',
 'it': 'La più veloce di tutti.|179 cm. Tiene lontano l’avversario con la gamba davanti.|Contrattacca con calci girati.|Le gambe più lunghe del torneo e un forte calcio all’indietro.|Attacca senza sosta e calcia in serie.|Il campione in carica. Bravo in tutto.|190 cm. Ferma gli attacchi con la gamba davanti.|Aspetta l’errore e risponde con un calcio all’indietro.|Attacca con giri completi di 360°.|188 cm. Arriva alla testa da lontano.',
}
_BIO['es-mx'] = _BIO['es']
BIO = {(l, i): b for l, v in _BIO.items() for i, b in zip(FIGHTERS, v.split('|'))}
# instead of the game's own short lines: what a belt opens
O = {
 'ru': {'yellow': 'Удар сверху, крюк и удар назад', 'red': 'Удары в прыжке', 'black': 'Удары с оборотом на 360° и вертушка в прыжке'},
 'es': {'yellow': 'Patadas de hacha, de gancho y hacia atrás', 'blue': 'Patadas de gancho giratorio y tornado', 'red': 'Patadas en salto', 'black': 'Patada con giro de 360° y gancho giratorio en salto'},
 'pl': {'yellow': 'Kopnięcia: opadające, hakowe i w tył', 'red': 'Kopnięcia w wyskoku', 'black': 'Kopnięcie z obrotem 360° i hak z obrotu w wyskoku', 'blue': 'Kopnięcie hakowe z obrotu i tornado'},
 'vi': {'red': 'Các đòn đá bay', 'black': 'Đá xoay 360° và nhảy đá móc xoay sau', 'blue': 'Đá móc xoay sau và đá lốc xoáy'},
 'id': {'yellow': 'Tendangan cangkul, kait, dan belakang', 'blue': 'Tendangan kait putar dan tendangan tornado', 'black': 'Tendangan putar 360° dan tendangan kait putar lompat'},
 'it': {'yellow': 'Calci ad ascia, a gancio e all’indietro', 'red': 'Calci in salto', 'blue': 'Calci a gancio girato e tornado', 'black': 'Calcio a 360° e gancio girato in salto'},
 'de': {'yellow': 'Axttritt, Hakentritt und Rückwärtstritt', 'black': '360°-Tritt und gedrehter Hakentritt im Sprung', 'blue': 'Gedrehter Hakentritt und Tornado-Tritt'},
 'es-mx': {'yellow': 'Patadas de hacha, de gancho y hacia atrás', 'blue': 'Patadas de gancho giratorio y tornado', 'red': 'Patadas en salto', 'black': 'Patada con giro de 360° y gancho giratorio en salto'},
 'en': {'yellow': 'Axe kick, hook kick and back kick', 'blue': 'Spinning hook kick and tornado kick', 'red': 'Jumping kicks', 'black': '360° kick and jumping spinning hook kick'},
 'fr': {'yellow': 'Coups de pied marteau, crochet et arrière', 'blue': 'Coups de pied crochet tournant et tornade', 'red': 'Coups de pied sautés', 'black': 'Coup de pied à 360° et crochet tournant sauté'},
 'pt-br': {'yellow': 'Chutes machado, gancho e para trás', 'blue': 'Chutes gancho giratório e tornado', 'red': 'Chutes com salto', 'black': 'Chute de 360° e gancho giratório com salto'},
 'tr': {'black': '360° tekme ve sıçramalı dönüşlü çengel'},
 'zh-hans': {'black': '360° 横踢和腾空后旋踢'},
 'zh-hant': {'black': '360° 旋踢和騰空後旋踢'},
 'ar': {'red': 'الركلات بالقفز', 'black': 'ركلة 360° والركلة الخطّافية الدوّارة بالقفز'},
 'th': {'black': 'เตะหมุน 360° และกระโดดเตะจระเข้ฟาดหาง'},
}
# exam, buy, sig, ten
X = {
 'en': {'buy': 'One purchase, yours for good.'},
 'ru': {'buy': 'Одна покупка навсегда.', 'exam': 'Пхумсэ Тэгук, бой и разбивание досок. Экзамены на дан — в Сеуле.', 'sig': 'Коронный приём', 'ten': '10 бойцов из 9 стран, у\xa0каждого свой коронный приём'},
 'fr': {'buy': 'Un seul achat, pour toujours.'},
 'de': {'buy': 'Einmal kaufen, für immer spielen.'},
 'es': {'buy': 'Una sola compra, para siempre.', 'exam': 'Poomsae Taegeuk, combate y rompimiento de tablas. Exámenes de dan en Seúl.'},
 'pt-br': {'buy': 'Uma única compra, para sempre.', 'exam': 'Poomsae Taegeuk, luta e quebramento de tábuas. Exames de dan em Seul.'},
 'pl': {'buy': 'Jeden zakup na zawsze.', 'exam': 'Poomsae Taegeuk, walka i rozbijanie desek. Egzaminy na stopnie dan w Seulu.', 'sig': 'Koronna technika', 'ten': '10 zawodników z 9 krajów, każdy ze swoją koronną techniką'},
 'tr': {'buy': 'Bir kez satın al, hep senin olsun.', 'exam': 'Taegeuk poomsae, maç ve tahta kırma. Dan sınavları Seul’de.'},
 'ar': {'buy': 'شراء لمرة واحدة، واللعبة لك إلى الأبد.'},
 'ko': {'buy': '한 번 구매로 계속 이용하세요.', 'exam': '태극 품새, 겨루기, 격파. 단 심사는 서울에서 봅니다.'},
 'zh-hans': {'buy': '一次购买，永久拥有。'},
 'zh-hant': {'buy': '一次購買，永久擁有。'},
 'ja': {'buy': '買い切りで、ずっと遊べます。'},
 'vi': {'buy': 'Mua một lần, chơi mãi.'},
 'th': {'buy': 'ซื้อครั้งเดียว เล่นได้ตลอดไป', 'exam': 'พุมเซ่แทกึก ไฟต์ และทำลายแผ่นไม้ ส่วนการสอบดั้งจัดที่โซล', 'ten': 'นักสู้ 10 คน จาก 9 ประเทศ แต่ละคนมีท่าไม้ตายของตัวเอง'},
 'id': {'buy': 'Sekali beli untuk selamanya.', 'sig': 'Jurus andalan'},
 'it': {'buy': 'Un acquisto, per sempre.', 'exam': 'Poomsae Taegeuk, incontro e rottura di tavolette. Esami di dan a Seul.', 'sig': 'Colpo speciale'},
 'es-mx': {'buy': 'Una sola compra, para siempre.', 'exam': 'Poomsae Taegeuk, combate y rompimiento de tablas. Exámenes de dan en Seúl.', 'ten': '10 peleadores de 9 países, cada uno con su especialidad'},
}
# the moves of a signature
SIG = {
 'en': {'astrid': 'three front-leg kicks', 'tommy': 'two front-leg kicks, spinning hook', 'marcus': 'range-finding kick, head kick, spinning hook'},
 'ru': {'yuna': 'удар в голову и удар назад', 'astrid': 'три удара передней ногой', 'lucia': 'круговой удар и торнадо', 'amara': 'удар назад в прыжке и круговой в голову', 'valeria': 'два круговых удара и удар сверху', 'tommy': 'два удара передней ногой и вертушка', 'gleb': 'боковой удар в прыжке и удар в голову', 'rafael': 'удар рукой и удар назад', 'kerem': 'круговой удар и круговой с оборотом на 360°', 'marcus': 'пробный удар, удар в голову и вертушка'},
 'fr': {'astrid': 'trois coups de la jambe avant', 'tommy': 'deux coups de la jambe avant, crochet tournant', 'valeria': 'deux coups de pied circulaires, coup de pied marteau', 'marcus': 'coup de pied d’approche, coup de pied à la tête, crochet tournant', 'amara': 'coup de pied arrière sauté, puis circulaire à la tête'},
 'de': {'astrid': 'drei Tritte mit dem vorderen Bein', 'tommy': 'zwei Tritte mit dem vorderen Bein, gedrehter Hakentritt', 'marcus': 'Abtasten, Kopftritt, gedrehter Hakentritt', 'kerem': 'Halbkreistritt, 360°-Halbkreistritt', 'lucia': 'Halbkreistritt, Tornado', 'amara': 'Rückwärtstritt im Sprung, dann Halbkreistritt zum Kopf', 'valeria': 'zwei Halbkreistritte, Axttritt'},
 'es': {'astrid': 'tres patadas con la pierna delantera', 'tommy': 'dos patadas con la pierna delantera, gancho giratorio', 'marcus': 'patada de tanteo, patada a la cabeza, gancho giratorio'},
 'pt-br': {'astrid': 'três chutes com a perna da frente', 'tommy': 'dois chutes com a perna da frente, gancho giratório', 'marcus': 'chute para medir a distância, chute na cabeça, gancho giratório', 'amara': 'chute para trás com salto e depois circular na cabeça'},
 'pl': {'astrid': 'trzy kopnięcia przednią nogą', 'tommy': 'dwa kopnięcia przednią nogą, hak z obrotu', 'valeria': 'dwa kopnięcia okrężne, kopnięcie opadające', 'marcus': 'kopnięcie badające dystans, kopnięcie w głowę, hak z obrotu'},
 'tr': {'astrid': 'ön bacakla üç tekme', 'tommy': 'ön bacakla iki tekme, dönüşlü çengel'},
 'ar': {'astrid': 'ثلاث ركلات بالساق الأمامية', 'tommy': 'ركلتان بالساق الأمامية، ركلة خطّافية دوّارة', 'marcus': 'ركلة لجسّ المسافة، ركلة إلى الرأس، ركلة خطّافية دوّارة'},
 'ko': {'astrid': '앞발 차기 세 번', 'tommy': '앞발 차기 두 번, 뒤후려차기'},
 'th': {'astrid': 'เตะขาหน้าสามครั้ง', 'tommy': 'เตะขาหน้าสองครั้ง จระเข้ฟาดหาง', 'marcus': 'เตะหยั่งระยะ เตะศีรษะ จระเข้ฟาดหาง', 'yuna': 'เตะศีรษะ ถีบกลับหลัง', 'gleb': 'กระโดดถีบข้าง เตะศีรษะ', 'amara': 'กระโดดถีบกลับหลังแล้วเตะเฉียงเข้าศีรษะ'},
 'vi': {'astrid': 'ba cú đá chân trước', 'lucia': 'đá vòng cầu, đá lốc xoáy', 'amara': 'nhảy đá hậu, đá vòng cầu vào đầu', 'valeria': 'hai cú đá vòng cầu, đá chẻ', 'tommy': 'hai cú đá chân trước, đá móc xoay sau', 'kerem': 'đá vòng cầu, đá vòng cầu 360°', 'marcus': 'đá dò tầm, đá đầu, đá móc xoay sau', 'gleb': 'nhảy đá ngang, đá đầu'},
 'id': {'yuna': 'tendangan ke kepala, tendangan belakang', 'astrid': 'tiga tendangan kaki depan', 'lucia': 'tendangan melingkar, tornado', 'amara': 'tendangan belakang lompat, tendangan melingkar ke kepala', 'valeria': 'dua tendangan melingkar, tendangan cangkul', 'tommy': 'dua tendangan kaki depan, tendangan kait putar', 'gleb': 'tendangan samping lompat, tendangan ke kepala', 'rafael': 'pukulan, tendangan belakang', 'kerem': 'tendangan melingkar, tendangan melingkar 360°', 'marcus': 'tendangan pengukur jarak, tendangan ke kepala, tendangan kait putar'},
 'it': {'yuna': 'calcio alla testa e calcio all’indietro', 'astrid': 'tre calci con la gamba davanti', 'lucia': 'calcio circolare e tornado', 'amara': 'calcio all’indietro in salto e circolare alla testa', 'valeria': 'due calci circolari e calcio ad ascia', 'tommy': 'due calci con la gamba davanti e gancio girato', 'gleb': 'calcio laterale in salto e calcio alla testa', 'rafael': 'pugno e calcio all’indietro', 'kerem': 'calcio circolare e circolare a 360°', 'marcus': 'calcio per misurare la distanza, calcio alla testa e gancio girato'},
 'es-mx': {'astrid': 'tres patadas con la pierna delantera', 'tommy': 'dos patadas con la pierna delantera, gancho giratorio', 'marcus': 'patada de tanteo, patada a la cabeza, gancho giratorio', 'rafael': 'golpe de puño, patada hacia atrás'},
 'zh-hans': {'tommy': '前腿踢两次、后旋踢', 'amara': '腾空后踢，接着横踢头部', 'gleb': '腾空侧踢、踢头'},
 'zh-hant': {'amara': '騰空後踢，接著旋踢頭部', 'gleb': '騰空側踢、踢頭'},
 'ja': {'lucia': '回し蹴り、トルネードキック'},
}
