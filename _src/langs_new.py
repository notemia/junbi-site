# Privacy policy and support in Japanese, Vietnamese, Thai, Indonesian and Italian (2026-12-22), the languages the game got after 1.0.7.
# The same policy as the English page of 12 December 2026 (langs.py + extra.py + stats.py), written here already merged: build.py adds these to langs.L
# after the merge. When the policy changes, change it here too. Names of screens and buttons are the game's own (Tools/loc/lang/<code>.tsv).
N = {}

N['ja'] = dict(
 name='Junbi', tag='オリンピックテコンドー', home='ホーム', privacy='プライバシーポリシー', support='サポート', updated='最終更新日：2026年12月12日',
 priv_title='プライバシーポリシー', priv_intro='本ポリシーは、Notemiaのアプリ「Junbi: Olympic Taekwondo」がお客様のデータをどのように扱うかを説明するものです。',
 sections=[
  ('概要', ['Junbiではアカウントの作成は不要です。広告もトラッキングもありません。Notemiaがお客様の個人データを収集、保存、販売することはありません。ゲームが送信するのは、以下で説明する匿名の利用統計だけです。']),
  ('端末内に保存されるもの', ['進行状況、設定、選んだ選手、ランキング、保存したリプレイは、お使いの端末にのみ保存されます。Notemiaが見ることはできません。アプリを削除すると、これらも削除されます。']),
  ('完全版', ['Junbiは無料でダウンロードでき、完全版は1回限りのアプリ内購入です。購入手続きと請求は、ゲームを入手したストアが行います。iPhone、iPad、MacではAppleがお客様のApple Accountを通じて、AndroidではGoogle Playがお客様のGoogleアカウントを通じて処理します。お名前、アカウント、お支払い情報がNotemiaに伝わることはありません。アプリがストアから受け取るのは完全版が購入済みかどうかの情報だけで、完全版の利用開始と、お持ちの他の端末での復元に使われます。']),
  ('Game Center（任意）', ['Game Centerにサインインしている場合、ゲームはランキングポイント、勝利数、達成項目をAppleのGame Centerに送信します。これらはお客様のGame Centerプロフィールとともに、Game Centerのランキングと達成項目に表示されます。この情報はAppleが自社のプライバシーポリシーに従って取り扱い、NotemiaがGame Centerのプロフィールを受け取ることはありません。Game Centerは端末の設定でオフにできます。Game CenterはApple製品専用の機能で、Android版では使用しません。']),
  ('匿名の利用統計', ['ゲームのどの部分が使われているかを知り、不具合を見つけて修正するため、ゲームは匿名のイベントをTelemetryDeck（TelemetryDeck GmbH、ドイツ）に送信します。TelemetryDeckはプライバシーを重視した分析サービスです。送信されるのは、ゲームが起動された、試合が終わった、購入画面が表示された、完全版が購入された、といったイベントと、アプリのバージョン、端末の機種、OS、言語、プログラムエラーの種類です。利用者の集計に使われるのは、ゲームの初回起動時に端末上で作られる乱数だけで、この乱数は送信前にハッシュ化されます。お名前、ニックネーム、ストアのアカウント、Game Centerのプロフィール、他のアプリとは結び付けられず、広告やトラッキングにも使われません。NotemiaがIPアドレスを受け取ることはありません。詳しくは{td}もご覧ください。']),
  ('フレンド対戦（任意）', ['オンライン対戦は、お客様が選んだときにだけ始まります。2人のプレイヤーをつなぐため、ゲームはUnity Technologiesが提供するUnity Gaming Services（AuthenticationとRelay）を使用します。利用時には、Unityが匿名のプレイヤーIDを作成し、短い参加コードを発行します。また、お友だちとの接続と端末間での試合データの中継のために、IPアドレスなどのネットワークデータを処理します。Notemiaがこれらのデータを受け取ったり保存したりすることはありません。Unityによるデータの取り扱いについては{unity}をご覧ください。', 'フレンド対戦を使わなければ、これらの処理は一切行われません。']),
  ('お子様について', ['Junbiは、お子様を含むいかなる方からも、個人情報を意図的に収集することはありません。ゲームにはチャットもプロフィールもなく、個人情報を共有する手段はありません。']),
  ('本ポリシーの変更', ['本ポリシーを変更する場合は、新しい日付を付けた改定版をこのページに掲載します。']),
  ('お問い合わせ', ['プライバシーに関するご質問：{mail}']),
 ], unity_label='Unityのプライバシーポリシー', td_label='TelemetryDeckのプライバシーポリシー',
 sup_title='サポート', sup_intro='Junbiについてお困りのことがありましたら、メールでお問い合わせください。できるだけ早くお返事します。', sup_mail='メール', sup_faq='よくある質問',
 faq=[
  ('友だちとオンラインで対戦するには？', '「フレンド対戦」を開きます。一人が試合を作って短いコードを共有し、もう一人がそのコードを入力します。どちらの端末もインターネット接続が必要です。'),
  ('友だちのコードが使えません。', 'コードが正しく入力されているか、最近作られたものかを確認してください。それでもつながらない場合は、新しい試合を作り、新しいコードを共有してください。ネットワーク（Wi-Fiとモバイル通信）を切り替えると解決することもあります。'),
  ('進行状況を別の端末に移せますか？', '進行状況は端末にのみ保存されます。アカウントやクラウド同期がないため自動では移せません。アプリを削除すると進行状況も消えます。'),
  ('完全版を購入しました。別の端末で使うには？', '購入時と同じアカウント（iPhone、iPad、MacではApple Account、AndroidではGoogleアカウント）でサインインし、ロックされているモードを開いて「購入を復元」をタップしてください。Androidでは、通常は自動的に復元されます。Appleで購入したものをAndroidに引き継ぐことはできません。その逆も同様です。'),
  ('言語を変えるには？', 'メインメニューの「設定」を開き、一覧から言語を選んでください。'),
  ('不具合を報告するには？', '端末の機種、OSのバージョン、起きたことの簡単な説明をメールでお送りください。スクリーンショットがあると助かります。'),
 ], more_priv='ゲームが使用するデータについては、プライバシーポリシーをご覧ください。', lang_label='言語',
)

N['vi'] = dict(
 name='Junbi', tag='Taekwondo Olympic', home='Trang chủ', privacy='Chính sách quyền riêng tư', support='Hỗ trợ', updated='Cập nhật lần cuối: ngày 12 tháng 12 năm 2026',
 priv_title='Chính sách quyền riêng tư', priv_intro='Chính sách này mô tả cách ứng dụng Junbi: Olympic Taekwondo (của Notemia) xử lý dữ liệu của bạn.',
 sections=[
  ('Tóm tắt', ['Junbi không yêu cầu bạn tạo tài khoản. Game không có quảng cáo và không theo dõi bạn. Notemia không thu thập, lưu trữ hay bán dữ liệu cá nhân của bạn: game chỉ gửi số liệu sử dụng ẩn danh, được mô tả bên dưới.']),
  ('Những gì được lưu trên thiết bị của bạn', ['Tiến trình, cài đặt, võ sĩ đã chọn, thứ hạng và các bản xem lại đã lưu chỉ được lưu trên thiết bị của bạn. Chúng tôi không thể xem được. Khi bạn xóa ứng dụng, các dữ liệu này cũng bị xóa.']),
  ('Bản đầy đủ', ['Bạn có thể tải Junbi miễn phí; bản đầy đủ là một giao dịch mua trong ứng dụng, chỉ mua một lần. Giao dịch do cửa hàng nơi bạn tải game xử lý và tính phí: Apple qua Tài khoản Apple của bạn trên iPhone, iPad và Mac, hoặc Google Play qua Tài khoản Google của bạn trên Android. Chúng tôi không bao giờ thấy tên, tài khoản hay thông tin thanh toán của bạn: ứng dụng chỉ được cửa hàng cho biết bản đầy đủ đã được mua hay chưa để mở khóa và khôi phục trên các thiết bị khác của bạn.']),
  ('Game Center (không bắt buộc)', ['Nếu bạn đã đăng nhập Game Center, game sẽ gửi điểm xếp hạng, số trận thắng và thành tích của bạn tới Game Center của Apple. Chúng hiển thị trong bảng xếp hạng và mục thành tích ở đó, dưới tên hồ sơ Game Center của bạn. Apple xử lý các dữ liệu này theo chính sách quyền riêng tư của mình; Notemia không nhận được hồ sơ Game Center của bạn. Bạn có thể tắt Game Center trong phần cài đặt của thiết bị. Game Center chỉ có trên thiết bị Apple; phiên bản Android không dùng đến.']),
  ('Số liệu sử dụng ẩn danh', ['Để biết phần nào của game được sử dụng và để tìm, sửa lỗi, game gửi các sự kiện ẩn danh tới TelemetryDeck (TelemetryDeck GmbH, Đức), một dịch vụ phân tích được xây dựng theo hướng ưu tiên quyền riêng tư: chẳng hạn game đã được mở, một trận đấu đã kết thúc, màn hình mua hàng đã hiển thị hoặc bản đầy đủ đã được mua, kèm theo phiên bản ứng dụng, mẫu thiết bị, hệ điều hành, ngôn ngữ và loại lỗi chương trình. Bạn chỉ được đếm dưới dạng một số ngẫu nhiên, được tạo trên thiết bị trong lần mở game đầu tiên và được băm (hash) trước khi gửi. Số này không gắn với tên, biệt danh, tài khoản cửa hàng, hồ sơ Game Center của bạn hay bất kỳ ứng dụng nào khác, và không được dùng để quảng cáo hay theo dõi. Notemia không nhận được địa chỉ IP của bạn. Xem thêm {td}.']),
  ('Đấu với bạn bè (không bắt buộc)', ['Chế độ chơi trực tuyến chỉ bắt đầu khi bạn chọn. Để kết nối hai người chơi, game sử dụng Unity Gaming Services (Authentication và Relay) do Unity Technologies cung cấp. Khi bạn dùng tính năng này, Unity tạo một mã người chơi ẩn danh, cấp một mã tham gia ngắn và xử lý dữ liệu mạng như địa chỉ IP của bạn để kết nối bạn với bạn bè và truyền dữ liệu trận đấu giữa hai thiết bị. Notemia không nhận và không lưu trữ dữ liệu này. Cách Unity xử lý dữ liệu được mô tả trong {unity}.', 'Nếu bạn không bao giờ dùng “Đấu với bạn bè”, những việc trên sẽ không xảy ra.']),
  ('Trẻ em', ['Junbi không cố ý thu thập thông tin cá nhân của bất kỳ ai, kể cả trẻ em. Game không có tính năng trò chuyện, không có hồ sơ người chơi và không có cách nào để chia sẻ thông tin cá nhân.']),
  ('Thay đổi chính sách', ['Nếu chính sách này thay đổi, phiên bản mới sẽ được đăng trên trang này kèm ngày cập nhật mới.']),
  ('Liên hệ', ['Câu hỏi về quyền riêng tư: {mail}.']),
 ], unity_label='Chính sách quyền riêng tư của Unity', td_label='chính sách quyền riêng tư của TelemetryDeck',
 sup_title='Hỗ trợ', sup_intro='Bạn cần giúp đỡ với Junbi? Hãy gửi email cho chúng tôi, chúng tôi sẽ trả lời sớm nhất có thể.', sup_mail='Email', sup_faq='Câu hỏi thường gặp',
 faq=[
  ('Làm sao để đấu trực tuyến với bạn bè?', 'Mở “Đấu với bạn bè”. Một người tạo trận và gửi mã ngắn, người kia nhập mã đó. Cả hai thiết bị đều cần kết nối internet.'),
  ('Mã của bạn bè không dùng được.', 'Hãy kiểm tra xem mã có được nhập đúng và mới được tạo gần đây không. Nếu vẫn không được, hãy tạo trận mới và gửi mã mới. Đôi khi đổi mạng (Wi-Fi hoặc di động) sẽ giúp ích.'),
  ('Tôi có thể chuyển tiến trình sang thiết bị khác không?', 'Tiến trình chỉ được lưu trên thiết bị. Game không có tài khoản hay đồng bộ đám mây nên không thể tự động chuyển, và khi xóa ứng dụng thì tiến trình cũng mất.'),
  ('Tôi đã mua bản đầy đủ. Làm sao để dùng trên thiết bị khác?', 'Hãy đăng nhập bằng chính tài khoản bạn đã dùng để mua (Tài khoản Apple trên iPhone, iPad và Mac, Tài khoản Google trên Android), mở một chế độ đang khóa bất kỳ và chạm vào “Khôi phục mua hàng”. Trên Android, giao dịch mua thường tự được khôi phục. Giao dịch mua qua Apple không chuyển sang Android được, và ngược lại.'),
  ('Làm sao để đổi ngôn ngữ?', 'Mở “Cài đặt” trong menu chính và chọn ngôn ngữ trong danh sách.'),
  ('Làm sao để báo lỗi?', 'Hãy gửi email cho chúng tôi, ghi rõ mẫu thiết bị, phiên bản hệ điều hành và mô tả ngắn về sự việc. Ảnh chụp màn hình sẽ rất hữu ích.'),
 ], more_priv='Game sử dụng những dữ liệu nào? Hãy đọc Chính sách quyền riêng tư.', lang_label='Ngôn ngữ',
)

N['th'] = dict(
 name='Junbi', tag='เทควันโดโอลิมปิก', home='หน้าแรก', privacy='นโยบายความเป็นส่วนตัว', support='บริการช่วยเหลือ', updated='อัปเดตล่าสุด: 12 ธันวาคม 2026',
 priv_title='นโยบายความเป็นส่วนตัว', priv_intro='นโยบายนี้อธิบายว่าแอป Junbi: Olympic Taekwondo (โดย Notemia) จัดการข้อมูลของคุณอย่างไร',
 sections=[
  ('สรุปสั้นๆ', ['Junbi ไม่ขอให้คุณสร้างบัญชี ไม่มีโฆษณาและไม่มีการติดตามผู้ใช้ ทั้งนี้ Notemia ไม่เก็บรวบรวม จัดเก็บ หรือขายข้อมูลส่วนบุคคลของคุณ เกมส่งเพียงสถิติการใช้งานแบบไม่ระบุตัวตนตามที่อธิบายไว้ด้านล่าง']),
  ('ข้อมูลที่อยู่ในอุปกรณ์ของคุณ', ['ความคืบหน้า การตั้งค่า นักสู้ที่เลือก อันดับ และรีเพลย์ที่บันทึกไว้ จะเก็บอยู่ในอุปกรณ์ของคุณเท่านั้น เราไม่สามารถดูข้อมูลเหล่านี้ได้ เมื่อลบแอป ข้อมูลเหล่านี้จะถูกลบไปด้วย']),
  ('เกมเต็ม', ['Junbi ดาวน์โหลดได้ฟรี ส่วนเกมเต็มเป็นการซื้อภายในแอปเพียงครั้งเดียว ร้านค้าที่คุณดาวน์โหลดเกมเป็นผู้ดำเนินการซื้อและเรียกเก็บเงิน ได้แก่ Apple ผ่านบัญชี Apple ของคุณบน iPhone, iPad และ Mac หรือ Google Play ผ่านบัญชี Google ของคุณบน Android เราจะไม่เห็นชื่อ บัญชี หรือข้อมูลการชำระเงินของคุณเลย แอปได้รับแจ้งจากร้านค้าเพียงว่าซื้อเกมเต็มแล้วหรือไม่ เพื่อปลดล็อกและกู้คืนบนอุปกรณ์เครื่องอื่นของคุณ']),
  ('Game Center (ไม่บังคับ)', ['หากคุณลงชื่อเข้าใช้ Game Center เกมจะส่งคะแนนอันดับ จำนวนครั้งที่ชนะ และความสำเร็จของคุณไปยัง Game Center ของ Apple ซึ่งจะแสดงในกระดานผู้นำและความสำเร็จภายใต้โปรไฟล์ Game Center ของคุณ โดย Apple จะจัดการข้อมูลนี้ตามนโยบายความเป็นส่วนตัวของ Apple เอง และ Notemia ไม่ได้รับโปรไฟล์ Game Center ของคุณ คุณปิด Game Center ได้ในการตั้งค่าของอุปกรณ์ ทั้งนี้ Game Center มีเฉพาะบนอุปกรณ์ Apple ส่วนเวอร์ชัน Android ไม่ได้ใช้ Game Center']),
  ('สถิติการใช้งานแบบไม่ระบุตัวตน', ['เพื่อให้ทราบว่าส่วนใดของเกมถูกใช้งาน และเพื่อค้นหาและแก้ไขข้อผิดพลาด เกมจะส่งเหตุการณ์แบบไม่ระบุตัวตนไปยัง TelemetryDeck (TelemetryDeck GmbH ประเทศเยอรมนี) ซึ่งเป็นบริการวิเคราะห์ข้อมูลที่ออกแบบโดยคำนึงถึงความเป็นส่วนตัว ตัวอย่างเหตุการณ์ เช่น มีการเปิดเกม ไฟต์จบลง หน้าจอการซื้อแสดงขึ้น หรือมีการซื้อเกมเต็ม พร้อมกับเวอร์ชันแอป รุ่นอุปกรณ์ ระบบปฏิบัติการ ภาษา และประเภทของข้อผิดพลาดของโปรแกรม คุณจะถูกนับเป็นเพียงตัวเลขสุ่มที่สร้างขึ้นในอุปกรณ์เมื่อเปิดเกมครั้งแรก และถูกแฮชก่อนส่ง ตัวเลขนี้ไม่เชื่อมโยงกับชื่อ ชื่อเล่น บัญชีร้านค้า โปรไฟล์ Game Center ของคุณ หรือแอปอื่นใด และไม่ใช้เพื่อการโฆษณาหรือการติดตามผู้ใช้ นอกจากนี้ Notemia ไม่ได้รับที่อยู่ IP ของคุณ ดูเพิ่มเติมได้ที่{td}']),
  ('สู้กับเพื่อน (ไม่บังคับ)', ['การเล่นออนไลน์จะเริ่มเมื่อคุณเลือกเท่านั้น เพื่อเชื่อมต่อผู้เล่นสองคน เกมใช้ Unity Gaming Services (Authentication และ Relay) ซึ่งให้บริการโดย Unity Technologies เมื่อคุณใช้งานฟีเจอร์นี้ Unity จะสร้างรหัสผู้เล่นแบบไม่ระบุตัวตน ออกรหัสเข้าร่วมแบบสั้น และประมวลผลข้อมูลเครือข่าย เช่น ที่อยู่ IP ของคุณ เพื่อเชื่อมต่อคุณกับเพื่อนและรับส่งข้อมูลการแข่งระหว่างอุปกรณ์ทั้งสอง ทั้งนี้ Notemia ไม่ได้รับและไม่จัดเก็บข้อมูลนี้ วิธีที่ Unity จัดการข้อมูลอธิบายไว้ใน{unity}', 'หากคุณไม่เคยใช้ “สู้กับเพื่อน” สิ่งเหล่านี้จะไม่เกิดขึ้นเลย']),
  ('เด็ก', ['Junbi ไม่เก็บรวบรวมข้อมูลส่วนบุคคลจากผู้ใดโดยเจตนา ซึ่งรวมถึงเด็กด้วย เกมไม่มีแชต ไม่มีโปรไฟล์ และไม่มีช่องทางแบ่งปันข้อมูลส่วนบุคคล']),
  ('การเปลี่ยนแปลงนโยบายนี้', ['หากนโยบายนี้มีการเปลี่ยนแปลง ฉบับใหม่จะเผยแพร่บนหน้านี้พร้อมวันที่ใหม่']),
  ('ติดต่อเรา', ['คำถามเกี่ยวกับความเป็นส่วนตัว: {mail}']),
 ], unity_label='นโยบายความเป็นส่วนตัวของ Unity', td_label='นโยบายความเป็นส่วนตัวของ TelemetryDeck',
 sup_title='บริการช่วยเหลือ', sup_intro='ต้องการความช่วยเหลือเกี่ยวกับ Junbi ใช่ไหม เขียนถึงเรา แล้วเราจะตอบกลับโดยเร็วที่สุด', sup_mail='อีเมล', sup_faq='คำถามที่พบบ่อย',
 faq=[
  ('จะสู้กับเพื่อนออนไลน์ได้อย่างไร', 'เปิด “สู้กับเพื่อน” คนหนึ่งสร้างไฟต์แล้วส่งรหัสสั้นๆ ให้อีกคนกรอก อุปกรณ์ทั้งสองเครื่องต้องเชื่อมต่ออินเทอร์เน็ต'),
  ('รหัสของเพื่อนใช้ไม่ได้', 'ตรวจสอบว่ากรอกรหัสถูกต้องและรหัสเพิ่งสร้างขึ้นไม่นาน หากยังใช้ไม่ได้ ให้สร้างไฟต์ใหม่แล้วส่งรหัสใหม่ บางครั้งการสลับเครือข่าย (Wi-Fi หรือมือถือ) ก็ช่วยได้'),
  ('ย้ายความคืบหน้าไปยังอุปกรณ์อื่นได้ไหม', 'ความคืบหน้าเก็บอยู่ในอุปกรณ์เท่านั้น เกมไม่มีบัญชีหรือการซิงค์ผ่านคลาวด์ จึงย้ายให้โดยอัตโนมัติไม่ได้ และเมื่อลบแอป ความคืบหน้าจะหายไป'),
  ('ซื้อเกมเต็มแล้ว จะใช้บนอุปกรณ์อื่นได้อย่างไร', 'ลงชื่อเข้าใช้ด้วยบัญชีเดียวกับที่ใช้ซื้อ (บัญชี Apple บน iPhone, iPad และ Mac หรือบัญชี Google บน Android) เปิดโหมดที่ล็อกอยู่โหมดใดก็ได้ แล้วแตะ “กู้คืนการซื้อ” ส่วนบน Android รายการที่ซื้อไว้มักจะกลับมาเอง ทั้งนี้ การซื้อผ่าน Apple ใช้บน Android ไม่ได้ และในทางกลับกันก็เช่นกัน'),
  ('เปลี่ยนภาษาอย่างไร', 'เปิด “การตั้งค่า” ในเมนูหลัก แล้วเลือกภาษาจากรายการ'),
  ('แจ้งปัญหาอย่างไร', 'ส่งอีเมลถึงเรา แจ้งรุ่นอุปกรณ์ เวอร์ชันของระบบ และอธิบายสั้นๆ ว่าเกิดอะไรขึ้น ถ้ามีภาพหน้าจอด้วยจะช่วยได้มาก'),
 ], more_priv='เกมใช้ข้อมูลอะไรบ้าง อ่านได้ในนโยบายความเป็นส่วนตัว', lang_label='ภาษา',
)

N['id'] = dict(
 name='Junbi', tag='Taekwondo Olimpiade', home='Beranda', privacy='Kebijakan Privasi', support='Dukungan', updated='Terakhir diperbarui: 12 Desember 2026',
 priv_title='Kebijakan Privasi', priv_intro='Kebijakan ini menjelaskan bagaimana aplikasi Junbi: Olympic Taekwondo (oleh Notemia) memperlakukan data Anda.',
 sections=[
  ('Ringkasan', ['Junbi tidak meminta Anda membuat akun. Tidak ada iklan dan tidak ada pelacakan. Notemia tidak mengumpulkan, menyimpan, atau menjual data pribadi Anda: game hanya mengirim statistik penggunaan anonim yang dijelaskan di bawah ini.']),
  ('Yang tetap berada di perangkat Anda', ['Progres, pengaturan, petarung yang dipilih, peringkat, dan tayangan ulang yang disimpan hanya tersimpan di perangkat Anda. Kami tidak dapat melihatnya. Jika aplikasi dihapus, semuanya ikut terhapus.']),
  ('Game lengkap', ['Junbi dapat diunduh gratis; game lengkap tersedia melalui satu kali pembelian dalam aplikasi. Pembelian diproses dan ditagih oleh toko tempat Anda mendapatkan game: Apple melalui Akun Apple Anda di iPhone, iPad, dan Mac, atau Google Play melalui Akun Google Anda di Android. Kami tidak pernah melihat nama, akun, atau detail pembayaran Anda: aplikasi hanya mengetahui dari toko apakah game lengkap sudah dibeli, agar dapat membukanya dan memulihkannya di perangkat Anda yang lain.']),
  ('Game Center (opsional)', ['Jika Anda masuk ke Game Center, game mengirim poin peringkat, jumlah kemenangan, dan pencapaian Anda ke Game Center Apple. Semuanya ditampilkan di papan peringkat dan pencapaian Game Center dengan profil Game Center Anda. Apple menanganinya sesuai kebijakan privasinya sendiri; Notemia tidak menerima profil Game Center Anda. Anda dapat menonaktifkan Game Center di pengaturan perangkat. Game Center hanya ada di perangkat Apple; versi Android tidak menggunakannya.']),
  ('Statistik penggunaan anonim', ['Untuk mengetahui bagian game mana yang digunakan serta menemukan dan memperbaiki kesalahan, game mengirim peristiwa anonim ke TelemetryDeck (TelemetryDeck GmbH, Jerman), layanan analitik yang dirancang untuk menjaga privasi: misalnya saat game dibuka, laga berakhir, layar pembelian ditampilkan, atau game lengkap dibeli, beserta versi aplikasi, model perangkat, sistem operasi, bahasa, dan jenis kesalahan program. Anda hanya dihitung sebagai angka acak yang dibuat di perangkat saat game pertama kali dibuka dan di-hash sebelum dikirim. Angka itu tidak dikaitkan dengan nama, nama panggilan, akun toko, profil Game Center, atau aplikasi lain apa pun, dan tidak digunakan untuk iklan atau pelacakan. Notemia tidak menerima alamat IP Anda. Lihat juga {td}.']),
  ('Laga lawan teman (opsional)', ['Permainan online hanya dimulai jika Anda memilihnya. Untuk menghubungkan dua pemain, game menggunakan Unity Gaming Services (Authentication dan Relay) yang disediakan oleh Unity Technologies. Saat Anda menggunakannya, Unity membuat ID pemain anonim, menerbitkan kode singkat untuk bergabung, dan memproses data jaringan seperti alamat IP Anda untuk menghubungkan Anda dengan teman dan meneruskan data laga antara kedua perangkat. Notemia tidak menerima atau menyimpan data ini. Cara Unity menanganinya dijelaskan dalam {unity}.', 'Jika Anda tidak pernah menggunakan “Laga lawan teman”, semua ini tidak terjadi.']),
  ('Anak-anak', ['Junbi tidak dengan sengaja mengumpulkan informasi pribadi dari siapa pun, termasuk anak-anak. Game ini tidak memiliki obrolan, profil, atau cara untuk membagikan informasi pribadi.']),
  ('Perubahan kebijakan ini', ['Jika kebijakan ini berubah, versi baru akan diterbitkan di halaman ini dengan tanggal baru.']),
  ('Kontak', ['Pertanyaan tentang privasi: {mail}.']),
 ], unity_label='Kebijakan Privasi Unity', td_label='kebijakan privasi TelemetryDeck',
 sup_title='Dukungan', sup_intro='Butuh bantuan dengan Junbi? Kirim email kepada kami dan kami akan menjawab secepatnya.', sup_mail='Email', sup_faq='Pertanyaan umum',
 faq=[
  ('Bagaimana cara melawan teman secara online?', 'Buka “Laga lawan teman”. Satu pemain membuat laga dan membagikan kode singkatnya, lalu pemain lain memasukkannya. Kedua perangkat memerlukan koneksi internet.'),
  ('Kode dari teman tidak berfungsi.', 'Pastikan kode diketik dengan tepat dan baru saja dibuat. Jika masih gagal, buat laga baru dan bagikan kode yang baru. Mengganti jaringan (Wi-Fi atau seluler) kadang membantu.'),
  ('Bisakah progres saya dipindahkan ke perangkat lain?', 'Progres hanya tersimpan di perangkat. Tidak ada akun atau sinkronisasi cloud, sehingga progres tidak dapat dipindahkan secara otomatis, dan menghapus aplikasi akan menghapusnya.'),
  ('Saya sudah membeli game lengkap. Bagaimana cara memakainya di perangkat lain?', 'Masuk dengan akun yang sama seperti saat membeli (Akun Apple di iPhone, iPad, dan Mac, Akun Google di Android), buka mode mana pun yang terkunci, lalu ketuk “Pulihkan Pembelian”. Di Android, pembelian biasanya pulih dengan sendirinya. Pembelian melalui Apple tidak berlaku di Android, begitu pula sebaliknya.'),
  ('Bagaimana cara mengganti bahasa?', 'Buka “Pengaturan” di menu utama dan pilih bahasa dari daftar.'),
  ('Bagaimana cara melaporkan masalah?', 'Kirimkan email berisi model perangkat, versi sistem, dan penjelasan singkat tentang apa yang terjadi. Tangkapan layar akan membantu.'),
 ], more_priv='Data apa yang digunakan game ini? Baca Kebijakan Privasi.', lang_label='Bahasa',
)

N['it'] = dict(
 name='Junbi', tag='Taekwondo olimpico', home='Home', privacy='Informativa sulla privacy', support='Assistenza', updated='Ultimo aggiornamento: 12 dicembre 2026',
 priv_title='Informativa sulla privacy', priv_intro='Questa informativa descrive come l’app Junbi: Olympic Taekwondo (di Notemia) tratta i tuoi dati.',
 sections=[
  ('In breve', ['Junbi non ti chiede di creare un account. Non contiene pubblicità e non ti traccia. Notemia non raccoglie, non conserva e non vende dati personali che ti riguardano: il gioco invia soltanto statistiche di utilizzo anonime, descritte qui sotto.']),
  ('Che cosa resta sul tuo dispositivo', ['I progressi, le impostazioni, l’atleta scelto, la classifica e i replay salvati sono conservati solo sul tuo dispositivo. Noi non possiamo vederli. Se elimini l’app, vengono eliminati anche loro.']),
  ('Il gioco completo', ['Junbi si scarica gratis; il gioco completo è un unico acquisto in-app. L’acquisto viene gestito e addebitato dallo store da cui hai scaricato il gioco: da Apple tramite il tuo Apple Account su iPhone, iPad e Mac, oppure da Google Play tramite il tuo account Google su Android. Noi non vediamo mai il tuo nome, il tuo account o i dati di pagamento: l’app viene a sapere dallo store soltanto se il gioco completo è stato acquistato, per poterlo sbloccare e ripristinare sui tuoi altri dispositivi.']),
  ('Game Center (facoltativo)', ['Se hai effettuato l’accesso a Game Center, il gioco invia i tuoi punti in classifica, il numero di vittorie e gli obiettivi al Game Center di Apple, dove compaiono nelle classifiche e negli obiettivi con il tuo profilo Game Center. Apple li tratta secondo la propria informativa sulla privacy; Notemia non riceve il tuo profilo Game Center. Puoi disattivare Game Center nelle impostazioni del dispositivo. Game Center esiste solo sui dispositivi Apple; la versione Android non lo usa.']),
  ('Statistiche di utilizzo anonime', ['Per capire quali parti del gioco vengono usate e per trovare e correggere gli errori, il gioco invia eventi anonimi a TelemetryDeck (TelemetryDeck GmbH, Germania), un servizio di analisi progettato per la privacy: per esempio l’apertura del gioco, la fine di un incontro, la visualizzazione della schermata di acquisto o l’acquisto del gioco completo, insieme alla versione dell’app, al modello del dispositivo, al sistema operativo, alla lingua e al tipo di eventuali errori del programma. Vieni conteggiato solo come un numero casuale, creato sul tuo dispositivo alla prima apertura del gioco e sottoposto a hash prima dell’invio. Non è collegato al tuo nome, al nickname, all’account dello store, al profilo Game Center né ad altre app, e non viene usato per pubblicità o tracciamento. Notemia non riceve il tuo indirizzo IP. Vedi anche l’{td}.']),
  ('Sfida un amico (facoltativo)', ['Il gioco online parte solo quando lo scegli tu. Per collegare due giocatori il gioco usa Unity Gaming Services (Authentication e Relay), forniti da Unity Technologies. Quando lo usi, Unity crea un ID giocatore anonimo, genera un breve codice di accesso e tratta dati di rete come il tuo indirizzo IP per collegarti al tuo amico e trasmettere l’incontro tra i vostri dispositivi. Notemia non riceve e non conserva questi dati. Il modo in cui Unity li tratta è descritto nell’{unity}.', 'Se non usi mai «Sfida un amico», niente di tutto questo avviene.']),
  ('Minori', ['Junbi non raccoglie consapevolmente informazioni personali da nessuno, minori compresi. Il gioco non ha chat, non ha profili e non offre alcun modo per condividere informazioni personali.']),
  ('Modifiche a questa informativa', ['Se questa informativa cambia, la nuova versione sarà pubblicata su questa pagina con una nuova data.']),
  ('Contatti', ['Domande sulla privacy: {mail}.']),
 ], unity_label='informativa sulla privacy di Unity', td_label='informativa sulla privacy di TelemetryDeck',
 sup_title='Assistenza', sup_intro='Hai bisogno di aiuto con Junbi? Scrivici e ti risponderemo il prima possibile.', sup_mail='Email', sup_faq='Domande frequenti',
 faq=[
  ('Come gioco online contro un amico?', 'Apri «Sfida un amico». Un giocatore crea l’incontro e condivide il codice breve, l’altro lo inserisce. Entrambi i dispositivi devono essere connessi a Internet.'),
  ('Il codice del mio amico non funziona.', 'Controlla che il codice sia stato digitato correttamente e creato da poco. Se ancora non funziona, crea un nuovo incontro e condividi il nuovo codice. A volte aiuta cambiare rete (Wi-Fi o dati cellulare).'),
  ('Posso spostare i miei progressi su un altro dispositivo?', 'I progressi sono conservati solo sul dispositivo. Non esistono account né sincronizzazione cloud, quindi non si possono trasferire automaticamente, e se elimini l’app vanno persi.'),
  ('Ho acquistato il gioco completo. Come lo ottengo su un altro dispositivo?', 'Accedi con lo stesso account usato per l’acquisto (Apple Account su iPhone, iPad e Mac, account Google su Android), apri una qualsiasi modalità bloccata e tocca «Ripristina acquisti». Su Android di solito l’acquisto viene ripristinato automaticamente. Un acquisto fatto tramite Apple non vale su Android, e viceversa.'),
  ('Come cambio la lingua?', 'Apri «Impostazioni» nel menu principale e scegli una lingua dall’elenco.'),
  ('Come segnalo un problema?', 'Scrivici un’email indicando il modello del dispositivo, la versione del sistema e una breve descrizione dell’accaduto. Uno screenshot aiuta.'),
 ], more_priv='Quali dati usa il gioco? Leggi l’informativa sulla privacy.', lang_label='Lingua',
)
