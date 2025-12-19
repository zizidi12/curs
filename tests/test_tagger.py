from src.tagging.tagger import tag_text


def test_tagging_order_and_uniqueness():
    text = """
    Запуск MVNO и пилот. Ошибки внедрения и кейсы внедрения. 
    Регуляторика 152-ФЗ, сравнение vs конкуренты, eSIM и тарифы.
    """
    tags = tag_text(text)
    assert tags == "запуск, сравнение, ошибки, кейсы, регуляторика, тарифы, eSIM"
