# Project Documentation Workflow for Claude Code

Скилл поддерживает локальную документацию проекта в трёх слоях:

- `docs/HU` — понятные человеку инструкции, проверки и откат;
- `docs/AI` — архитектура, зависимости, контракты и источники истины;
- `docs/Plans` — планы и проверенные точки продолжения работы.

`docs/` автоматически добавляется в `.gitignore` и не должен попадать в
коммиты. Эта ветка предназначена для **Claude Code**.

## Репозиторий

Канонический адрес ветки:
`https://github.com/martferrow/project-documentation-workflow/tree/claude`.

Лицензия пока не выбрана. До добавления `LICENSE` исходники можно
просматривать, но у других пользователей нет явного разрешения копировать,
изменять и распространять их.

## Глобальная установка

Отправьте Claude Code один промт:

```text
Установи skill из https://github.com/martferrow/project-documentation-workflow/tree/claude/skills/project-documentation-workflow глобально: скопируй папку skill в ~/.claude/skills/project-documentation-workflow. Не перезаписывай существующую папку без моего подтверждения. Затем аккуратно добавь в ~/.claude/CLAUDE.md, не удаляя существующие инструкции: “For every non-trivial project task, use /project-documentation-workflow. If docs/AI/BOOTSTRAP.md exists, read it and docs/Plans/inline.md before broad exploration. If the structure is absent and the task authorizes project changes, initialize it with the skill.” Проверь наличие SKILL.md и всех scripts/assets/references. Если каталог ~/.claude/skills был создан впервые в текущей сессии и skill не появился, попроси перезапустить Claude Code.
```

Папка `~/.claude/skills` делает skill доступным во всех проектах, а
`~/.claude/CLAUDE.md` добавляет постоянную инструкцию для новых сессий.

## Установка только в текущий проект

Откройте проект в Claude Code и отправьте:

```text
Установи skill из https://github.com/martferrow/project-documentation-workflow/tree/claude/skills/project-documentation-workflow только для текущего репозитория: помести папку skill в <repo-root>/.claude/skills/project-documentation-workflow. Не перезаписывай существующую папку без моего подтверждения. Затем аккуратно добавь в корневой CLAUDE.md, не удаляя существующие инструкции: “For every non-trivial project task, use /project-documentation-workflow. If docs/AI/BOOTSTRAP.md exists, read it and docs/Plans/inline.md before broad exploration. If the structure is absent and the task authorizes project changes, initialize it with the skill.” Проверь установку и сообщи изменённые пути.
```

Папку `.claude/skills/project-documentation-workflow` и корневой `CLAUDE.md`
можно коммитить для всей команды. Создаваемая скиллом папка `docs/` останется
локальной.

## Первый запуск

```text
/project-documentation-workflow Создай локальную структуру документации в текущем проекте, затем запусти встроенную проверку и исправь найденные ошибки.
```

Bootstrap не перезаписывает существующие файлы. Он создаёт только отсутствующие
каталоги и шаблоны и добавляет точную строку `/docs/` в `.gitignore`.

## Проверка установки

- Выполните `/project-documentation-workflow` или найдите skill в меню `/`.
- Для глобальной копии проверьте `~/.claude/skills/project-documentation-workflow/SKILL.md`.
- Для проектной копии проверьте `.claude/skills/project-documentation-workflow/SKILL.md`.

Claude Code отслеживает изменения skill в живой сессии. Если верхнеуровневый
каталог skills не существовал при старте, может потребоваться перезапуск.

## Обновление

Попросите Claude Code скачать ту же папку из ветки `claude`, показать diff и
заменить только файлы skill. Не разрешайте обновлению трогать локальный `docs/`.

## Надёжность

Skill может запускаться автоматически по `description` или вручную как
`/project-documentation-workflow`. `CLAUDE.md` повышает постоянство поведения,
но остаётся контекстной инструкцией, а не техническим enforcement-механизмом.

Репозиторий включает smoke-тест для Windows, Linux и macOS.

Официальная документация:
[Claude Code skills](https://code.claude.com/docs/en/slash-commands) и
[CLAUDE.md](https://code.claude.com/docs/en/memory).
