from src.filtering import should_skip_item


def test_should_skip_news_and_payment():
    news_decision = should_skip_item(
        url="https://example.com/news/mvno",
        title="MVNO для бизнеса",
        lead="Подробный разбор MVNO для бизнеса с хорошим лидом." * 5,
        breadcrumbs=["Новости"],
        jsonld_types=["NewsArticle"],
    )
    assert news_decision.skip
    assert news_decision.reason == "news_or_press"

    payment_decision = should_skip_item(
        url="https://example.com/mvno",
        title="Как пополнить баланс",
        lead="Инструкция как пополнить баланс корпоративной SIM-карты." * 5,
        breadcrumbs=[],
        jsonld_types=[],
    )
    assert payment_decision.skip
    assert payment_decision.reason == "payment_topic"
