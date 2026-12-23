#!/usr/bin/env python3
"""產生英文（en/）、日文（ja/）四頁：首頁、隱私權、使用條款、聯絡我們；並更新 sitemap 和各頁的語言連結。
中文頁是根目錄那四個手寫的 HTML。App 會依語言打開 en/ 或 ja/ 底下同名的頁面。
用法：python3 build_i18n.py（改 App 名稱：改 NAME，再跑一次）"""
import re
from pathlib import Path

ROOT = Path(__file__).parent
BASE = "https://clarkher.github.io/photo-sweep-site/"
NAME = {"en": "No Regrets", "ja": "あんしん削除"}
LANGS = {"zh-Hant": ("", "中文"), "en": ("en/", "English"), "ja": ("ja/", "日本語")}
PAGES = ["index", "privacy", "terms", "contact"]
MAIL = "clark042007@gmail.com"

UI = {
    "en": dict(privacy="Privacy", terms="Terms", contact="Contact", foot="Made in Taiwan", sep=" · ", og="en_US",
               kw="photo cleaner,delete photos,similar photos,iPhone storage,swipe photos"),
    "ja": dict(privacy="プライバシー", terms="利用規約", contact="お問い合わせ", foot="台湾製", sep="・", og="ja_JP",
               kw="写真整理,写真削除,似た写真,iPhone 容量,スワイプ"),
}

C = {
("en", "index"): ("{app}: swipe your photos tidy", "Go through your iPhone photos with a swipe. Clear the biggest files first and keep only the best of similar shots. No uploads, no sign-up, no ads.", """<section class="hero">
<div><h1>Swipe your photos tidy. Get mistakes back.</h1>
<p class="lead">See what’s taking up space the moment you open it. Swipe through, keep what you want and delete the rest. Deleted the wrong one? Get it back from Recently Deleted for 30 days.</p>
<p class="note">iPhone app · iOS 18 or later</p></div>
<img src="../hero.jpg" alt="Hands sorting printed photos on a wooden table" width="900" height="600">
</section>
<section class="list">
<h2>You can</h2>
<ul>
<li><b>Clear the biggest things first</b>Large files, videos, screenshots and Live Photos are listed separately, with how much space each takes.</li>
<li><b>Swipe one at a time and change your mind</b>Left to delete, right to keep. Tap Undo to go back. You confirm once, at the end.</li>
<li><b>Keep only the best of similar shots</b>Compare them side by side and drag across to see the details.</li>
<li><b>Pick up where you left off</b>Close the app and it reopens at the photo you were on.</li>
<li><b>Handle many at once</b>Select a whole month to delete, or add it to an album.</li>
</ul>
<h2>You don’t need to</h2>
<ul>
<li><b>Sign up or upload anything</b>Your photos are handled on your iPhone only.</li>
<li><b>Sit through ads</b>There are none in the app.</li>
<li><b>Pay to get started</b>Delete up to 50 a day for free, with every feature included. To clear everything in one go, choose a yearly plan or a one-time purchase.</li>
</ul>
</section>"""),
("en", "privacy"): ("Privacy policy", "{app} doesn’t collect any data. Your photos are handled on your iPhone only.", """<h1>Privacy policy</h1>
<p class="note">Last updated: December 23, 2026</p>
<h2>In one sentence</h2>
<p>{app} doesn’t collect any of your data. Your photos are handled on your iPhone only, never uploaded, and there is no account.</p>
<h2>Photos</h2>
<p>{app} needs your permission to access Photos so it can show, compare and delete your photos. All of this, including measuring file sizes and finding similar photos, happens on your iPhone. Your photos never leave it.</p>
<p>When you delete photos, iPhone shows its own confirmation first, and nothing is deleted until you agree. Deleted photos stay in Recently Deleted in the Photos app for 30 days.</p>
<h2>What we don’t do</h2>
<ul>
<li>We don’t collect your name, email, phone number or any personal data</li>
<li>We don’t use analytics tools or trackers</li>
<li>We don’t show ads in the app or share data with third parties</li>
<li>The app has no server of its own and doesn’t send your data over the internet</li>
</ul>
<h2>If you came from an ad</h2>
<p>We may advertise {app} on Facebook and Instagram. To learn whether ads work, the app uses Apple’s built-in ad attribution on iPhone to note which step you reached (opened the app, deleted photos, used up the day’s free deletes, bought a plan). iPhone passes this on to the ad platform anonymously and with a delay. It contains nothing about your identity, photos or device identifiers. The app itself doesn’t connect to ad platforms and contains no ad platform code. If you didn’t come from an ad, nothing is reported.</p>
<h2>Purchases</h2>
<p>The yearly plan and the one-time purchase are paid through Apple’s App Store. We can’t see your payment details. The app only checks with Apple whether you’ve made a purchase, to set your daily delete limit.</p>
<h2>This website</h2>
<p>This website uses no cookies, analytics or trackers.</p>
<h2>Children</h2>
<p>{app} isn’t designed for children, and it doesn’t collect data from anyone, children included.</p>
<h2>Contact</h2>
<p>For any privacy question, email <a href="mailto:{mail}">{mail}</a>.</p>"""),
("en", "terms"): ("Terms of use", "Terms for the free version and paid plans of {app}.", """<h1>Terms of use</h1>
<p class="note">Last updated: December 23, 2026</p>
<h2>Using {app}</h2>
<p>{app} helps you go through the photos on your iPhone. What gets deleted is your decision: iPhone shows its own confirmation before every deletion. Deleted photos stay in Recently Deleted in the Photos app for 30 days, after which the system removes them permanently. If you empty Recently Deleted yourself, those photos can’t be recovered.</p>
<h2>Free version</h2>
<p>Every feature is included. You can delete up to 50 photos or videos a day. The count resets at midnight, based on the time on your iPhone.</p>
<h2>Paid plans</h2>
<ul>
<li><b>Yearly</b>: unlimited deletes for one year. The subscription renews automatically unless you cancel at least 24 hours before the current period ends. Your Apple Account is charged for renewal within 24 hours before the period ends.</li>
<li><b>Lifetime</b>: pay once for unlimited deletes.</li>
</ul>
<p>Prices depend on your country or region and are shown in the app before you buy. Apple handles payment. To manage or cancel a subscription, open Settings on your iPhone → your name → Subscriptions. After changing iPhone or reinstalling, tap “Restore purchases” in the app’s Settings.</p>
<h2>License</h2>
<p>This app is covered by Apple’s standard <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application End User License Agreement</a>.</p>
<h2>Disclaimer</h2>
<p>We work to keep the app running properly but can’t guarantee it is free of errors. Please keep a separate backup of important photos.</p>
<h2>Contact</h2>
<p><a href="mailto:{mail}">{mail}</a></p>"""),
("en", "contact"): ("Contact", "Questions about {app}? Email us.", """<h1>Contact</h1>
<p>Have a question, a problem to report or a suggestion? Email us. We usually reply within one to two working days.</p>
<p class="mail"><a href="mailto:{mail}?subject=No%20Regrets">{mail}</a></p>
<h2>Common questions</h2>
<h3>I deleted the wrong photo. What now?</h3>
<p>Open the Photos app → Recently Deleted, find the photo and tap Recover. You have 30 days.</p>
<h3>I deleted photos but didn’t get space back.</h3>
<p>They’re still in Recently Deleted and still take up space. Open Photos → Recently Deleted → Select → Delete All to free it up.</p>
<h3>Do I have to buy again on a new iPhone?</h3>
<p>No. Sign in with the same Apple Account, then tap “Restore purchases” in the app’s Settings.</p>
<h3>How do I cancel the yearly plan?</h3>
<p>On your iPhone: Settings → your name → Subscriptions → {app} → Cancel Subscription.</p>"""),
("ja", "index"): ("{app}：スワイプで写真整理", "スワイプでiPhoneの写真を整理。容量の大きいものから片付けて、似ている写真はベストの1枚だけ。アップロード・登録・広告なし。", """<section class="hero">
<div><h1>スワイプで写真整理。間違えても戻せる</h1>
<p class="lead">開いてすぐ、何が容量を取っているかわかります。1枚ずつスワイプして、残すものといらないものを分けるだけ。間違えて消しても、30日以内なら「最近削除した項目」から戻せます。</p>
<p class="note">iPhoneアプリ・iOS 18以降</p></div>
<img src="../hero.jpg" alt="木のテーブルで写真を整理する手" width="900" height="600">
</section>
<section class="list">
<h2>できること</h2>
<ul>
<li><b>容量の大きいものから片付ける</b>大きいファイル、ビデオ、スクリーンショット、Live Photosを分けて表示。それぞれの容量も見えます。</li>
<li><b>1枚ずつスワイプ、やり直しもできる</b>左で削除、右で残す。「1つ戻る」で取り消せます。確認は最後に1回だけ。</li>
<li><b>似ている写真はベストの1枚だけ</b>並べて、スライドしながら細かいところまで比べられます。</li>
<li><b>前回の続きから</b>アプリを閉じても、見ていた写真から再開します。</li>
<li><b>まとめて整理</b>ひと月分をまとめて選んで、削除したりアルバムに入れたりできます。</li>
</ul>
<h2>いらないもの</h2>
<ul>
<li><b>登録もアップロードも不要</b>写真はiPhoneの中だけで処理します。</li>
<li><b>広告を見る必要なし</b>アプリに広告はありません。</li>
<li><b>まずは無料で</b>1日50件まで無料で削除でき、すべての機能が使えます。一気に片付けたいときは、年額プランか買い切りを。</li>
</ul>
</section>"""),
("ja", "privacy"): ("プライバシーポリシー", "{app}はデータを収集しません。写真はiPhoneの中だけで処理します。", """<h1>プライバシーポリシー</h1>
<p class="note">最終更新：2026年12月23日</p>
<h2>ひとことで言うと</h2>
<p>{app}は、お客様のデータを一切収集しません。写真はiPhoneの中だけで処理し、アップロードしません。アカウントもありません。</p>
<h2>写真</h2>
<p>写真の表示・比較・削除のために、「写真」へのアクセス許可が必要です。ファイルサイズの計算や似ている写真の検出を含め、処理はすべてiPhoneの中で行い、写真が外に出ることはありません。</p>
<p>削除するときは、先にiPhoneの確認画面が表示され、同意するまで削除されません。削除した写真は、写真アプリの「最近削除した項目」に30日間残ります。</p>
<h2>行わないこと</h2>
<ul>
<li>氏名、メールアドレス、電話番号などの個人情報を収集しません</li>
<li>分析ツールやトラッカーを使いません</li>
<li>アプリに広告を表示せず、第三者とデータを共有しません</li>
<li>アプリ独自のサーバーはなく、お客様のデータをインターネットに送りません</li>
</ul>
<h2>広告から来られた方へ</h2>
<p>FacebookやInstagramに{app}の広告を出すことがあります。広告の効果を知るために、iPhoneに備わっているAppleの広告アトリビューション機能を使い、どの段階まで進んだか（アプリを開いた、写真を削除した、その日の無料分を使い切った、プランを購入した）をiPhoneに伝えます。iPhoneはその結果を匿名で、時間をおいて広告プラットフォームに渡します。お客様の身元、写真、デバイス識別子は含まれません。アプリ自体が広告プラットフォームに接続することはなく、そのプログラムも入っていません。広告から来られた方以外については、何も報告されません。</p>
<h2>購入</h2>
<p>年額プランと買い切りの支払いは、AppleのApp Storeが処理します。お支払い情報が私たちに見えることはありません。アプリは1日の削除上限を決めるために、購入済みかどうかだけをAppleに確認します。</p>
<h2>このウェブサイト</h2>
<p>このサイトでは、Cookie、分析ツール、トラッカーを使っていません。</p>
<h2>お子様について</h2>
<p>{app}はお子様向けに作られたものではありません。お子様を含め、どなたのデータも収集しません。</p>
<h2>お問い合わせ</h2>
<p>プライバシーに関するご質問は <a href="mailto:{mail}">{mail}</a> までお送りください。</p>"""),
("ja", "terms"): ("利用規約", "{app}の無料版と有料プランの利用規約です。", """<h1>利用規約</h1>
<p class="note">最終更新：2026年12月23日</p>
<h2>{app}のご利用について</h2>
<p>{app}は、iPhoneの写真整理をお手伝いするアプリです。何を削除するかを決めるのはお客様です。削除の前には必ずiPhoneの確認画面が表示されます。削除した写真は写真アプリの「最近削除した項目」に30日間残り、その後システムによって完全に削除されます。ご自身で「最近削除した項目」を空にした場合、写真は元に戻せません。</p>
<h2>無料版</h2>
<p>すべての機能が使えます。写真とビデオを1日50件まで削除できます。件数はiPhoneの時刻で毎日0時にリセットされます。</p>
<h2>有料プラン</h2>
<ul>
<li><b>年額プラン</b>：1年間、上限なしで削除できます。現在の期間が終わる24時間前までに解約しない限り、自動で更新されます。更新料金は、期間終了前の24時間以内にApple Accountに請求されます。</li>
<li><b>買い切り</b>：一度の支払いで、ずっと上限なしで削除できます。</li>
</ul>
<p>価格は国や地域によって異なり、購入前にアプリ内に表示されます。支払いはAppleが処理します。サブスクリプションの管理・解約は、iPhoneの「設定」→ ご自分の名前 →「サブスクリプション」から行えます。機種変更や再インストールの後は、アプリの「設定」で「購入を復元」をタップしてください。</p>
<h2>ライセンス</h2>
<p>このアプリには、Appleの標準の<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">使用許諾契約（Licensed Application End User License Agreement）</a>が適用されます。</p>
<h2>免責事項</h2>
<p>アプリが正しく動くよう努めていますが、不具合がまったくないことは保証できません。大切な写真は、別にバックアップをお取りください。</p>
<h2>お問い合わせ</h2>
<p><a href="mailto:{mail}">{mail}</a></p>"""),
("ja", "contact"): ("お問い合わせ", "{app}についてのご質問はメールでどうぞ。", """<h1>お問い合わせ</h1>
<p>ご質問、不具合の報告、ご要望は、メールでお送りください。通常1〜2営業日以内に返信します。</p>
<p class="mail"><a href="mailto:{mail}?subject=%E3%81%82%E3%82%93%E3%81%97%E3%82%93%E5%89%8A%E9%99%A4">{mail}</a></p>
<h2>よくある質問</h2>
<h3>間違えて削除してしまいました</h3>
<p>写真アプリ →「最近削除した項目」を開き、写真を選んで「復元」をタップしてください。30日以内なら戻せます。</p>
<h3>削除したのに容量が増えません</h3>
<p>写真はまだ「最近削除した項目」に残っていて、容量を使っています。写真アプリ →「最近削除した項目」→「選択」→「すべてを削除」で空きます。</p>
<h3>新しいiPhoneで、もう一度買う必要はありますか？</h3>
<p>ありません。同じApple Accountでサインインして、アプリの「設定」で「購入を復元」をタップしてください。</p>
<h3>年額プランの解約方法は？</h3>
<p>iPhoneの「設定」→ ご自分の名前 →「サブスクリプション」→ {app} →「サブスクリプションをキャンセルする」。</p>"""),
}


def url(lang, page):
    return BASE + LANGS[lang][0] + ("" if page == "index" else page + ".html")


def alternates(page):
    rows = [f'<link rel="alternate" hreflang="{l}" href="{url(l, page)}">' for l in LANGS]
    return "<!--i18n-->" + "".join(rows) + f'<link rel="alternate" hreflang="x-default" href="{url("en", page)}"><!--/i18n-->'


def switch(lang, page, sep):
    up = "" if lang == "zh-Hant" else "../"
    f = "" if page == "index" else page + ".html"
    links = [f'<a href="{(up + d + f) or "./"}" hreflang="{l}" lang="{l}">{n}</a>' for l, (d, n) in LANGS.items() if l != lang]
    return "<!--lang--><p>" + sep.join(links) + "</p><!--/lang-->"


def page_html(lang, page):
    t, desc, body = (x.replace("{app}", NAME[lang]).replace("{mail}", MAIL) for x in C[lang, page])
    u, app = UI[lang], NAME[lang]
    title = t if page == "index" else f"{t}{u['sep']}{app}"
    links = [f'<a href="{p}.html">{u[p]}</a>' for p in ("privacy", "terms", "contact")]
    main = body if page == "index" else f'<article class="doc">\n{body}\n</article>'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{u['kw']}">
<link rel="canonical" href="{url(lang, page)}">
{alternates(page)}
<link rel="icon" type="image/png" href="../favicon.png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}og.jpg">
<meta property="og:locale" content="{u['og']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="../style.css">
</head>
<body>
<header class="top"><a class="brand" href="./"><img src="../favicon.png" alt="" width="28" height="28">{app}</a>
<nav>{''.join(links)}</nav></header>
<main>
{main}
</main>
<footer><p>{app}{u['sep']}{u['foot']}</p><p>{u['sep'].join(links)}</p>{switch(lang, page, u['sep'])}</footer>
</body>
</html>
"""


for lang in ("en", "ja"):
    (ROOT / lang).mkdir(exist_ok=True)
    for p in PAGES:
        (ROOT / lang / f"{p}.html").write_text(page_html(lang, p))
for p in PAGES:  # 中文頁只補語言連結
    f = ROOT / f"{p}.html"
    s = re.sub(r"<!--i18n-->.*?<!--/i18n-->\n|<!--lang-->.*?<!--/lang-->", "", f.read_text(), flags=re.S)
    s = s.replace('<link rel="icon"', alternates(p) + '\n<link rel="icon"', 1).replace("</footer>", switch("zh-Hant", p, "・") + "</footer>")
    f.write_text(s)
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{url(l, p)}</loc></url>\n" for l in LANGS for p in PAGES) + "</urlset>\n")
print("ok")
