# Yasal sayfaları üretir: python3 build.py   (çıktı: bu klasördeki .html dosyaları)
DEV = "Hasan Sertdemir"
MAIL = "hasan.sert.1763@gmail.com"
DATE_TR, DATE_EN = "23 Aralık 2026", "December 23, 2026"
APP = "Starlingoverse"

CSS = """:root{color-scheme:dark}*{box-sizing:border-box}
body{margin:0;font:16px/1.65 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#EFF6FF;background:linear-gradient(180deg,#060F36,#0B1F63 55%,#1B2AA0) fixed;min-height:100vh}
main{max-width:780px;margin:0 auto;padding:32px 20px 80px}
h1{font-size:2rem;line-height:1.2;margin:.2em 0 .1em;background:linear-gradient(90deg,#58F0BE,#38D6E6,#8A9BFF);-webkit-background-clip:text;background-clip:text;color:transparent}
h2{font-size:1.2rem;margin:1.8em 0 .4em;color:#58F0BE}
p,li{color:#DCE6FF}a{color:#8FD8FF}
.meta{color:#9fb3e8;font-size:.9rem}
nav{display:flex;gap:14px;flex-wrap:wrap;margin:0 0 18px;font-size:.95rem}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:16px 18px;margin:14px 0}
footer{margin-top:48px;color:#9fb3e8;font-size:.85rem}
.btns{display:grid;gap:12px;margin-top:22px}.btns a{display:block;padding:16px 18px;border-radius:16px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);text-decoration:none;font-weight:600}"""

def page(lang, fname, title, body, other):
    nav_tr = f'<a href="index.html">Ana sayfa</a><a href="gizlilik.html">Gizlilik Politikası</a><a href="kosullar.html">Kullanım Koşulları</a><a href="{other[0]}">English</a>'
    nav_en = f'<a href="index.html">Home</a><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Use</a><a href="{other[0]}">Türkçe</a>'
    nav = nav_tr if lang == 'tr' else nav_en
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} – {APP}</title><meta name="robots" content="index,follow"><style>{CSS}</style></head><body><main><nav>{nav}</nav><h1>{title}</h1>{body}<footer>© 2026 {DEV} · {APP}</footer></main></body></html>'

PRIV_TR = f"""<p class="meta">Yürürlük tarihi: {DATE_TR} · Uygulama: {APP} (Android)</p>
<div class="card"><b>Kısaca:</b> {APP}'i hesap açmadan kullanabilirsin; öğrenme verilerin o zaman yalnızca cihazında durur. İstersen Google ile giriş yaparsın; bu durumda ilerlemen (çözdüğün dersler ve yaptığın eylemler) yedeklenmek ve ekip yarışı için sunucumuzda saklanır. Anonim kullanım istatistikleri ve hata raporları Google Firebase'e gönderilir; Profil ekranından kapatabilirsin. Ücretsiz sürümde Google AdMob reklamları gösterilir; reklam sistemi Google tarafından işletilir. Ödemeler Google Play üzerinden yapılır.</div>
<h2>1. Veri sorumlusu</h2><p>{DEV} ("biz"). İletişim: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>2. Hesap ve kişisel bilgiler</h2><p>Uygulamayı kullanmak için hesap gerekmez. İsteğe bağlı olarak <b>Google ile giriş</b> yaparsan Google'dan adını ve e-posta adresini alırız. Bunlar hesabını tanımak ve ekip yarışında adını göstermek için kullanılır; e-posta adresin diğer kullanıcılara gösterilmez. Giriş yapmazsan bu bilgileri toplamayız.</p>
<h2>3. Cihazında saklanan veriler</h2><p>Uygulama; seçtiğin hedefleri ve günlük çalışma süresini, ders ve alıştırma geçmişini (doğru/yanlış cevaplar, ipuçları, tekrar zamanlaması), XP, seri ve rozet bilgilerini ve abonelik durumunu <b>yalnızca cihazında</b> saklar. Cevap metinlerin ve ayrıntılı geçmişin bize iletilmez; iletilen sınırlı olaylar 6. bölümde açıklanır. Uygulamayı kaldırarak yerel verileri temizleyebilirsin. Giriş yaptıysan, hesabındaki veriler 8. bölümde anlatıldığı gibi saklanır.</p>
<h2>4. Reklamlar (Google AdMob)</h2><p>Ücretsiz kullanımda banner, geçiş ve ödüllü reklamlar gösterilir. Reklamları <b>Google AdMob</b> sunar. Reklam gösterimi, ölçümü ve sahtekârlık önleme için Google; reklam kimliğini (Android Advertising ID), IP adresini, cihaz ve uygulama bilgilerini ve reklamlarla etkileşimini işleyebilir. Bu işleme Google'ın sorumluluğundadır; ayrıntılar: <a href="https://policies.google.com/technologies/ads">policies.google.com/technologies/ads</a> ve <a href="https://support.google.com/admob/answer/6128543">AdMob veri kullanımı</a>.</p>
<p>Avrupa Ekonomik Alanı, Birleşik Krallık ve ilgili bölgelerde, uygulama ilk açılışta Google'ın onay (UMP) formunu gösterir; reklam tercihini orada seçebilir ve dilediğin zaman değiştirebilirsin. Kişiselleştirilmiş reklamları Android <i>Ayarlar → Google → Reklamlar</i> bölümünden kapatabilir veya reklam kimliğini sıfırlayabilirsin.</p>
<h2>5. Abonelik ve ödemeler (Google Play)</h2><p>Premium abonelik satın alma, yenileme ve iptal işlemleri <b>Google Play</b> tarafından yürütülür. Kart veya ödeme bilgilerini görmeyiz ve saklamayız. Uygulama yalnızca aboneliğinin aktif olup olmadığını Google Play'den öğrenir ve bunu cihazında tutar.</p>
<h2>6. Üçüncü taraf hizmetler</h2><ul><li>Google AdMob (reklamlar) – Google LLC</li><li>Google Play Billing (abonelik ödemeleri) – Google LLC</li><li>Google Analytics for Firebase ve Firebase Crashlytics – Google LLC</li><li>Google ile Giriş – Google LLC</li><li>Supabase (hesap, yedekleme ve ekip yarışı verileri; AB/Asya bölgesindeki sunucular) – Supabase Inc.</li></ul><p>Firebase ile; uygulama kullanımı (açılış, ekran, tamamlanan ders ve hikâye kimliği, seviye testi sonucu, abonelik ekranı ve satın alma adımları), rastgele bir uygulama kimliği, cihaz ve uygulama bilgileri, yaklaşık konum (ülke/şehir) ve çökme raporları işlenir. Amaç uygulamayı iyileştirmek ve hataları gidermektir. Veriler yurt dışındaki Google sunucularında işlenebilir. <i>Profil → Kullanım ve hata raporları</i> anahtarıyla kapatabilirsin.</p>
<h2>7. Çocuklar</h2><p>{APP} 13 yaşın altındaki çocuklara yönelik değildir ve bilerek çocuklardan veri toplamayız. Bir çocuğun uygulamayı kullandığını fark edersen bize yaz.</p>
<h2>8. Saklama süresi ve güvenlik</h2><p>Giriş yapmadıysan öğrenme verilerin uygulamayı kaldırana kadar cihazında kalır. Giriş yaptıysan; adın, e-postan, ders ve alıştırma olay geçmişin, XP ve seri özetin ve ekip üyeliklerin hesabın açık kaldığı sürece Supabase üzerinde saklanır. Ekip arkadaşların yalnızca görünen adını ve haftalık/toplam XP'ni görür. Firebase verileri Google'ın saklama sürelerine tabidir. cihazının ekran kilidi ve güncellemelerini kullanmanı öneririz.</p>
<h2>9. Haklarınız (KVKK ve GDPR)</h2><p>Kişisel verilerinin işlenip işlenmediğini öğrenme, bilgi talep etme, düzeltme, silme ve itiraz etme haklarına sahipsin (6698 sayılı KVKK md. 11; AEA/BK'de GDPR). Hesabına ve sunucuda saklanan verilerine ilişkin erişim, düzeltme ve silme taleplerini aşağıdaki e-posta adresine yazarak iletebilirsin; hesabını ve ilişkili tüm verileri makul bir sürede sileriz. Google'ın işlediği reklam verileriyle ilgili talepler için Google'a başvurabilirsin. Diğer talepler için: <a href="mailto:{MAIL}">{MAIL}</a>. Türkiye'de ayrıca Kişisel Verileri Koruma Kurumu'na şikâyet hakkın saklıdır.</p>
<h2>10. Değişiklikler</h2><p>Bu politikayı güncelleyebiliriz. Önemli değişiklikleri bu sayfada ve yürürlük tarihinde göstereriz.</p>
<h2>11. İletişim</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p>"""

PRIV_EN = f"""<p class="meta">Effective date: {DATE_EN} · App: {APP} (Android)</p>
<div class="card"><b>In short:</b> You can use {APP} without an account, in which case your learning data stays on your device. If you choose to sign in with Google, your progress (lessons completed and actions) is stored on our server for backup and team competitions. Pseudonymous usage statistics and crash reports are sent to Google Firebase; you can turn this off on the Profile screen. The free version shows Google AdMob ads, which Google operates. Payments are handled by Google Play.</div>
<h2>1. Controller</h2><p>{DEV} ("we"). Contact: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>2. Accounts and personal information</h2><p>No account is required. If you optionally <b>sign in with Google</b>, we receive your name and email address from Google. They are used to recognise your account and to show your name in team competitions; your email is not shown to other users. If you don't sign in, we don't collect this information.</p>
<h2>3. Data stored on your device</h2><p>The app stores your chosen goals and daily study time, lesson and exercise history (correct/incorrect answers, hints, review schedule), XP, streak and badge information, and subscription status <b>only on your device</b>. Your answers and detailed history are not sent to us; the limited events that are sent are described in section 6. You can remove local data by uninstalling the app. If you signed in, your account data is kept as described in section 8.</p>
<h2>4. Ads (Google AdMob)</h2><p>The free version shows banner, interstitial and rewarded ads served by <b>Google AdMob</b>. To deliver, measure and secure ads, Google may process your advertising ID (Android Advertising ID), IP address, device and app information and your interaction with ads. This processing is Google's responsibility; see <a href="https://policies.google.com/technologies/ads">policies.google.com/technologies/ads</a> and <a href="https://support.google.com/admob/answer/6128543">how AdMob uses data</a>.</p>
<p>In the European Economic Area, the UK and other relevant regions, the app shows Google's consent form (UMP) on first launch; you can choose your ad preferences there and change them at any time. You can turn off personalized ads or reset your advertising ID in Android <i>Settings → Google → Ads</i>.</p>
<h2>5. Subscriptions and payments (Google Play)</h2><p>Purchasing, renewing and cancelling the Premium subscription is handled by <b>Google Play</b>. We never see or store your card or payment details. The app only learns from Google Play whether your subscription is active and keeps that status on your device.</p>
<h2>6. Third-party services</h2><ul><li>Google AdMob (ads) – Google LLC</li><li>Google Play Billing (subscription payments) – Google LLC</li><li>Google Analytics for Firebase and Firebase Crashlytics – Google LLC</li><li>Sign in with Google – Google LLC</li><li>Supabase (account, backup and team competition data; servers in the EU/Asia) – Supabase Inc.</li></ul><p>Through Firebase we process app usage (opens, screens, IDs of completed lessons and stories, placement result, subscription screen and purchase steps), a random app identifier, device and app information, approximate location (country/city) and crash reports, to improve the app and fix errors. Data may be processed on Google servers outside your country. You can turn this off with <i>Profile → Usage and crash reports</i>.</p>
<h2>7. Children</h2><p>{APP} is not directed to children under 13 and we do not knowingly collect data from children. If you believe a child is using the app, contact us.</p>
<h2>8. Retention and security</h2><p>If you did not sign in, your learning data stays on your device until you uninstall the app. If you signed in, your name, email, lesson and exercise event history, XP and streak summary and team memberships are stored on Supabase for as long as your account stays open. Team members only see your display name and your weekly/total XP. Firebase data follows Google's retention periods. We recommend using your device's screen lock and updates.</p>
<h2>9. Your rights (GDPR / Turkish KVKK)</h2><p>You have the right to know whether your personal data is processed, to request information, rectification, erasure and to object. You can request access, correction or deletion of your account and the data stored on our server by writing to the e-mail address below; we will delete your account and associated data within a reasonable time. For advertising data processed by Google, contact Google. For other requests: <a href="mailto:{MAIL}">{MAIL}</a>. You may also lodge a complaint with your local data protection authority.</p>
<h2>10. Changes</h2><p>We may update this policy. Material changes will be shown on this page along with the effective date.</p>
<h2>11. Contact</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p>"""

TERMS_TR = f"""<p class="meta">Yürürlük tarihi: {DATE_TR}</p>
<h2>1. Hizmet</h2><p>{APP}, Türkçe konuşanlar için çevrimdışı çalışan bir İngilizce öğrenme uygulamasıdır. Uygulamayı indirerek bu koşulları kabul etmiş olursun.</p>
<h2>2. Ücretsiz ve Premium</h2><p>Bazı bölümler ücretsizdir ve reklam içerir. <b>Premium</b> abonelik tüm bölümlerin kilidini açar ve reklamları kaldırır.</p>
<h2>3. Abonelik, yenileme ve iptal</h2><ul><li>Planlar haftalık, aylık ve yıllıktır; fiyatlar satın alma ekranında ve Google Play'de ülkene göre görünür.</li><li>Yıllık planda uygun kullanıcılara 7 günlük ücretsiz deneme sunulabilir. Deneme bitmeden iptal etmezsen abonelik, görüntülenen ücretle başlar.</li><li>Abonelikler, dönem bitmeden en az 24 saat önce iptal edilmedikçe <b>otomatik yenilenir</b>.</li><li>İptal: Google Play → Profil → Ödemeler ve abonelikler → Abonelikler → {APP}. Uygulamayı silmek aboneliği iptal etmez.</li><li>İadeler Google Play iade politikasına tabidir.</li><li>Fiyat değişikliklerinde Google Play seni önceden bilgilendirir.</li></ul>
<h2>4. Eğitim içeriği hakkında</h2><p>Dersler, kelimeler ve hikâyeler eğitim amaçlıdır ve yapay zekâ desteğiyle hazırlanmıştır; hata veya eksik içerebilir. Resmî sınav veya profesyonel çeviri için tek başına dayanak olarak kullanılmamalıdır. Hata bulursan bize bildir.</p>
<h2>5. Kabul edilebilir kullanım</h2><p>Uygulamayı tersine mühendislikle çözmeye, aboneliği veya reklam sistemini atlatmaya, otomatik araçlarla reklamlara tıklamaya veya yasa dışı amaçla kullanmaya izin verilmez.</p>
<h2>6. Fikrî mülkiyet</h2><p>Uygulamanın tasarımı, kodu, içeriği ve markası {DEV}'e aittir. Sana kişisel, devredilemez, ticari olmayan bir kullanım lisansı verilir.</p>
<h2>7. Sorumluluğun sınırı</h2><p>Uygulama "olduğu gibi" sunulur. Yasaların izin verdiği ölçüde, uygulamanın kullanımından doğan dolaylı zararlardan sorumlu değiliz. Tüketici mevzuatından doğan zorunlu haklarınız saklıdır.</p>
<h2>8. Değişiklikler ve fesih</h2><p>Koşulları ve uygulamayı güncelleyebiliriz. Koşullara aykırı kullanımda erişimi sonlandırma hakkımız saklıdır.</p>
<h2>9. Uygulanacak hukuk</h2><p>Bu koşullar Türkiye Cumhuriyeti hukukuna tabidir; tüketici işlemlerinde tüketici hakem heyetleri ve mahkemelerin yetkisi saklıdır.</p>
<h2>10. İletişim</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="gizlilik.html">Gizlilik Politikası</a></p>"""

TERMS_EN = f"""<p class="meta">Effective date: {DATE_EN}</p>
<h2>1. Service</h2><p>{APP} is an offline language-learning app for Turkish speakers learning English. By downloading the app you agree to these terms.</p>
<h2>2. Free and Premium</h2><p>Some sections are free and include ads. A <b>Premium</b> subscription unlocks all sections and removes ads.</p>
<h2>3. Subscriptions, renewal and cancellation</h2><ul><li>Plans are weekly, monthly and yearly; prices are shown on the purchase screen and in Google Play for your country.</li><li>The yearly plan may include a 7-day free trial for eligible users. If you don't cancel before the trial ends, the subscription starts at the displayed price.</li><li>Subscriptions <b>renew automatically</b> unless cancelled at least 24 hours before the end of the current period.</li><li>Cancel: Google Play → Profile → Payments &amp; subscriptions → Subscriptions → {APP}. Uninstalling the app does not cancel a subscription.</li><li>Refunds are subject to Google Play's refund policy.</li><li>Google Play will notify you of price changes in advance.</li></ul>
<h2>4. About the learning content</h2><p>Lessons, words and stories are educational and were prepared with AI assistance; they may contain errors or omissions. They should not be relied on alone for official exams or professional translation. Please report mistakes to us.</p>
<h2>5. Acceptable use</h2><p>You may not reverse engineer the app, circumvent the subscription or ad system, click ads with automated tools, or use the app for unlawful purposes.</p>
<h2>6. Intellectual property</h2><p>The app's design, code, content and brand belong to {DEV}. You receive a personal, non-transferable, non-commercial licence to use it.</p>
<h2>7. Limitation of liability</h2><p>The app is provided "as is". To the extent permitted by law we are not liable for indirect damages arising from its use. Your mandatory consumer rights remain unaffected.</p>
<h2>8. Changes and termination</h2><p>We may update these terms and the app. We may end access for use that violates these terms.</p>
<h2>9. Governing law</h2><p>These terms are governed by the laws of the Republic of Türkiye; mandatory consumer-protection jurisdiction rules remain unaffected.</p>
<h2>10. Contact</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="privacy.html">Privacy Policy</a></p>"""

DELETE = f"""<p class="meta">Uygulama / App: {APP} · Geliştirici / Developer: {DEV}</p>
<h2>Hesabını nasıl sildirirsin?</h2><p><a href="mailto:{MAIL}?subject={APP}%20hesap%20silme">{MAIL}</a> adresine, <b>giriş yaptığın Google e-posta adresinden</b> "Hesabımı silin" yaz. Uygulamayı kaldırmış olsan da talep edebilirsin.</p>
<p>En geç 30 gün içinde hesabını; adını, e-posta adresini, ders ve alıştırma geçmişini, XP ve seri özetini ve ekip üyeliklerini kalıcı olarak sileriz. Hesapla ilişkili olmayan anonim kullanım istatistikleri saklanabilir. Aboneliğin varsa hesap silmek onu iptal etmez: Google Play → Abonelikler bölümünden ayrıca iptal et.</p>
<h2>How to delete your account</h2><p>Send "Delete my account" to <a href="mailto:{MAIL}?subject={APP}%20account%20deletion">{MAIL}</a> <b>from the Google e-mail address you signed in with</b>. You can do this even after uninstalling the app.</p>
<p>Within 30 days we permanently delete your account, name, e-mail address, lesson and exercise history, XP and streak summary and team memberships. Anonymous usage statistics not linked to the account may be kept. Deleting the account does not cancel a subscription: cancel it separately in Google Play → Subscriptions.</p>"""

INDEX = f"""<p class="meta">{APP} · İngilizceyi bir yıldız yolculuğu gibi öğren / Learn English like a journey among the stars</p>
<div class="btns"><a href="gizlilik.html">Gizlilik Politikası (Türkçe)</a><a href="privacy.html">Privacy Policy (English)</a><a href="kosullar.html">Kullanım Koşulları (Türkçe)</a><a href="terms.html">Terms of Use (English)</a><a href="hesap-silme.html">Hesap silme / Delete account</a></div>"""

files = {
 'index.html': page('tr','index.html',APP,INDEX,('index.html',)),
 'hesap-silme.html': page('tr','hesap-silme.html','Hesap silme',DELETE,('hesap-silme.html',)),
 'gizlilik.html': page('tr','gizlilik.html','Gizlilik Politikası',PRIV_TR,('privacy.html',)),
 'privacy.html': page('en','privacy.html','Privacy Policy',PRIV_EN,('gizlilik.html',)),
 'kosullar.html': page('tr','kosullar.html','Kullanım Koşulları',TERMS_TR,('terms.html',)),
 'terms.html': page('en','terms.html','Terms of Use',TERMS_EN,('kosullar.html',)),
}
for n,c in files.items(): open(n,'w',encoding='utf-8').write(c)
open('.nojekyll','w').write('')
print('ok', list(files))
