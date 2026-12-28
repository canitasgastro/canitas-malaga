"""Tienda de bonos regalo y sus páginas SEO (ES / EN). Solo se generan con la
tienda encendida (ver shop_data.py).

  bonos-regalo                              bono regalo restaurante Málaga / restaurant gift voucher Málaga (tienda)
  regalar-cena-malaga                       regalar una cena en Málaga / dinner gift
  regalar-desayuno-malaga                   regalar desayuno o brunch / breakfast gift
  regalar-experiencia-gastronomica-malaga   regalos gastronómicos por ocasión y presupuesto / food gifts
  regalos-de-empresa-malaga                 regalos de empresa / corporate gifts

La compra ocurre siempre en /bonos-regalo/#tienda: el resto de páginas enlazan ahí.
"""
from build import EMAIL, breadcrumb_ld, hours_text, page_hero
from landings import facts, faq_block, faq_ld, split
from menus_data import MAITE_SET_MENUS
from pages import cta_band, gallery, mailto, price
from seo_pages import block, breadcrumb3, hero3, tiles
from shop_data import (PRICE_BREAKFAST, PRICE_ONE, PRICE_TWO, RESIZER_JS, SHOP_LABELS, SHOP_ROUTES, SHOP_URL,
                       VALID_EN, VALID_ES)

HITS = next(m for m in MAITE_SET_MENUS if m["es_name"] == "Menú Hits")


def buy_url(c):
    return c.link("bonos", anchor="tienda")


def buy_actions(c, label=None, extra=None):
    t = c.t
    second = extra or f'<a class="btn btn-ghost-light" href="{c.link("bonos")}">{t("Ver los tres bonos", "See all vouchers")}</a>'
    return f'<a class="btn btn-primary-light" href="{buy_url(c)}">{label or t("Comprar bono", "Buy a voucher")}</a>{second}'


def vouchers(c):
    t = c.t
    return [
        dict(id="restaurante-1", price=PRICE_ONE, name=t("Bono restaurante", "Restaurant voucher"),
             who=t("Para 1 persona, o hasta 10", "For 1 guest, or up to 10"),
             what=t("Un Menú Hits con vino de propiedad en Cañitas Maite Restaurante. Al comprar eliges para cuántas personas.",
                    "One Hits Menu with estate wine at Cañitas Maite Restaurante. Choose the number of guests when you buy."),
             more="regalocena", img="txuleta-vasca-parrilla-canitas-malaga"),
        dict(id="restaurante-2", price=PRICE_TWO, name=t("Bono restaurante para dos", "Restaurant voucher for two"),
             who=t("Para 2 personas", "For 2 guests"),
             what=t("Dos Menús Hits con vino de propiedad en Cañitas Maite Restaurante: una comida o una cena en pareja, ya resuelta.",
                    "Two Hits Menus with estate wine at Cañitas Maite Restaurante: lunch or dinner for two, all taken care of."),
             more="regalocena", img="canitas-malaga-sala-restaurante"),
        dict(id="desayuno", price=PRICE_BREAKFAST, name=t("Bono desayuno", "Breakfast voucher"),
             who=t("Para 1 persona, o hasta 10", "For 1 guest, or up to 10"),
             what=t("El desayuno de productores locales de Cañitas Maite en ME Málaga, cualquier día de la semana de 7:00 a 11:00.",
                    "The Cañitas Maite local-producer breakfast at ME Málaga, any day of the week from 7 to 11 am."),
             more="regalodesayuno", img="desayuno-buffet-productores-locales-malaga"),
    ]


def voucher_cards(c, only=None):
    t = c.t
    items = [v for v in vouchers(c) if not only or v["id"] in only]
    arts = "\n".join(f"""        <article class="voucher">
          <div class="voucher-face">
            <p class="voucher-band">{t('Bono regalo', 'Gift voucher')}</p>
            <p class="voucher-price">{price(c, v['price'])}</p>
          </div>
          <h3>{v['name']}</h3>
          <p class="voucher-who">{v['who']}</p>
          <p class="voucher-what">{v['what']}</p>
          <div class="voucher-actions">
            <a class="btn btn-primary" href="{buy_url(c)}">{t('Comprar', 'Buy')}<span class="sr-only"> {v['name']}, {price(c, v['price'])}</span></a>
            {f'<a class="detail-more" href="{c.link(v["more"])}">{t("Qué incluye", "What’s included")}<span class="sr-only">: {v["name"]}</span> →</a>' if v['more'] != c.key else ''}
          </div>
        </article>""" for v in items)
    return f'      <div class="vouchers vouchers-{len(items)}">\n{arts}\n      </div>'


def steps(c):
    t = c.t
    return tiles([
        (t("1. Elige", "1. Choose"), t("Bono de restaurante o de desayuno, y para cuántas personas.", "A restaurant or breakfast voucher, and for how many guests.")),
        (t("2. Dedícalo", "2. Dedicate it"), t("Marca «¿Es un regalo?», pon el nombre de quien lo recibe y una dedicatoria de hasta 50 caracteres.", "Tick “Is it a gift?”, add the recipient’s name and a dedication of up to 50 characters.")),
        (t("3. Recíbelo", "3. Receive it"), t("Pagas online y el bono llega a tu email con su código. Lo reenvías o lo imprimes y lo entregas en mano.", "Pay online and the voucher arrives in your inbox with its code. Forward it, or print it and hand it over.")),
        (t("4. A disfrutar", "4. Enjoy"), t(f"Quien lo recibe elige el día y tiene {VALID_ES} desde la compra para usarlo.", f"The recipient picks the day, with {VALID_EN} from the date of purchase to use it.")),
    ])


def conditions(c):
    t = c.t
    return facts([
        (t("Validez:", "Validity:"), t(f"{VALID_ES} desde el día de la compra.", f"{VALID_EN} from the date of purchase.")),
        (t("Código:", "Code:"), t("cada bono tiene el suyo.", "each voucher has its own.")),
        (t("Precio:", "Price:"), t("IVA incluido.", "VAT included.")),
        (t("Dónde:", "Where:"), "Hotel ME Málaga by Meliá, Calle Victoria 6, Málaga."),
        (t("Condiciones:", "Terms:"), f'<a href="{c.link("condiciones")}">{t("condiciones de compra", "terms of purchase")}</a>.'),
    ])


def gift_links(c):
    t = c.t
    links = [("bonos", t("Todos los bonos regalo", "All gift vouchers"))] + [(k, t(*SHOP_LABELS[k])) for k in SHOP_ROUTES]
    lis = "".join(f'<li><a href="{c.link(k)}">{label}</a></li>' for k, label in links if k != c.key)
    title = t("Más ideas para regalar", "More gift ideas")
    return f"""  <section class="section">
    <div class="section-inner">
      <nav class="related" aria-label="{title}">
        <p class="eyebrow eyebrow-dark">{title}</p>
        <ul>{lis}</ul>
      </nav>
    </div>
  </section>"""


def shop_widget(c):
    """Tienda de CoverManager incrustada, con su script de altura automática. Si el script
    no llega a cargar, el iframe conserva la altura mínima del CSS y su propio scroll."""
    t = c.t
    setup = "window.iFrameResize&&!this.iFrameResizer&&iFrameResize({minHeight:640},this)"
    late = "var f=document.getElementById('tienda-iframe');f&&!f.iFrameResizer&&iFrameResize({minHeight:640},f)"
    return f"""  <section class="section section-tint" id="tienda">
    <div class="section-inner">
      <div class="section-head">
        <p class="eyebrow eyebrow-dark">{t('Tienda online', 'Online shop')}</p>
        <h2 class="section-title">{t('Compra tu bono', 'Buy your voucher')}</h2>
        <p class="section-intro">{t('Elige el bono, rellena tus datos y paga con tarjeta. Puedes añadir varios a la misma compra.', 'Choose the voucher, fill in your details and pay by card. You can add several to the same order.')}</p>
      </div>
      <div class="shop-widget">
        <iframe id="tienda-iframe" src="{SHOP_URL[c.lang]}" title="{t('Tienda de bonos regalo de Cañitas Maite Restaurante', 'Cañitas Maite Restaurante gift voucher shop')}" allow="payment" loading="lazy" onload="{setup}"></iframe>
        <script src="{RESIZER_JS}" async onload="{late}"></script>
        <p class="reserve-fallback">{t('¿No ves la tienda?', 'Can’t see the shop?')} <a href="{SHOP_URL[c.lang]}" target="_blank" rel="noopener">{t('Ábrela en una ventana nueva', 'Open it in a new window')} ↗</a></p>
      </div>
    </div>
  </section>"""


def products_ld(c):
    return [{
        "@context": "https://schema.org",
        "@type": "Product",
        "@id": c.abs_url("bonos") + "#" + v["id"],
        "name": f"{v['name']} · Cañitas Maite Restaurante",
        "description": v["what"],
        "category": c.t("Bono regalo", "Gift voucher"),
        "image": [c.abs_asset(f"img/{v['img']}.jpg"), c.abs_asset("img/tarjeta-regalo-canitas-maite-malaga.jpg")],
        "brand": {"@type": "Brand", "name": "Cañitas Maite Restaurante"},
        "offers": {"@type": "Offer", "url": c.abs_url("bonos") + "#tienda", "price": v["price"], "priceCurrency": "EUR",
                   "availability": "https://schema.org/InStock"},
    } for v in vouchers(c)]


def gift_faqs(c):
    """Preguntas generales del bono: las usan la tienda, Preguntas frecuentes y llms-full.txt."""
    t = c.t
    e = lambda n: price(c, n)
    return [
        (t("¿Tenéis bonos regalo?", "Do you sell gift vouchers?"),
         t(f'Sí. En <a href="{c.link("bonos")}">Bonos regalo</a> se compran online: restaurante por {e(PRICE_ONE)} por persona ({e(PRICE_TWO)} para dos), con Menú Hits y vino de propiedad, y desayuno por {e(PRICE_BREAKFAST)} por persona.',
           f'Yes. They are sold online on the <a href="{c.link("bonos")}">Gift vouchers</a> page: restaurant at {e(PRICE_ONE)} per person ({e(PRICE_TWO)} for two), with the Hits Menu and estate wine, and breakfast at {e(PRICE_BREAKFAST)} per person.')),
        (t("¿Cuánto tiempo vale el bono regalo?", "How long is the gift voucher valid?"),
         t(f"{VALID_ES} desde el día de la compra. Si es para una fecha lejana, tenlo en cuenta: el plazo cuenta desde que lo compras, no desde que lo regalas.",
           f"{VALID_EN} from the date of purchase. Keep it in mind if the occasion is far off: the period starts when you buy it, not when you give it.")),
        (t("¿Cómo se entrega el bono?", "How is the voucher delivered?"),
         t("Por email, a la dirección de quien compra, con un código propio. Puedes reenviarlo o imprimirlo, y añadir el nombre de quien lo recibe y una dedicatoria.",
           "By email, to the buyer’s address, with its own code. You can forward or print it, and add the recipient’s name and a dedication.")),
        (t("¿Cómo se usa el bono?", "How is the voucher redeemed?"),
         t(f'En el restaurante, <a href="{c.link("reservas")}">reserva mesa</a>, indica que tienes un bono y presenta el código al llegar. Si tienes dudas, escríbenos a {EMAIL}.',
           f'At the restaurant, <a href="{c.link("reservas")}">book a table</a>, mention that you have a voucher and show the code on arrival. Any questions, email us at {EMAIL}.')),
        (t("¿Sirve para el rooftop Cañitas al Fresco?", "Can it be used at the Cañitas al Fresco rooftop?"),
         t("No. Los bonos son para el Menú Hits de Cañitas Maite Restaurante o para el desayuno en ME Málaga. A la azotea se sube sin reserva y se paga allí.",
           "No. Vouchers are for the Hits Menu at Cañitas Maite Restaurante or for breakfast at ME Málaga. The rooftop is walk-in and you pay there.")),
    ]


def bonos(c):
    t = c.t
    name = t("Bonos regalo", "Gift vouchers")
    hero = page_hero(c, t("Tienda online · Cañitas Maite Restaurante", "Online shop · Cañitas Maite Restaurante"),
                     t("Bono regalo de restaurante en Málaga", "Restaurant gift vouchers in Málaga"),
                     t("Regala el Menú Hits con vino en Cañitas Maite Restaurante o un desayuno de productores locales en ME Málaga. Lo compras online y lo recibes por email.",
                       "Give the Hits Menu with wine at Cañitas Maite Restaurante, or a local-producer breakfast at ME Málaga. Buy online and receive it by email."),
                     photo="mejor-croqueta-del-mundo-jamon-joselito", crumbs=[name],
                     actions=f'<a class="btn btn-primary-light" href="#tienda">{t("Comprar bono", "Buy a voucher")}</a>'
                             f'<a class="btn btn-ghost-light" href="#bonos">{t("Comparar bonos", "Compare vouchers")}</a>')
    faqs = gift_faqs(c) + [
        (t("¿Puedo comprar varios bonos a la vez?", "Can I buy several vouchers at once?"),
         t(f'Sí, y cada uno lleva su código. Para regalos de equipo o de clientes, mira <a href="{c.link("regaloempresa")}">Regalos de empresa</a>.',
           f'Yes, and each one has its own code. For team or client gifts, see <a href="{c.link("regaloempresa")}">Corporate gifts</a>.')),
        (t("¿Y si me arrepiento de la compra?", "What if I change my mind?"),
         t(f'Tienes 14 días naturales desde la compra para devolverlo, siempre que no se haya usado. Está explicado en las <a href="{c.link("condiciones")}">condiciones de compra</a>.',
           f'You have 14 calendar days from purchase to return it, provided it has not been used. See the <a href="{c.link("condiciones")}">terms of purchase</a>.')),
    ]
    main = "\n\n".join([
        hero,
        block(t("Tres bonos", "Three vouchers"), t("Elige qué regalar", "Choose your gift"), voucher_cards(c)).replace('<section class="section"', '<section class="section" id="bonos"', 1),
        shop_widget(c),
        block(t("Cómo funciona", "How it works"), t("De tu pantalla a su mesa", "From your screen to their table"), steps(c)),
        split(c, t("Antes de comprar", "Before you buy"), t("Lo que conviene saber", "Good to know"), [
            t("Los bonos de restaurante son para la última planta del hotel ME Málaga by Meliá, en Calle Victoria 6, donde cocinan Javier Sanz y Juan Sahuquillo. El de desayuno es para el buffet del mismo hotel, y no hace falta alojarse.",
              "Restaurant vouchers are for the top floor of ME Málaga by Meliá, Calle Victoria 6, home to the cooking of Javier Sanz and Juan Sahuquillo. The breakfast voucher is for the buffet at the same hotel, with no need to stay there."),
        ], extra=conditions(c)),
        faq_block(c, faqs),
        gift_links(c),
        cta_band(c, t("¿Dudas con tu regalo?", "Questions about your gift?"),
                 t("Escríbenos y te ayudamos a elegir.", "Email us and we will help you choose."),
                 f'<a class="btn btn-primary-light" href="#tienda">{t("Ir a la tienda", "Go to the shop")}</a>'
                 f'<a class="btn btn-ghost-light" href="{mailto(t("Bonos regalo — Cañitas Maite Restaurante", "Gift vouchers — Cañitas Maite Restaurante"))}">{t("Escríbenos", "Email us")}</a>'),
    ])
    return dict(
        nav_title=name,
        title=t("Bono regalo restaurante en Málaga | Cañitas Maite", "Restaurant Gift Voucher Málaga | Cañitas Maite"),
        desc=t(f"Bonos regalo de Cañitas Maite en Málaga centro: Menú Hits con vino ({PRICE_ONE} €, {PRICE_TWO} € para dos) o desayuno en ME Málaga ({PRICE_BREAKFAST} €). Compra online.",
               f"Cañitas Maite gift vouchers in central Málaga: Hits Menu with wine (€{PRICE_ONE}, €{PRICE_TWO} for two) or breakfast at ME Málaga (€{PRICE_BREAKFAST}). Buy online."),
        main=main,
        schema=products_ld(c) + [faq_ld(faqs), breadcrumb_ld(c, name)],
    )


def home_section(c):
    """Sección de la portada con la tienda ya abierta."""
    t = c.t
    rows = "\n".join(
        f'        <li><span class="shop-list-index">{price(c, v["price"])}</span><div><span class="shop-list-title">{v["name"]}</span><small>{v["what"]}</small></div></li>'
        for v in vouchers(c))
    return f"""  <section class="shop" id="tienda" aria-label="{t('Bonos regalo', 'Gift vouchers')}">
    <div class="section-inner shop-grid">
      <div class="shop-copy">
        <p class="eyebrow eyebrow-dark">{t('Tienda online', 'Online shop')}</p>
        <h2 class="section-title">{t('Regala Cañitas Maite', 'Give Cañitas Maite')}</h2>
        <p>{t('Una comida con vino en el restaurante o un desayuno de productores en ME Málaga. Compras el bono online, le pones dedicatoria y lo recibes por email.', 'A meal with wine at the restaurant or a local-producer breakfast at ME Málaga. Buy the voucher online, add a dedication and receive it by email.')}</p>
        <div class="shop-actions">
          <a class="btn btn-primary" href="{buy_url(c)}">{t('Comprar bono', 'Buy a voucher')}</a>
          <a class="detail-more" href="{c.link('bonos')}">{t('Ver los bonos', 'See the vouchers')} →</a>
        </div>
      </div>
      <figure class="shop-mockup">
        {c.img("tarjeta-regalo-canitas-maite-malaga", sizes="(max-width: 860px) 92vw, 520px")}
      </figure>
      <ul class="shop-list">
{rows}
      </ul>
    </div>
  </section>"""


# ---------------------------------------------------------------------------
# Páginas SEO
# ---------------------------------------------------------------------------
def gift_page(c, eyebrow, h1, lead, photo, body, faqs, cta, title, desc, actions=None):
    t = c.t
    name = t(*SHOP_LABELS[c.key])
    parent = t("Bonos regalo", "Gift vouchers")
    return dict(
        nav_title=name, title=title, desc=desc,
        main="\n\n".join([hero3(c, "bonos", parent, name, eyebrow, h1, lead, photo, actions or buy_actions(c))]
                         + body + [faq_block(c, faqs), gift_links(c), cta_band(c, cta[0], cta[1], actions or buy_actions(c))]),
        schema=[faq_ld(faqs), breadcrumb3(c, "bonos", parent, name)],
    )


def photos(c, items):
    return f"""  <section class="section">
    <div class="section-inner">
{gallery(c, items)}
    </div>
  </section>"""


def regalocena(c):
    t = c.t
    e = lambda n: price(c, n)
    menu = tiles([(t(g["es"], g["en"]), "<br>".join(t(es, en) for es, en in g["items"])
                   + (f'<br><em>{t(*g["note"])}</em>' if g.get("note") else "")) for g in HITS["groups"]]
                 + [(t("Y el vino", "And the wine"), t("Vino de propiedad incluido en el bono.", "Estate wine, included in the voucher."))])
    faqs = [
        (t("¿Cuánto cuesta regalar una cena en Cañitas Maite Restaurante?", "How much does a dinner gift at Cañitas Maite Restaurante cost?"),
         t(f"{e(PRICE_ONE)} por persona o {e(PRICE_TWO)} para dos, IVA incluido. El bono cubre el Menú Hits y vino de propiedad.",
           f"{e(PRICE_ONE)} per person or {e(PRICE_TWO)} for two, VAT included. The voucher covers the Hits Menu and estate wine.")),
        (t("¿Se puede usar para comer en vez de cenar?", "Can it be used for lunch instead of dinner?"),
         t(f"Sí. El Menú Hits se sirve todos los días y el restaurante abre {hours_text('es', 'maite')[0].lower() + hours_text('es', 'maite')[1:]}.",
           f"Yes. The Hits Menu is served every day and the restaurant is open {hours_text('en', 'maite')[0].lower() + hours_text('en', 'maite')[1:]}.")),
        (t("¿Hay que elegir la fecha al comprar?", "Do I have to choose a date when buying?"),
         t(f"No. Quien recibe el bono reserva el día que quiera, según disponibilidad, dentro de los {VALID_ES} siguientes a la compra.",
           f"No. The recipient books whichever day suits them, subject to availability, within {VALID_EN} of purchase.")),
        (t("¿Qué hago si hay alergias?", "What about allergies?"),
         t("Basta con decirlo al reservar. El equipo de sala tiene la información de alérgenos de cada plato.",
           "Just let us know when booking. Our team has the allergen information for every dish.")),
    ]
    body = [
        split(c, t("El regalo", "The gift"), t("Una mesa en la última planta", "A table on the top floor"), [
            t("Regalar una cena es regalar un rato juntos. En Cañitas Maite Restaurante ese rato pasa en la última planta del hotel ME Málaga by Meliá, a un minuto de la Plaza de la Merced, con una terraza acristalada que se asoma a los tejados del centro.",
              "Giving a dinner means giving time together. At Cañitas Maite Restaurante that happens on the top floor of ME Málaga by Meliá, one minute from Plaza de la Merced, with a glass-roofed terrace over the old-town rooftops."),
            t("El bono lleva dentro el Menú Hits, el que reúne los platos por los que se conoce a Javier Sanz y Juan Sahuquillo: la croqueta que ganó el título de mejor del mundo en 2021, la brasa y el flan de nata de oveja. Quien lo recibe solo tiene que elegir día.",
              "The voucher includes the Hits Menu, which gathers the dishes Javier Sanz and Juan Sahuquillo are known for: the croquette named best in the world in 2021, the grill and the sheep’s cream flan. All the recipient has to do is pick a day."),
        ], extra=conditions(c)),
        block(t("Menú Hits", "Hits Menu"), t("Qué incluye la cena", "What dinner includes"), menu, tint=True),
        block(t("Los bonos", "The vouchers"), t("Para uno, para dos o para más", "For one, two or more"), voucher_cards(c, ("restaurante-1", "restaurante-2"))),
        photos(c, [("mejor-croqueta-del-mundo-jamon-joselito", t("La mejor croqueta del mundo 2021", "The Best Croquette in the World 2021")),
                   ("lubina-parrilla-pil-pil-canitas-malaga", t("Lubina a la parrilla con pil pil", "Grilled sea bass with pil pil")),
                   ("canitas-malaga-terraza", t("La terraza acristalada", "The glass-roofed terrace"))]),
    ]
    return gift_page(
        c, t("Bono regalo · Cañitas Maite Restaurante", "Gift voucher · Cañitas Maite Restaurante"),
        t("Regalar una cena en Málaga", "Give a dinner in Málaga"),
        t("Menú Hits y vino en Cañitas Maite Restaurante, en pleno centro. Tú compras el bono; la otra persona elige la noche.",
          "The Hits Menu and wine at Cañitas Maite Restaurante, right in the old town. You buy the voucher; they choose the night."),
        "canitas-malaga-sala-restaurante", body, faqs,
        (t("Regala esa cena pendiente", "Give the dinner you owe them"), t(f"Desde {e(PRICE_ONE)} por persona, con vino.", f"From {e(PRICE_ONE)} per person, wine included.")),
        t("Regalar una cena en Málaga | Bono para dos con vino", "Dinner Gift in Málaga | Voucher for Two with Wine"),
        t(f"Regala una cena en Málaga centro: Menú Hits con vino en Cañitas Maite Restaurante, {PRICE_ONE} € por persona o {PRICE_TWO} € para dos. Bono online, {VALID_ES} de validez.",
          f"Give a dinner in Málaga old town: Hits Menu with wine at Cañitas Maite Restaurante, €{PRICE_ONE} each or €{PRICE_TWO} for two. Online voucher, valid {VALID_EN}."),
    )


def regalodesayuno(c):
    t = c.t
    e = lambda n: price(c, n)
    faqs = [
        (t("¿Cuánto cuesta el bono de desayuno?", "How much is the breakfast voucher?"),
         t(f"{e(PRICE_BREAKFAST)} por persona, IVA incluido. Para dos son {e(2 * PRICE_BREAKFAST)}. Al comprar eliges de 1 a 10 personas.",
           f"{e(PRICE_BREAKFAST)} per person, VAT included. For two, {e(2 * PRICE_BREAKFAST)}. You choose from 1 to 10 guests when buying.")),
        (t("¿Hay que estar alojado en el hotel?", "Do they need to be staying at the hotel?"),
         t("No. El desayuno de Cañitas Maite en ME Málaga está abierto a todo el mundo.", "No. The Cañitas Maite breakfast at ME Málaga is open to everyone.")),
        (t("¿Qué días y a qué hora se puede usar?", "Which days and times can it be used?"),
         t(f"De lunes a domingo, de 7:00 a 11:00, durante los {VALID_ES} siguientes a la compra.", f"Monday to Sunday, 7 to 11 am, within {VALID_EN} of purchase.")),
        (t("¿Sirve si lo que quiero regalar es un brunch?", "Does it work as a brunch gift?"),
         t(f'Sí, si os encaja antes de las 11:00: es un desayuno largo, con buffet y platos calientes al momento. Lo contamos en <a href="{c.link("brunch")}">Brunch en Málaga</a>.',
           f'Yes, as long as before 11 am works: it is a long breakfast, with a buffet and hot dishes cooked to order. More in <a href="{c.link("brunch")}">Brunch in Málaga</a>.')),
    ]
    body = [
        split(c, t("El regalo", "The gift"), t("Una mañana sin prisa en el centro", "An unhurried morning in the old town"), [
            t("Es el regalo para quien ya tiene de todo menos tiempo: sentarse sin mirar el reloj, con pan de masa madre, quesos de granja y unos huevos camperos de Coín hechos en el momento. En el hotel ME Málaga by Meliá, a un minuto de la Plaza de la Merced.",
              "A gift for someone who has everything except time: sitting down without watching the clock, with sourdough bread, farm cheeses and free-range Coín eggs cooked to order. At ME Málaga by Meliá, one minute from Plaza de la Merced."),
            t("Funciona muy bien como detalle: un cumpleaños que cae entre semana, unas gracias, un plan para los padres o la primera mañana de alguien que viene a conocer Málaga.",
              "It makes a lovely gesture: a midweek birthday, a thank-you, a treat for your parents or the first morning for someone visiting Málaga."),
        ], extra=conditions(c)),
        block(t("El buffet", "The buffet"), t("Qué hay en la mesa", "What’s on the table"), tiles([
            (t("Panes y bollería", "Breads and pastries"), t("Hogazas de masa madre, molletes y bollería de obradores pequeños.", "Sourdough loaves, molletes and pastries from small bakeries.")),
            (t("Quesos y chacinas", "Cheeses and charcuterie"), t("Quesos de granja y embutidos de carnicerías de pueblo.", "Farm cheeses and cured meats from village butchers.")),
            (t("Huevos al momento", "Eggs to order"), t("Camperos de Coín: poché, fritos, benedict o en tortilla.", "Free-range from Coín: poached, fried, Benedict or as an omelette.")),
            (t("Fruta y bebidas", "Fruit and drinks"), t("Fruta de temporada, zumos, cafés e infusiones.", "Seasonal fruit, juices, coffee and teas.")),
        ]), tint=True),
        block(t("El bono", "The voucher"), t("Bono regalo de desayuno", "Breakfast gift voucher"), voucher_cards(c, ("desayuno",))),
        photos(c, [("desayuno-panes-masa-madre-malaga", t("Panes de masa madre", "Sourdough breads")),
                   ("desayuno-omelette-cremosa", t("Omelette hecha al momento", "Omelette cooked to order")),
                   ("desayuno-fruta-quesos-locales", t("Fruta y quesos de granja", "Fruit and farm cheeses"))]),
    ]
    return gift_page(
        c, t("Bono regalo · ME Málaga by Meliá", "Gift voucher · ME Málaga by Meliá"),
        t("Regalar un desayuno en Málaga", "Give a breakfast in Málaga"),
        t("El desayuno de productores locales de Cañitas Maite en un hotel de cinco estrellas del centro. No hace falta alojarse.",
          "The Cañitas Maite local-producer breakfast at a five-star hotel in the old town. No need to stay the night."),
        "desayuno-buffet-productores-locales-malaga", body, faqs,
        (t("Regala una buena mañana", "Give a good morning"), t(f"{e(PRICE_BREAKFAST)} por persona, cualquier día de la semana.", f"{e(PRICE_BREAKFAST)} per person, any day of the week.")),
        t("Regalar un desayuno en Málaga | Bono desayuno en hotel 5*", "Breakfast Gift in Málaga | 5-Star Hotel Voucher"),
        t(f"Regala un desayuno en Málaga centro: buffet de productores locales y huevos al momento en ME Málaga, {PRICE_BREAKFAST} € por persona. Bono online, todos los días.",
          f"Give breakfast in Málaga old town: a local-producer buffet and eggs to order at ME Málaga, €{PRICE_BREAKFAST} per person. Online voucher, valid any day."),
    )


def regaloexp(c):
    t = c.t
    e = lambda n: price(c, n)
    rows = [
        (e(PRICE_BREAKFAST), t("Desayuno para una persona", "Breakfast for one"), t("Un detalle, un agradecimiento", "A small treat, a thank-you")),
        (e(2 * PRICE_BREAKFAST), t("Desayuno para dos", "Breakfast for two"), t("Padres, amigos, una visita", "Parents, friends, visitors")),
        (e(PRICE_ONE), t("Menú Hits con vino para una persona", "Hits Menu with wine for one"), t("Regalo entre varios, jubilaciones", "Group gifts, retirements")),
        (e(PRICE_TWO), t("Menú Hits con vino para dos", "Hits Menu with wine for two"), t("Aniversarios, bodas, parejas", "Anniversaries, weddings, couples")),
    ]
    head = (t("Presupuesto", "Budget"), t("Qué regalas", "The gift"), t("Encaja con", "Good for"))
    table = ('      <div class="table-wrap gift-table"><table><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
             + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows) + "</tbody></table></div>")
    faqs = [
        (t("¿Qué experiencia gastronómica se puede regalar en Málaga?", "What food experience can I give in Málaga?"),
         t(f"En Cañitas Maite hay dos: el Menú Hits con vino en el restaurante, {e(PRICE_ONE)} por persona, y el desayuno de productores locales en el hotel ME Málaga, {e(PRICE_BREAKFAST)} por persona. Las dos se compran online como bono.",
           f"Cañitas Maite offers two: the Hits Menu with wine at the restaurant, {e(PRICE_ONE)} per person, and the local-producer breakfast at ME Málaga, {e(PRICE_BREAKFAST)} per person. Both are sold online as vouchers.")),
        (t("¿Sirve como regalo de última hora?", "Does it work as a last-minute gift?"),
         t("Sí. Se compra online y llega por email, sin envío ni recogida. Lo imprimes o lo mandas por el móvil.",
           "Yes. You buy it online and it arrives by email, with no shipping or collection. Print it or send it from your phone.")),
        (t("¿Se puede regalar a alguien que no vive en Málaga?", "Can I give it to someone who doesn’t live in Málaga?"),
         t(f"Sí, si va a venir en los {VALID_ES} siguientes a la compra. El restaurante está en el centro histórico y el bono no obliga a alojarse en el hotel.",
           f"Yes, if they are coming within {VALID_EN} of purchase. The restaurant is in the old town and the voucher does not require a hotel stay.")),
        (t("¿Puedo añadir una dedicatoria?", "Can I add a dedication?"),
         t("Sí, de hasta 50 caracteres, además del nombre de quien lo recibe.", "Yes, up to 50 characters, along with the recipient’s name.")),
    ]
    body = [
        split(c, t("Por qué regalar una mesa", "Why give a table"), t("Un regalo que no ocupa sitio", "A gift that takes up no space"), [
            t("Acertar con un objeto es difícil; con una buena mesa, bastante menos. Quien recibe el bono elige el día y la compañía, y se lleva un recuerdo en lugar de otra caja.",
              "Finding the right object is hard; a good table is much easier. The recipient chooses the day and the company, and takes home a memory instead of another box."),
            t("Detrás está la cocina de Javier Sanz y Juan Sahuquillo, los chefs de Cañitas Maite en Casas-Ibáñez, con una estrella Michelin, en su casa de Málaga: la última planta del hotel ME Málaga by Meliá.",
              "Behind it is the cooking of Javier Sanz and Juan Sahuquillo, chefs of the one-Michelin-star Cañitas Maite in Casas-Ibáñez, at their Málaga home: the top floor of ME Málaga by Meliá."),
        ], extra=conditions(c)),
        block(t("Por presupuesto", "By budget"), t("Cuánto quieres gastar", "How much to spend"), table, tint=True),
        block(t("Por ocasión", "By occasion"), t("Qué regalar en cada momento", "What to give, and when"), tiles([
            (t("Aniversario y San Valentín", "Anniversaries and Valentine’s"), t(f'Una <a href="{c.link("regalocena")}">cena para dos</a> con vino. Reservad con tiempo si queréis ese mismo día.', f'A <a href="{c.link("regalocena")}">dinner for two</a> with wine. Book early if you want the day itself.')),
            (t("Cumpleaños", "Birthdays"), t("El bono de una persona si regaláis entre varios, o el de dos para que venga acompañado.", "A single voucher if you are chipping in together, or one for two so they can bring someone.")),
            (t("Día de la Madre y del Padre", "Mother’s and Father’s Day"), t(f'Un <a href="{c.link("regalodesayuno")}">desayuno sin prisa</a> en el centro, que casi nadie se regala a sí mismo.', f'An <a href="{c.link("regalodesayuno")}">unhurried breakfast</a> in the old town, something people rarely treat themselves to.')),
            (t("Navidad y Reyes", "Christmas and Epiphany"), t("No depende de envíos ni de tallas. Imprime el bono y tendrás algo que abrir.", "No shipping, no sizes. Print the voucher and there is something to unwrap.")),
            (t("Bodas y jubilaciones", "Weddings and retirements"), t("Un regalo entre todos, para una mesa de hasta 10 personas.", "A joint gift, for a table of up to 10 guests.")),
            (t("Para dar las gracias", "To say thank you"), t(f'A quien te cuidó la casa, a un cliente o a <a href="{c.link("regaloempresa")}">todo un equipo</a>.', f'To whoever looked after your home, a client or <a href="{c.link("regaloempresa")}">a whole team</a>.')),
        ])),
        photos(c, [("chefs-cocina-canitas-malaga", t("Javier Sanz y Juan Sahuquillo", "Javier Sanz and Juan Sahuquillo")),
                   ("txuleta-vasca-parrilla-canitas-malaga", t("Txuleta vasca a la parrilla", "Basque txuleta on the grill")),
                   ("desayuno-huevos-fritos-papada", t("Huevos fritos con papada ibérica", "Fried eggs with Iberian pork jowl"))]),
    ]
    return gift_page(
        c, t("Ideas para regalar", "Gift ideas"),
        t("Regalar una experiencia gastronómica en Málaga", "Food gifts in Málaga"),
        t(f"Qué regalar según la ocasión y el presupuesto, de {e(PRICE_BREAKFAST)} a {e(PRICE_TWO)}, en el centro de Málaga.",
          f"What to give for each occasion and budget, from {e(PRICE_BREAKFAST)} to {e(PRICE_TWO)}, in Málaga old town."),
        "chefs-cocina-canitas-malaga", body, faqs,
        (t("Un regalo que se come", "A gift to be eaten"), t("Compra el bono online y recíbelo por email.", "Buy the voucher online and receive it by email.")),
        t("Regalar una experiencia gastronómica en Málaga | Ideas", "Food Gifts in Málaga | Restaurant & Breakfast Vouchers"),
        t(f"Ideas para regalar una experiencia gastronómica en Málaga por ocasión y presupuesto: cena con vino para dos o desayuno en hotel 5*, desde {PRICE_BREAKFAST} €.",
          f"Food gift ideas in Málaga by occasion and budget: dinner for two with wine or breakfast at a five-star hotel, from €{PRICE_BREAKFAST}. Vouchers online."),
    )


def regaloempresa(c):
    t = c.t
    e = lambda n: price(c, n)
    subject = t("Regalos de empresa — Cañitas Maite Restaurante", "Corporate gifts — Cañitas Maite Restaurante")
    actions = (f'<a class="btn btn-primary-light" href="{mailto(subject)}">{t("Pide presupuesto", "Request a quote")}</a>'
               f'<a class="btn btn-ghost-light" href="{buy_url(c)}">{t("Comprar online", "Buy online")}</a>')
    faqs = [
        (t("¿Cómo compro bonos para un equipo entero?", "How do I buy vouchers for a whole team?"),
         t(f'Si son pocos, en la <a href="{buy_url(c)}">tienda online</a>: eliges cuántos bonos quieres y cada uno lleva su código. Para cantidades grandes, escríbenos a {EMAIL}.',
           f'For a few, use the <a href="{buy_url(c)}">online shop</a>: choose how many you need and each one has its own code. For larger numbers, email {EMAIL}.')),
        (t("¿Cuánto cuesta un regalo de empresa?", "How much does a corporate gift cost?"),
         t(f"{e(PRICE_BREAKFAST)} por persona el desayuno y {e(PRICE_ONE)} el Menú Hits con vino, IVA incluido.",
           f"{e(PRICE_BREAKFAST)} per person for breakfast and {e(PRICE_ONE)} for the Hits Menu with wine, VAT included.")),
        (t("¿Podéis hacer factura a la empresa?", "Can you issue a company invoice?"),
         t(f"Escríbenos a {EMAIL} antes de comprar, con los datos fiscales y el número de bonos, y te decimos cómo hacerlo.",
           f"Email {EMAIL} before buying, with your billing details and the number of vouchers, and we will tell you how to proceed.")),
        (t("¿Y si preferimos celebrarlo juntos?", "What if we would rather celebrate together?"),
         t(f'Entonces mira <a href="{c.link("cenaempresa")}">Cena de empresa</a> o <a href="{c.link("eventos")}">Eventos de empresa</a>: comedor privado, menús cerrados y rooftop.',
           f'Then see <a href="{c.link("cenaempresa")}">Company dinners</a> or <a href="{c.link("eventos")}">Corporate events</a>: private dining room, set menus and rooftop.')),
    ]
    body = [
        split(c, t("Para equipos y clientes", "For teams and clients"), t("Un detalle que sí se usa", "A gesture people actually use"), [
            t("La cesta de Navidad se reparte; una comida se recuerda. Con un bono, cada persona del equipo elige cuándo viene y con quién, y nadie tiene que cargar con una caja.",
              "A hamper gets shared out; a meal gets remembered. With a voucher, each person on the team chooses when to come and who with, and nobody has to carry a box home."),
            t("Sirve igual para agradecer un proyecto a un cliente, despedir a alguien que se jubila o recibir a una visita que viene a Málaga por trabajo: el hotel ME Málaga by Meliá está en pleno centro, en Calle Victoria 6.",
              "It works just as well to thank a client for a project, say goodbye to someone retiring or welcome a business visitor: ME Málaga by Meliá is right in the old town, at Calle Victoria 6."),
        ], extra=conditions(c)),
        block(t("Ideas", "Ideas"), t("Cuándo regalar un bono", "When to give a voucher"), tiles([
            (t("Navidad", "Christmas"), t("Un bono por persona, con su nombre y su código.", "One voucher per person, with their name and code.")),
            (t("Clientes", "Clients"), t("El bono para dos, para cerrar un año o un proyecto.", "The voucher for two, to close a year or a project.")),
            (t("Jubilaciones y aniversarios", "Retirements and anniversaries"), t("Una cena con vino de parte de todo el equipo.", "A dinner with wine from the whole team.")),
            (t("Bienvenidas y premios", "Welcomes and rewards"), t("Un desayuno en el centro como primer detalle.", "A breakfast in the old town as a first gesture.")),
        ]), tint=True),
        block(t("Los bonos", "The vouchers"), t("Qué podéis regalar", "What you can give"), voucher_cards(c)),
    ]
    return gift_page(
        c, t("Empresas · Bonos regalo", "Companies · Gift vouchers"),
        t("Regalos de empresa en Málaga", "Corporate gifts in Málaga"),
        t("Bonos de restaurante y de desayuno para equipos y clientes, en Cañitas Maite y el hotel ME Málaga by Meliá.",
          "Restaurant and breakfast vouchers for teams and clients, at Cañitas Maite and ME Málaga by Meliá."),
        "canitas-malaga-sala-mesas", body, faqs,
        (t("Cuéntanos para cuántos", "Tell us how many"), t("Dinos el número de bonos y la fecha, y te respondemos por email.", "Let us know the number of vouchers and the date, and we will reply by email.")),
        t("Regalos de empresa en Málaga | Bonos de restaurante", "Corporate Gifts in Málaga | Restaurant Vouchers"),
        t(f"Regalos de empresa en Málaga para equipos y clientes: bonos de restaurante con vino o de desayuno en hotel 5*, desde {PRICE_BREAKFAST} € por persona.",
          f"Corporate gifts in Málaga for teams and clients: restaurant vouchers with wine or breakfast at a five-star hotel, from €{PRICE_BREAKFAST} per person."),
        actions=actions,
    )


PAGES = {"bonos": bonos, "regalocena": regalocena, "regalodesayuno": regalodesayuno,
         "regaloexp": regaloexp, "regaloempresa": regaloempresa}
