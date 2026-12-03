# Исходные проверки ЛР6

Успешных проверок: **28**. Ожидаемых падений: **10**.

Не завершены новое поведение, его сочетание с прежними правилами и подключение. Отдельные проверки сравнивают настройки одного класса и поведение после отказа.

Падения ниже связаны с конкретными требованиями [TASK.md](TASK.md). После обязательной части все они должны пройти. Бонус проверяется отдельно и не входит в эти числа.

## Новые последовательности и конфигурации

- `tests.test_progression::test_progression_extra_lab06`
- `tests.test_progression::test_progression_velocity_combines_with_existing_risk`
- `tests.test_progression::test_progression_velocity_configuration_is_validated[0-30]`
- `tests.test_progression::test_progression_velocity_configuration_is_validated[2--1]`
- `tests.test_progression::test_progression_velocity_configuration_is_validated[2-101]`
- `tests.test_progression::test_progression_velocity_configuration_is_validated[2-True]`
- `tests.test_progression::test_progression_velocity_configuration_is_validated[True-30]`

## Предметный контракт и общий интерфейс

- `tests.test_contract::test_velocity_boundary`
- `tests.test_contract::test_velocity_registered_with_other_features`
- `tests.test_review_contract::test_review_velocity_alone_is_not_a_decline`

## Порядок проверки

Из корня проекта: `python check.py lab06`. Сначала прочитайте первый traceback и ожидаемый результат сценария. Не отключайте тесты, которые пока не проходят.

Ошибка импорта или установки не относится к заданию. Если исходный набор результатов отличается, сохраните вывод и сообщите преподавателю; не удаляйте решения и служебные файлы.
