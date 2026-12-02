# Домашняя работа №10: PageObject и Allure

Два UI-теста: калькулятор с задержкой 45 секунд и магазин SauceDemo.
Методы PageObject документированы и типизированы. Действия и проверки
размечены шагами Allure.

## Подготовка

Необходимы Python 3.9+, Google Chrome, Java и Allure Commandline.
Установите Allure CLI по инструкции https://allurereport.org/docs/install/.
Все команды ниже выполняются из корня репозитория.

```bash
python -m pip install -r lesson_10/requirements.txt
allure --version
```

## Проверка стиля

```bash
python -m flake8 lesson_10
```

## Запуск тестов и сбор результатов

```bash
python -m pytest lesson_10 -v --alluredir=lesson_10/allure-results --clean-alluredir
```

Ожидается прохождение двух тестов. Для магазина используются демонстрационные
учетные данные и тестовые данные покупателя.

## Просмотр отчета

```bash
allure serve lesson_10/allure-results
```

Для сохранения отчета и последующего просмотра:

```bash
allure generate lesson_10/allure-results -o lesson_10/allure-report --clean
allure open lesson_10/allure-report
```

Папки `allure-results` и `allure-report` исключены из Git.
