# Лабораторная работа № 3: Модульные тесты и CI (GitHub Actions)

Проект интернет-магазина с классами `Product` и `ShoppingCart`, покрытый модульными тестами на `pytest`.

## Запуск тестов локально

```bash
pip install -r requirements.txt
coverage run -m pytest
coverage report -m --fail-under=80
