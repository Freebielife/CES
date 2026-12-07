# swap.coffee Observatory

## О проекте / токене

swap.coffee — агрегатор обменов в сети TON. CES — служебный токен проекта; его контракт указан в официальном SDK. В метаданных команда заявляет о преимуществах для держателей, включая участие в доходах протокола; это самоописание проекта, а не обещание доходности обсерватории.

Краткое описание по указанным первичным источникам.

Источники (проверены 2026-12-07):

- <https://github.com/swapcoffee/sdk>
- <https://tonapi.io/v2/jettons/EQCl0S4xvoeGeFGijTzicSA8j6GiiugmJW5zxQbZTUntre-1>
- <https://t.me/swap_coffee>

Generated from https://github.com/Freebielife/TON-Observatory-Template.

Run python3 -m scripts.refresh_observatory; python3 build.py; python3 verify.py.
Publish index.html in TON Sites only after independent on-chain verification.
Данные собираются только из подтверждённых ответов источников; отсутствующие и неполные разделы отмечаются отдельно.
Confirmed native TON and canonical USDT swaps are supported. Primary pair is selected at verified discovery. FDV is not circulating market cap. Pool, JVault and TON Raffles checks run daily; unknown sources retain their last verified data. Custom project badges remain independently configured.
Configure your GitHub workflow scheduler before launch.

Foundation version: 2.0.0. Holders show 10, expandable to top 20.
`project.json` is the per-project specification. Contract/pool/precision changes require regenerating from the factory; do not reuse another token's snapshot.
Run `python3 build.py` for an atomic bundle and `build/report.json` size report.
No external fonts, scripts or images are needed to render the saved page. Fresh data checks and manual wallet lookups require network access.
Cloudflare dispatch registration and GitHub repository access remain separate deployment steps. No credentials go into HTML.

## Настройки CES

- Контракт: `EQCl0S4xvoeGeFGijTzicSA8j6GiiugmJW5zxQbZTUntre-1`.
- Точность: 9 знаков; выбранный пользователем флаг: Флаги №022.
- Основная пара для FDV: CES/TON на DeDust, `EQASPiRWg71ek654d2Tr8iKRMG9KP8uy3Pz54zcYavksg_X5`.
- Лента проверяет четыре настроенные пары TON/USDT на DeDust и STON.fi. Другие пары и собственная биржа swap.coffee не входят в ленту; статистика не охватывает весь рынок CES.
- Обе кнопки Kito Trade содержат контракт CES и `ref_freebie`. Открытие карточки и учёт реферала внутри Telegram требуют отдельной проверки.
- UTON отключён владельцем 7 декабря 2026 года. Удаление UTON из 0814 отложено до следующего обновления каталога, без отдельной перезаливки.

## Запуск

`python3 -m pip install -r requirements.txt`, затем `python3 -m scripts.refresh_observatory`, `python3 build.py`, `python3 verify.py`.

Обновление запускается через push или workflow_dispatch. Подключение CES вместо UTON в действующий Cloudflare Worker пока не подтверждено; пустой пример реестра из шаблона нельзя развёртывать поверх рабочего расписания. Публикация main не является загрузкой HTML в TON Storage.
