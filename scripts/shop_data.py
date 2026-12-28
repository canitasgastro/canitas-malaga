"""Datos de la tienda online de bonos regalo (CoverManager).

INTERRUPTOR: la tienda está publicada desde el 28-12-2026 (SHOP_LIVE = True).
  - Para apagarla: SHOP_LIVE = False, volver a generar y desplegar → la web dice «Próximamente»
  - Vista previa en local: bash scripts/preview_tienda.sh     → no toca la web ni la exportación

Los precios y condiciones son copia de lo que muestra la tienda de CoverManager
(revisado el 24-12-2026). Si cambian allí, hay que cambiarlos aquí.
"""
import os

SHOP_LIVE = True
if os.environ.get("CANITAS_SHOP") in ("0", "1"):
    SHOP_LIVE = os.environ["CANITAS_SHOP"] == "1"

SHOP_URL = {
    "es": "https://www.covermanager.com/eco/buy_products/canitas-maite-melia-me-malaga/spanish",
    "en": "https://www.covermanager.com/eco/buy_products/canitas-maite-melia-me-malaga/english",
}
RESIZER_JS = "https://www.covermanager.com/js/iframeResizer/iframeResizer.min.js"

PRICE_ONE, PRICE_TWO, PRICE_BREAKFAST = 88, 176, 39
VALID_ES, VALID_EN = "6 meses", "6 months"

# Vendedor de los bonos. OJO: la tienda de CoverManager identifica como titular a KERAD EB SL
# (B66066531, Barcelona) y la web a CAÑITAS GASTRO, S.L. Hasta que se confirme quién vende,
# las condiciones remiten al aviso legal de la tienda. Ej.: "CAÑITAS GASTRO, S.L. (NIF B24760928)".
SELLER = ""

# Páginas nuevas; solo existen con la tienda encendida.
SHOP_ROUTES = {
    "regalocena": ("regalar-cena-malaga/", "en/dinner-gift-malaga/"),
    "regalodesayuno": ("regalar-desayuno-malaga/", "en/breakfast-gift-malaga/"),
    "regaloexp": ("regalar-experiencia-gastronomica-malaga/", "en/food-gifts-malaga/"),
    "regaloempresa": ("regalos-de-empresa-malaga/", "en/corporate-gifts-malaga/"),
}
SHOP_LABELS = {
    "regalocena": ("Regalar una cena en Málaga", "Dinner gift in Málaga"),
    "regalodesayuno": ("Regalar un desayuno en Málaga", "Breakfast gift in Málaga"),
    "regaloexp": ("Regalar una experiencia gastronómica", "Food gifts in Málaga"),
    "regaloempresa": ("Regalos de empresa en Málaga", "Corporate gifts in Málaga"),
}


def breakfast_gift_answer(c, or_email=""):
    """Respuesta a «¿Se puede regalar?» en las páginas de desayuno (sin precio: esas páginas no llevan precios)."""
    if SHOP_LIVE:
        return c.t(f'Sí: hay un bono regalo de desayuno, para una persona o para las que quieras, que se compra online. Mira <a href="{c.link("regalodesayuno")}">Regalar un desayuno en Málaga</a>.',
                   f'Yes: there is a breakfast gift voucher, for one person or as many as you like, sold online. See <a href="{c.link("regalodesayuno")}">Breakfast gift in Málaga</a>.')
    if or_email:
        return c.t(f'Sí, tenemos tarjeta regalo de desayuno para dos personas. Mira <a href="{c.link("bonos")}">Bonos regalo</a> o escríbenos a {or_email}.',
                   f'Yes, there is a breakfast gift card for two. See <a href="{c.link("bonos")}">Gift vouchers</a> or email us at {or_email}.')
    return c.t(f'Sí: hay tarjeta regalo de desayuno para dos. Mira <a href="{c.link("bonos")}">Bonos regalo</a>.',
               f'Yes: there is a breakfast gift card for two. See <a href="{c.link("bonos")}">Gift vouchers</a>.')
