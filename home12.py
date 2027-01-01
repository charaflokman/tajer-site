"""Home page of the Tajer site (1.2 design): texts and template in ar, fr, en. Used by build.py."""
import json

KINDS = ["grocery", "supermarket", "bakery", "cafe", "restaurant", "clothing", "shoes", "cosmetics",
         "electronics", "hardware", "stationery", "tailoring", "online"]
SCREEN = {"cafe": "hall", "restaurant": "resto", "tailoring": "tailor", "online": "online"}
TOOLS = ["m-scanner", "ledger", "m-stock", "m-terminals", "m-printer-paper", "r-scooter"]

S = {
"ar": dict(
  brand="تاجر", title="تاجر: برنامج البيع لمحلك", h1="محلك كله في برنامج واحد.",
  lead="البيع والمخزون والديون والتقارير، للمحل والمطعم والخياطة والبيع عبر الإنترنت. يعمل حتى لو انقطع الإنترنت.",
  n_net="الطلبات من الإنترنت", n_tools="ماذا يفعل", dl="التحميل",
  langs=[("fr", "Français", "FR"), ("en", "English", "EN")],
  try_="جرّب @B التجريبية", stable_btn="النسخة المستقرة @V", small="لويندوز 64 بت. تجربة 30 يوما، بلا حساب ولا بطاقة بنكية.",
  pick="اختر نشاطك", screen="شاشة تاجر: ",
  kinds=["بقالة", "سوبرماركت", "مخبزة", "مقهى", "مطعم", "ملابس", "أحذية", "تجميل", "إلكترونيات", "أدوات", "مكتبة", "خياطة", "إنترنت"],
  heads=["في البقالة", "في السوبرماركت", "في المخبزة", "في المقهى", "في المطعم", "في محل الملابس", "في محل الأحذية", "في محل التجميل", "في محل الإلكترونيات", "في محل الأدوات", "في المكتبة", "في ورشة الخياطة", "في البيع عبر الإنترنت"],
  shop=["بيع بالرمز أو بالصورة أو بالاسم", "دفتر ديون لكل زبون", "تنبيه قبل نفاد السلعة", "الربح الحقيقي لكل يوم"],
  food=["في الصالة، أو يأخذه معه، أو توصيل", "شاشة للمطبخ وشاشة للزبائن", "رمز على كل طاولة للطلب من الهاتف", "تقسيم الحساب بين الضيوف"],
  clothing=["المقاس واللون لكل قطعة", "ملصقات الأسعار بالرمز", "إرجاع واستبدال بالوصل", "الربح الحقيقي لكل يوم"],
  shoes=["المقاس واللون لكل زوج", "ملصقات الأسعار بالرمز", "إرجاع واستبدال بالوصل", "الربح الحقيقي لكل يوم"],
  tailoring=["القياسات محفوظة لكل زبونة", "العربون والباقي مع كل طلب", "مواعيد القياس والتسليم", "رسالة تذكير جاهزة لواتساب"],
  online=["اتصل، غلّف، سلّم، اقبض", "ثمن التوصيل مع كل طلب", "الطرود الراجعة والملغاة", "موقع جاهز لمحلك"],
  net_h="الزبون يطلب من هاتفه، وأنت تقرر.", net_p="ضع رمزا على كل طاولة. يمسحه الزبون فيرى قائمتك بصورك وألوانك، ولا يدخل طلب إلى المطبخ قبل أن تقبله.",
  ways=[("يمسح الرمز ويختار", "بلا تطبيق ولا حساب.", "صفحة الزبون على الهاتف"), ("يصلك الطلب فتقبله أو ترفضه", "يرن تاجر حتى تجيب، في أي شاشة كنت.", "نافذة وصول طلب"),
        ("داخل المحل أو خارجه", "على Wi-Fi المحل مباشرة، أو عبر الإنترنت من حسابك المجاني في Cloudflare. الرابط والحساب ملكك أنت.", "")],
  tools_h="أدوات المحل، كل واحدة في مكانها.",
  tools=[("البيع السريع", "امسح الرمز أو اضغط الصورة. تاجر يحسب ما ترجعه للزبون."), ("دفتر الديون", "رصيد كل زبون وسقفه، وكشف مطبوع عند الطلب."),
         ("المخزون والصلاحية", "ينبهك قبل أن تنفد السلعة أو ينتهي تاريخها."), ("أكثر من حاسوب", "مخزون وأسعار وزبائن واحدة على حواسيب المحل."),
         ("الوصل والفاتورة", "طابعة 58 أو 80 مم، مع NIF وRC وNIS وAI."), ("التوصيل", "العنوان والهاتف وثمن التوصيل مع الطلب.")],
  keep_h="بياناتك في محلك.", keep_p="المبيعات والزبائن والديون محفوظة في حاسوبك، مع نسخ احتياطية بكلمة سر. الطلبات من الإنترنت اختيارية: إن شغّلتها تمر بحسابك أنت، وتوقفها متى شئت.",
  beta_h="تاجر @B التجريبية", beta_p="فيها المطعم والخياطة والبيع عبر الإنترنت والشكل الجديد. للتجربة فقط: لا تضعها على حاسوب محلك قبل أخذ نسخة احتياطية. لا تحتاج إلى أي برنامج آخر.",
  beta_p2="التجربة 30 يوما. بعدها يحتاج البيع إلى ترخيص، وتبقى بياناتك مفتوحة للقراءة والطباعة والنسخ.", get="حمّل لويندوز 64 بت", notes="الجديد والمشاكل المعروفة", sha="بصمة الملف SHA256",
  st_h="النسخ المستقرة", st_p="للعمل اليومي في المحل.", w64="ويندوز 64 بت", w32="ويندوز 32 بت", apk="أندرويد",
  ins=[("شغّل الملف", "إن قال ويندوز إن الناشر غير معروف، فاضغط More info ثم Run anyway."), ("اتبع خمس خطوات", "اللغة، نشاطك، محلك، أنت، والأمان."), ("ابدأ البيع", "أضف سلعك من ملف Excel أو واحدة واحدة.")],
  foot="تاجر مبني على Floreant POS (ترخيص MRPL 1.2).", offer="عرض المصدر", mrpl="ترخيص MRPL", libs="تراخيص المكتبات", vids="فيديوهات النسخة 1.1", blocked="ويندوز حظر الملف؟"),
"fr": dict(
  brand="Tajer", title="Tajer : la caisse de votre magasin", h1="Tout votre magasin dans un seul logiciel.",
  lead="Ventes, stock, crédits et rapports, pour le magasin, le restaurant, la couture et la vente en ligne. Il marche même quand Internet est coupé.",
  n_net="Commandes par Internet", n_tools="Ce qu’il fait", dl="Télécharger",
  langs=[("ar", "العربية", "ع"), ("en", "English", "EN")],
  try_="Essayer la bêta @B", stable_btn="Version stable @V", small="Pour Windows 64 bits. Essai de 30 jours, sans compte ni carte bancaire.",
  pick="Choisissez votre activité", screen="Écran de Tajer : ",
  kinds=["Épicerie", "Supérette", "Boulangerie", "Café", "Restaurant", "Vêtements", "Chaussures", "Beauté", "Électronique", "Outillage", "Papeterie", "Couture", "En ligne"],
  heads=["À l’épicerie", "À la supérette", "À la boulangerie", "Au café", "Au restaurant", "Au magasin de vêtements", "Au magasin de chaussures", "Au magasin de beauté", "Au magasin d’électronique", "Au magasin d’outillage", "À la papeterie", "À l’atelier de couture", "Pour la vente en ligne"],
  shop=["Vente au code-barres, à l’image ou au nom", "Un carnet de crédit par client", "Une alerte avant la rupture de stock", "Le vrai bénéfice de chaque jour"],
  food=["Sur place, à emporter ou en livraison", "Un écran en cuisine, un écran pour les clients", "Un code sur chaque table pour commander au téléphone", "L’addition partagée entre les convives"],
  clothing=["Taille et couleur pour chaque pièce", "Étiquettes de prix avec code-barres", "Retour et échange avec le ticket", "Le vrai bénéfice de chaque jour"],
  shoes=["Pointure et couleur pour chaque paire", "Étiquettes de prix avec code-barres", "Retour et échange avec le ticket", "Le vrai bénéfice de chaque jour"],
  tailoring=["Les mesures de chaque cliente gardées", "L’acompte et le reste sur chaque commande", "Les dates d’essayage et de livraison", "Un rappel WhatsApp prêt à envoyer"],
  online=["Appeler, emballer, remettre, encaisser", "Le prix de livraison sur chaque commande", "Les colis retournés et annulés", "Un site prêt pour votre magasin"],
  net_h="Le client commande sur son téléphone, vous décidez.", net_p="Posez un code sur chaque table. Le client le scanne et voit votre carte, avec vos photos et vos couleurs. Aucune commande n’entre en cuisine avant votre accord.",
  ways=[("Il scanne et choisit", "Sans application ni compte.", "La page du client sur son téléphone"), ("Vous acceptez ou refusez", "Tajer sonne jusqu’à votre réponse, sur tous les écrans.", "Fenêtre d’arrivée d’une commande"),
        ("Dans le magasin ou dehors", "Par le Wi-Fi du magasin, ou par Internet avec votre compte Cloudflare gratuit. Le lien et le compte sont à vous.", "")],
  tools_h="Les outils du magasin, chacun à sa place.",
  tools=[("Vente rapide", "Scannez le code ou touchez l’image. Tajer calcule la monnaie à rendre."), ("Carnet de crédit", "Le solde et le plafond de chaque client, avec un relevé à imprimer."),
         ("Stock et péremption", "Une alerte avant la rupture ou la date limite."), ("Plusieurs ordinateurs", "Le même stock, les mêmes prix et les mêmes clients sur tous les postes."),
         ("Ticket et facture", "Imprimante 58 ou 80 mm, avec NIF, RC, NIS et AI."), ("Livraison", "L’adresse, le téléphone et le prix de livraison avec la commande.")],
  keep_h="Vos données restent au magasin.", keep_p="Ventes, clients et crédits sont gardés sur votre ordinateur, avec des sauvegardes protégées par mot de passe. Les commandes par Internet sont facultatives : elles passent par votre propre compte, et vous les arrêtez quand vous voulez.",
  beta_h="Tajer @B, version bêta", beta_p="Avec le restaurant, la couture, la vente en ligne et la nouvelle apparence. Pour essai seulement : faites une sauvegarde avant de l’installer sur l’ordinateur du magasin. Aucun autre logiciel à installer.",
  beta_p2="L’essai dure 30 jours. Ensuite, la vente demande une licence ; vos données restent ouvertes à la lecture, à l’impression et à la sauvegarde.", get="Télécharger pour Windows 64 bits", notes="Nouveautés et problèmes connus", sha="Empreinte SHA256",
  st_h="Versions stables", st_p="Pour le travail de tous les jours.", w64="Windows 64 bits", w32="Windows 32 bits", apk="Android",
  ins=[("Lancez le fichier", "Si Windows parle d’un éditeur inconnu, cliquez sur « Informations complémentaires », puis « Exécuter quand même »."), ("Suivez cinq étapes", "La langue, votre activité, votre magasin, vous, et la sécurité."), ("Commencez à vendre", "Ajoutez vos produits depuis un fichier Excel ou un par un.")],
  foot="Tajer est basé sur Floreant POS (licence MRPL 1.2).", offer="Offre de source", mrpl="Licence MRPL", libs="Licences tierces", vids="Vidéos de la version 1.1 (en arabe)", blocked="Windows a bloqué le fichier ?"),
"en": dict(
  brand="Tajer", title="Tajer: the till for your shop", h1="Your whole shop in one program.",
  lead="Sales, stock, customer credit and reports, for shops, restaurants, tailors and online sellers. It keeps working when the internet is down.",
  n_net="Orders from the internet", n_tools="What it does", dl="Download",
  langs=[("ar", "العربية", "ع"), ("fr", "Français", "FR")],
  try_="Try the @B beta", stable_btn="Stable version @V", small="For 64-bit Windows. 30-day trial, no account and no bank card.",
  pick="Choose your business", screen="Tajer screen: ",
  kinds=["Grocery", "Supermarket", "Bakery", "Café", "Restaurant", "Clothes", "Shoes", "Beauty", "Electronics", "Tools", "Stationery", "Tailoring", "Online"],
  heads=["In a grocery", "In a supermarket", "In a bakery", "In a café", "In a restaurant", "In a clothes shop", "In a shoe shop", "In a beauty shop", "In an electronics shop", "In a tool shop", "In a stationery shop", "In a tailor’s workshop", "For online selling"],
  shop=["Sell by barcode, picture or name", "A credit book for each customer", "A warning before you run out", "The real profit of each day"],
  food=["In the hall, takeaway or delivery", "A kitchen screen and a customer screen", "A code on each table to order by phone", "The bill split between guests"],
  clothing=["Size and colour for each piece", "Price labels with barcodes", "Returns and exchanges with the receipt", "The real profit of each day"],
  shoes=["Size and colour for each pair", "Price labels with barcodes", "Returns and exchanges with the receipt", "The real profit of each day"],
  tailoring=["Each customer’s measurements, saved", "The deposit and the rest on each order", "Fitting and delivery dates", "A WhatsApp reminder ready to send"],
  online=["Call, pack, hand over, take the money", "The delivery price on each order", "Returned and cancelled parcels", "A ready website for your shop"],
  net_h="Guests order on their phone. You decide.", net_p="Put a code on each table. Guests scan it and see your menu, with your pictures and colours. No order reaches the kitchen before you accept it.",
  ways=[("They scan and choose", "No app and no account.", "The guest page on a phone"), ("You accept or refuse", "Tajer rings until you answer, on any screen.", "Window of an arriving order"),
        ("In the shop or outside", "Over the shop Wi-Fi, or over the internet with your own free Cloudflare account. The link and the account are yours.", "")],
  tools_h="Shop tools, each in its place.",
  tools=[("Fast selling", "Scan the code or tap the picture. Tajer works out the change."), ("Credit book", "Each customer’s balance and limit, with a statement to print."),
         ("Stock and expiry", "A warning before goods run out or expire."), ("More than one computer", "The same stock, prices and customers on every till."),
         ("Receipt and invoice", "58 or 80 mm printer, with NIF, RC, NIS and AI."), ("Delivery", "The address, phone and delivery price with the order.")],
  keep_h="Your data stays in your shop.", keep_p="Sales, customers and credit are kept on your computer, with password-protected backups. Orders from the internet are optional: they go through your own account, and you can stop them at any time.",
  beta_h="Tajer @B beta", beta_p="With the restaurant, tailoring, online selling and the new look. For testing only: take a backup before you put it on your shop computer. Nothing else to install.",
  beta_p2="The trial lasts 30 days. After that, selling needs a licence; your data stays open to read, print and back up.", get="Download for 64-bit Windows", notes="What is new and known problems", sha="SHA256 fingerprint",
  st_h="Stable versions", st_p="For daily work in the shop.", w64="Windows 64-bit", w32="Windows 32-bit", apk="Android",
  ins=[("Run the file", "If Windows says the publisher is unknown, press More info, then Run anyway."), ("Follow five steps", "Language, your business, your shop, you, and safety."), ("Start selling", "Add your goods from an Excel file or one by one.")],
  foot="Tajer is based on Floreant POS (MRPL 1.2 licence).", offer="Source offer", mrpl="MRPL licence", libs="Third-party licences", vids="Videos of version 1.1 (Arabic)", blocked="Windows blocked the file?"),
}


def render(k, c):
    """One page; c: root, version, win32, android, beta, urls, sizes, beta_sha, notes_url."""
    t, r = S[k], c["root"]
    a, scr = r + "assets/v12/", lambda s: f"{r}assets/v12/{k}/s-{s}.webp"
    fill = lambda s: s.replace("@B", "1.2.0" if c["beta"].startswith("1.2.0") else c["beta"]).replace("@V", c["version"])
    home = {"ar": r or "./", "fr": r + "fr/", "en": r + "en/"}
    langs = "".join(f'<a class="lang" href="{home[l]}" lang="{l}"><i>{n}</i><b>{s}</b></a>' for l, n, s in t["langs"])
    lists = lambda x: t["food"] if x in ("cafe", "restaurant") else t.get(x, t["shop"])
    data = [[x, t["kinds"][i], t["heads"][i], scr(SCREEN.get(x, "shop")), lists(x)] for i, x in enumerate(KINDS)]
    start = KINDS.index("restaurant")
    keys = "".join(f'<button type="button" aria-pressed="{"true" if i == start else "false"}"><img src="{a}shop-{x}.webp" alt="" width="58" height="58">{t["kinds"][i]}</button>' for i, x in enumerate(KINDS))
    lis = "".join(f"<li>{x}</li>" for x in data[start][4])
    w = t["ways"]
    tools = "".join(f'<div><img src="{a}{p}.webp" alt="" loading="lazy"><span><h3>{h}</h3><p>{d}</p></span></div>' for p, (h, d) in zip(TOOLS, t["tools"]))
    rows = "".join(f'<a href="{c["urls"][x]}"><span>{t[n]}</span><small>{v} · {c["sizes"][x]}</small></a>'
                   for x, n, v in (("win64", "w64", c["version"]), ("win32", "w32", c["win32"]), ("apk", "apk", c["android"])))
    ins = "".join(f"<li><b>{h}</b>{d}</li>" for h, d in t["ins"])
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="{k}" dir="{'rtl' if k == 'ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['lead']}"><meta name="theme-color" content="#211E19">
<link rel="icon" href="{r}assets/img/tajer-tile-32.png"><link rel="stylesheet" href="{a}v12.css"></head><body>
<header class="bar"><div class="w"><a class="brand" href="{home[k]}"><img src="{a}tajer-tile.svg" alt="">{t['brand']}</a><nav><a href="#net">{t['n_net']}</a><a href="#tools">{t['n_tools']}</a>{langs}</nav><a class="btn go" href="#download">{t['dl']}</a></div></header>
<main><section class="hero"><div class="w"><div><h1>{t['h1']}</h1><p>{t['lead']}</p><div class="cta"><a class="btn go" href="#beta">{fill(t['try_'])}</a><a class="btn" href="#stable">{fill(t['stable_btn'])}</a></div><p class="small">{t['small']}</p></div><div class="shop"><img id="shop" alt="" src="{a}shop-restaurant.webp"></div></div>
<div class="pick" role="group" aria-label="{t['pick']}"><div class="w" id="pick">{keys}</div></div></section>
<section class="for" aria-live="polite"><div class="w"><div><h2 id="ft">{t['heads'][start]}</h2><ul id="fl">{lis}</ul></div><img class="scr" id="fs" src="{data[start][3]}" alt="{t['screen']}{t['kinds'][start]}"></div></section>
<section class="net" id="net"><div class="w"><div class="head"><h2>{t['net_h']}</h2><p>{t['net_p']}</p></div>
<div class="way"><div><img class="phone" src="{scr('guest')}" alt="{w[0][2]}" loading="lazy"><h3>{w[0][0]}</h3><p>{w[0][1]}</p></div><div><img class="scr" src="{scr('arrive')}" alt="{w[1][2]}" loading="lazy"><h3>{w[1][0]}</h3><p>{w[1][1]}</p></div><div><img src="{a}globe.webp" alt="" width="240" loading="lazy"><h3>{w[2][0]}</h3><p>{w[2][1]}</p></div></div></div></section>
<section class="tools" id="tools"><div class="w"><h2>{t['tools_h']}</h2><div class="tg">{tools}</div></div></section>
<section class="keep"><div class="w"><img src="{a}m-backup.webp" alt="" loading="lazy"><div><h2>{t['keep_h']}</h2><p>{t['keep_p']}</p></div></div></section>
<section class="dl" id="download"><div class="w"><h2>{t['dl']}</h2><div class="two"><div class="card b" id="beta"><h3>{fill(t['beta_h'])}</h3><p>{t['beta_p']}</p><p>{t['beta_p2']}</p><a class="btn go" href="{c['urls']['beta']}">{t['get']}</a><p class="meta">{c['beta_file']} · {c['sizes']['beta']}</p><p class="more"><a href="{c['notes_url']}">{t['notes']}</a></p><details><summary>{t['sha']}</summary><code dir="ltr">{c['beta_sha']}</code></details></div>
<div class="card dark2" id="stable"><h3>{t['st_h']}</h3><p>{t['st_p']}</p><div class="rows">{rows}</div></div></div>
<ol class="ins">{ins}</ol></div></section></main>
<footer><div class="w"><span>{t['foot']}</span><a href="{r}legal/SOURCE_OFFER.txt">{t['offer']}</a><a href="{r}legal/LICENSE-MRPL.txt">{t['mrpl']}</a><a href="{r}legal/THIRD_PARTY_LICENSES.md">{t['libs']} {c['version']}</a><a href="{r}legal/THIRD_PARTY_LICENSES-1.2.0.md">{t['libs']} 1.2.0</a><a href="{r}videos/">{t['vids']}</a><a href="blocked/">{t['blocked']}</a></div></footer>
<script>
const A={js},$=i=>document.getElementById(i),B=[...$("pick").children];
B.forEach((b,i)=>b.onclick=()=>{{const[x,n,h,s,l]=A[i],g=$("shop");B.forEach((e,j)=>e.setAttribute("aria-pressed",j==i));g.src="{a}shop-"+x+".webp";g.classList.remove("in");void g.offsetWidth;g.classList.add("in");$("ft").textContent=h;$("fl").replaceChildren(...l.map(q=>{{const e=document.createElement("li");e.textContent=q;return e}}));$("fs").src=s;$("fs").alt="{t['screen']}"+n}});
</script></body></html>
"""
