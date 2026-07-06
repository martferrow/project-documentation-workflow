# Project Documentation Workflow for Codex

Скилл поддерживает локальную документацию проекта в трёх слоях:

- `docs/HU` — понятные человеку инструкции, проверки и откат;
- `docs/AI` — архитектура, зависимости, контракты и источники истины;
- `docs/Plans` — планы и проверенные точки продолжения работы.

`docs/` автоматически добавляется в `.gitignore` и не должен попадать в
коммиты. Скилл работает в Codex app, CLI и IDE extension.

## Версии для других агентов

- [Claude Code](https://github.com/martferrow/project-documentation-workflow/tree/claude)
  — ветка `claude`, нативные пути `.claude/skills` и `CLAUDE.md`.
- [Grok Build](https://github.com/martferrow/project-documentation-workflow/tree/grok)
  — ветка `grok`, нативные пути `.grok/skills` и `AGENTS.md`.
- [Google Antigravity](https://github.com/martferrow/project-documentation-workflow/tree/antigravity)
  — ветка `antigravity`, нативные пути `.agents/skills`,
  `~/.gemini/config/skills` и Antigravity rules.

В каждой ветке README содержит отдельные промты для глобальной и проектной
установки.

## Репозиторий

Канонический адрес:
`https://github.com/martferrow/project-documentation-workflow`.

Лицензия пока не выбрана. До добавления `LICENSE` исходники можно
просматривать, но у других пользователей нет явного разрешения копировать,
изменять и распространять их.

## Глобальная установка

Этот вариант делает скилл доступным во всех проектах пользователя. Отправьте
Codex один промт:

```text
Используй $skill-installer и установи глобально скилл из https://github.com/martferrow/project-documentation-workflow/tree/main/skills/project-documentation-workflow. Затем аккуратно добавь в ~/.codex/AGENTS.md, не удаляя существующие инструкции: “For every non-trivial project task, use $project-documentation-workflow. If docs/AI/BOOTSTRAP.md exists, read it and docs/Plans/inline.md before broad exploration. If the structure is absent and the task authorizes project changes, initialize it with the skill.” Проверь наличие SKILL.md и сообщи итоговые пути. Если скилл не появился в списке, попроси перезапустить Codex.
```

Глобальная установка делает скилл доступным, а правило в
`~/.codex/AGENTS.md` заставляет Codex применять его к нетривиальной работе.
Одного только `allow_implicit_invocation` недостаточно для строгой
обязательности: неявный выбор скилла остаётся решением модели.

## Установка только в текущий проект

Откройте проект в Codex и отправьте:

```text
Установи скилл из https://github.com/martferrow/project-documentation-workflow/tree/main/skills/project-documentation-workflow только для текущего репозитория: помести саму папку скилла в <repo-root>/.agents/skills/project-documentation-workflow. Не перезаписывай существующую папку без моего подтверждения. Затем аккуратно добавь в корневой AGENTS.md, не удаляя существующие инструкции: “For every non-trivial project task, use $project-documentation-workflow. If docs/AI/BOOTSTRAP.md exists, read it and docs/Plans/inline.md before broad exploration. If the structure is absent and the task authorizes project changes, initialize it with the skill.” Проверь структуру скилла и сообщи изменённые пути.
```

Папку `.agents/skills/project-documentation-workflow` и корневой `AGENTS.md`
можно коммитить: тогда правила получит вся команда. Создаваемая скиллом папка
`docs/` останется локальной.

## Первый запуск в проекте

```text
Используй $project-documentation-workflow: создай локальную структуру документации в текущем проекте, затем запусти встроенную проверку и исправь найденные ошибки.
```

Bootstrap не перезаписывает существующие файлы. Он только создаёт отсутствующие
каталоги и шаблоны и добавляет точную строку `/docs/` в `.gitignore`.

## Обновление

Для глобальной копии снова попросите Codex использовать `$skill-installer`.
Установщик безопасно остановится, если папка назначения уже существует: сначала
сравните изменения, затем удалите или переименуйте старую копию и повторите
установку.

Для проектной копии попросите Codex обновить
`.agents/skills/project-documentation-workflow` из того же GitHub URL, показать
diff и не трогать `docs/`.

## Важное ограничение

Новый скилл обычно обнаруживается автоматически, но уже открытый чат мог
получить список скиллов до установки. Если явное упоминание
`$project-documentation-workflow` не работает, перезапустите Codex или откройте
новый чат. Нельзя технически гарантировать внедрение нового скилла в контекст
уже выполняющегося сообщения.

## Структура репозитория

```text
skills/
  project-documentation-workflow/
    SKILL.md
    agents/openai.yaml
    assets/
    references/
    scripts/
```

Перед установкой чужого скилла просмотрите `SKILL.md` и содержимое `scripts/`:
они становятся инструкциями и исполняемыми помощниками для Codex.

Репозиторий включает GitHub Actions smoke-тест для Windows, Linux и macOS.

Официальная документация: [Agent Skills](https://developers.openai.com/codex/skills)
и [Customization](https://developers.openai.com/codex/concepts/customization).
