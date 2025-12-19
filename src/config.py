from __future__ import annotations

SEED_KEYWORDS = [
    "виртуальный оператор",
    "MVNO",
    "smart mvno",
    "свой сотовый оператор",
    "брендированная мобильная связь",
    "оператор связи для бизнеса",
    "esim для бизнеса",
    "light MVNO",
    "оператор связи для финтеха",
    "оператор связи для банков",
    "интеллектуальный MVNO",
    "digital MVNO",
    "лёгкий MVNO",
    "бренд-реселлер",
    "MVNO под ключ",
]

OPTIONAL_KEYWORDS = [
    "виртуальный мобильный оператор",
    "мобильный виртуальный оператор",
    "мвно",
    "смарт mvno",
    "связь под брендом компании",
    "mobile white label",
    "white-label связь",
    "корпоративная мобильная связь",
    "SIM для бизнеса",
    "корпоративные SIM",
    "enterprise eSIM",
    "MVNE",
    "hosted MVNO",
    "банк как MVNO",
    "мобильный оператор банка",
    "финтех MVNO",
]

NEWS_URL_PATTERNS = [
    r"/news/",
    r"/novosti/",
    r"/press/",
    r"/press-release/",
    r"/pressroom/",
    r"/media/",
    r"/journal/news/",
    r"type=news",
    r"section=news",
    r"rubric=news",
    r"category=news",
]

NEWS_BREADCRUMB_PATTERNS = [
    r"новости",
    r"news",
    r"пресс-релиз",
    r"пресс-служба",
]

NEWS_LEAD_CLICHES = [
    "сообщили",
    "сообщает",
    "пресс-служба",
    "по данным",
    "сегодня",
    "вчера",
    "анонсировал",
    "объявил",
    "заявили",
    "подписали соглашение",
]

NAVIGATION_PATTERNS = [
    r"/tag/",
    r"/tags/",
    r"hashtag",
    r"#",
    r"дайджест",
    r"итоги недели",
    r"подборка",
    r"все материалы",
    r"все новости",
    r"все статьи",
    r"по теме",
    r"search",
    r"/search",
    r"page=",
]

PAYMENT_PATTERNS = [
    r"пополн",
    r"оплат",
    r"баланс",
    r"личный кабинет",
    r"платеж",
    r"комисси",
]

SIP_PATTERNS = [
    r"IP-телефони",
    r"SIP",
    r"SIP-телефони",
    r"SIP trunk",
    r"виртуальная АТС",
    r"облачная АТС",
    r"провайдеры SIP",
]

VACANCY_PATTERNS = [
    r"ваканси",
    r"карьер",
    r"резюме",
    r"работа",
    r"промокод",
    r"купон",
    r"скидк",
    r"комментар",
]

RELEVANCE_RULES = {
    "strong_anchors": [
        "mvno",
        "мвно",
        "виртуальный оператор",
        "mvne",
        "full mvno",
        "light mvno",
        "hosted mvno",
    ],
    "b2b_anchors": [
        "для бизнеса",
        "корпоратив",
        "сотрудник",
        "персонал",
        "sim для бизнеса",
        "esim",
        "банк",
        "финтех",
        "b2b",
    ],
}

MIN_LEAD_LENGTH = 120
MIN_RELEVANCE_SCORE = 5

LEX_TAG_PATTERNS = [
    ("запуск", [r"запуск", r"запустил", r"старт", r"пилот", r"выход на рынок", r"вывод на рынок"]),
    (
        "окупаемость",
        [r"окупаемост", r"ROI", r"ROMI", r"срок окупаемости", r"unit-эконом"],
    ),
    ("сравнение", [r"сравн", r"\bvs\b", r"против", r"альтернат", r"лучше", r"хуже"]),
    (
        "ошибки",
        [r"ошибк", r"фейл", r"проблем", r"риски", r"подводные камни", r"не делайте так"],
    ),
    (
        "кейсы",
        [r"кейс", r"опыт", r"внедрен", r"как мы сделали", r"практик"],
    ),
    (
        "регуляторика",
        [r"лиценз", r"Роскомнадзор", r"ФАС", r"закон", r"регулирован", r"152-ФЗ", r"идентификац", r"регистрац.*SIM"],
    ),
    ("тарифы", [r"тариф"]),
    ("eSIM", [r"esim", r"e-sim"]),
    ("IoT/M2M", [r"iot", r"m2m", r"machine-to-machine"]),
    ("интеграция", [r"интеграц", r"api"]),
    ("безопасность/MDM/anti-fraud", [r"безопасн", r"mdm", r"fraud", r"anti-fraud"]),
]

SOURCES = {
    "banki": "https://www.banki.ru",
    "vc": "https://vc.ru",
    "reddit": "https://www.reddit.com",
    "habr": "https://habr.com",
    "sravni": "https://www.sravni.ru",
    "otzovik": "https://otzovik.com",
    "tadviser": "https://www.tadviser.ru",
}
