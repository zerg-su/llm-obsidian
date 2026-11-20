---
type: synthesis
title: "Orca — возможности и штатные скиллы для ShinraCore"
created: 2026-11-20
updated: 2026-11-20
tags:
  - orca
  - shinracore
  - skills
  - harness
sessions:
  - 01a1f62f-6296-76a1-94cc-11444b712e08
address: c-000133
status: open
question: "Какие возможности и штатные скиллы Orca можно использовать в ShinraCore и что ещё требует проверки?"
related:
  - "[[daily-pipeline-guide]]"
---

# Orca — возможности и штатные скиллы для ShinraCore

Первый срез для облегчённой интеграции ShinraCore. Проверено **20 ноября 2026** на локальном headless runtime Orca **1.4.264** в песочнице Lair. CLI и runtime сообщили одну версию, `orca status` вернул `ready` для runtime и графа, desktop — `blocked`. Схема CLI версии 1 содержит 340 команд. Наличие команды или capability показывает доступный интерфейс. Поведение подтверждаем отдельно на конкретном хосте. [Релиз Orca 1.4.264](https://github.com/stablyai/orca/releases/tag/v1.4.264)

## Что уже даёт Orca

| Область | Подтверждение и применение |
|---|---|
| Проекты и рабочие папки | `project list` и `worktree current` ответили успешно. Orca умеет выбирать рабочую папку, управлять worktree и запускать агент в чате или терминале. Это основной кандидат для перехода из Knowledge в репозиторий проекта. Запуск по такому маршруту ещё предстоит проверить. [Руководство `orca-cli`](https://raw.githubusercontent.com/stablyai/orca/v1.4.264/skill-guides/orca-cli.md) |
| Запуск, наблюдение и продолжение | `agent installed` видит Codex и Claude. Orca предоставляет идентификаторы сессий, чтение состояния и вывод, запуск и маршрутизацию. В ShinraCore ранее проверили возобновление одного Root-чата на 1.4.251 без активного продуктового пайплайна. Текущий прогон проверил доступность CLI, пересоздание и продолжение сессии требуют отдельного сценария. Исторический отчёт — `shinracore/docs/reviews/orca-1.4.251-resume-context.md`. |
| Оркестрация исполнителей | `orchestration run-list` успешно прочитал существующие Runs. По руководству Orca хранит Run, задачи исполнения и попытки Dispatch, передаёт сообщения, принимает отчёты и управляет освобождением исполнителей. `task-list --ready` показывает задачи с выполненными зависимостями, выбор запуска остаётся за координатором. Порядок этапов и приёмка по критериям относятся к Harness. [Руководство `orchestration`](https://raw.githubusercontent.com/stablyai/orca/v1.4.264/skill-guides/orchestration.md) |
| Расписания | `automations list` успешно вернул пустой список. Orca умеет запускать промпт по расписанию в существующей рабочей папке или новом worktree. Это кандидат для периодической работы, когда она понадобится. [Документация Automations](https://api.onorca.dev/docs/cli/automations) |
| Карточки задач | Есть интерфейсы Jira и Linear, а `orchestration task-*` относится к задачам исполнения внутри Run. У v1.4.264 `contributes.taskSources` зарезервирован. В CLI-схеме этого билда нет отдельной группы `tasks` для общего продуктового бэклога. Backlog.md остаётся практичным вариантом первого среза. Для замены нужно проверить создание, чтение, обновление, устойчивые ID и переносимость данных. [Манифест плагина 1.4.264](https://raw.githubusercontent.com/stablyai/orca/v1.4.264/docs/reference/plugin-manifest.md) · [Linear](https://api.onorca.dev/docs/review/linear) · [Jira](https://api.onorca.dev/docs/review/jira) |
| Другие возможности среды | Браузер, desktop computer use, эмуляторы, удалённые среды, просмотр diff, поиск по истории сессий и плагины входят в область Orca. В этом runtime `search --index-status` вернул `enabled: false`, а `plugin list` — `Plugin service is not available on this runtime`. Панели и GUI нужно оценивать отдельно на desktop-хосте, если они понадобятся для интеграции. [Документация Orca](https://api.onorca.dev/docs) |

## Штатные скиллы и хуки

`orca skills list --json` показал **11** тем, и `orca skills get` вернул содержимое каждой. `orca skills installed --json` вернул 50 установленных записей из других источников, без этих 11 имён. Поэтому доступность встроенного руководства и обнаружение установленного `SKILL.md` проверяются отдельно. Для `orca-cli` и `orchestration` команда установки в режиме `--dry-run` построила план с `executed: false`. По документации установленный скилл может быть короткой инструкцией, которая загружает актуальное руководство из того CLI, которым работает агент. [Реестр скиллов Orca](https://api.onorca.dev/docs/cli/skills)

| Темы из CLI 1.4.264 | Где пригодятся |
|---|---|
| `orca-cli` | Повседневное управление проектами, worktree, агентами, терминалами, браузером и расписаниями. Основной скилл для интеграции. |
| `orchestration` | Когда координатору нужно получить результат отдельного исполнителя, задать границы, принять отчёт или продолжить работу по Dispatch. Подключать по сценарию. |
| `orca-jira`, `orca-linear` | Чтение и обновление карточек соответствующего трекера. `jira-tickets` и `linear-tickets` — совместимые названия для существующих установок. |
| `orca-computer-use`, `orca-emulator`, `orca-emulator-android` | Проверка интерфейсов desktop и мобильных приложений. Подключать при наличии соответствующего хоста и задачи. |
| `orca-per-workspace-env`, `orca-plugin-authoring` | Изолированные среды из рецепта и разработка плагинов Orca. Подключать при работе с этими возможностями. |

**Хуки статуса агентов** управляются отдельно через `orca agent hooks status`. На проверенном runtime они включены, Orca видит управляемые записи для Claude и Codex. Для Codex она сообщает, что подтверждение от самого Codex ещё не получено. Фактический переход статусов через этот хук в первом срезе не проверялся. Отдельные механизмы — хуки проекта Claude/Codex, setup-хуки worktree и `contributes.hooks` плагинов Orca. Поддержка `contributes.hooks` есть в манифесте, `contributes.skills` пока зарезервирован. [Agent hooks & memory](https://api.onorca.dev/docs/agents/hooks-memory) · [Манифест плагина 1.4.264](https://raw.githubusercontent.com/stablyai/orca/v1.4.264/docs/reference/plugin-manifest.md)

## Граница интеграции

Штатные скиллы и управляемые хуки остаются в ведении Orca. Для первого среза Harness опирается на `orca-cli` и по необходимости на `orchestration`. Его собственная задача — передать цель и критерии, проверить результат и обновить карточку. Shinra отвечает за долговременные знания, «Инженер» — за документацию проекта. У LLM Obsidian операции `save` и `Stop` по-прежнему выполняют свою работу с Markdown, журналом, индексами и валидацией. [[daily-pipeline-guide]]

Следующая проверка — одна тестовая задача из Knowledge. Координатор выбирает другой проект по явному идентификатору, запускает один Codex-чат, видит фактические переходы статуса, получает результат и проверяет критерий. Затем можно отдельно проверить цикл с одним исполнителем Orca до отчёта и освобождения. Для решения о замене Backlog.md нужен самостоятельный прогон с тестовой карточкой и проверкой переноса её данных. Регистрацию и загрузку скиллов на desktop следует проверять в новой агентной сессии.

## Как повторить инвентаризацию

```sh
orca --version
orca status --json
orca agent-context --json
orca skills list --json
orca skills installed --json
orca skills get orca-cli
orca skills get orchestration --reference coordinator-loop
orca skills install --dry-run --skill orca-cli --skill orchestration --json
orca agent hooks status --json
orca agent installed --json
orca project list --json
orca worktree current --json
orca orchestration run-list --json
orca automations list --json
orca search --index-status --json
orca plugin list --json
```
