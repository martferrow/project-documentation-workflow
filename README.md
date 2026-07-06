# Project Documentation Workflow for Grok Build

Скилл поддерживает локальную документацию проекта в трёх слоях:

- `docs/HU` — понятные человеку инструкции, проверки и откат;
- `docs/AI` — архитектура, зависимости, контракты и источники истины;
- `docs/Plans` — планы и проверенные точки продолжения работы.

`docs/` автоматически добавляется в `.gitignore` и не должен попадать в
коммиты. Эта ветка предназначена для **Grok Build CLI**.

## Репозиторий

Канонический адрес ветки:
`https://github.com/martferrow/project-documentation-workflow/tree/grok`.

Лицензия пока не выбрана. До добавления `LICENSE` исходники можно
просматривать, но у других пользователей нет явного разрешения копировать,
изменять и распространять их.

## Глобальная установка

Отправьте Grok Build один промт:

```text
Установи skill из https://github.com/martferrow/project-documentation-workflow/tree/grok/skills/project-documentation-workflow глобально: скопируй папку skill в ~/.grok/skills/project-documentation-workflow. Не перезаписывай существующую папку без моего подтверждения. Затем аккуратно добавь в ~/.grok/AGENTS.md, не удаляя существующие инструкции: “For every non-trivial project task, use /project-documentation-workflow. If docs/AI/BOOTSTRAP.md exists, read it and docs/Plans/inline.md before broad exploration. If the structure is absent and the task authorizes project changes, initialize it with the skill.” Проверь наличие SKILL.md и всех scripts/assets/references, затем запусти grok inspect и убедись, что skill и файл правил обнаружены.
```

Папка `~/.grok/skills` делает skill доступным во всех проектах, а
`~/.grok/AGENTS.md` добавляет глобальное правило.

## Установка только в текущий проект

Откройте проект в Grok Build и отправьте:

```text
Установи skill из https://github.com/martferrow/project-documentation-workflow/tree/grok/skills/project-documentation-workflow только для текущего репозитория: помести папку skill в <repo-root>/.grok/skills/project-documentation-workflow. Не перезаписывай существующую папку без моего подтверждения. Затем аккуратно добавь в корневой AGENTS.md, не удаляя существующие инструкции: “For every non-trivial project task, use /project-documentation-workflow. If docs/AI/BOOTSTRAP.md exists, read it and docs/Plans/inline.md before broad exploration. If the structure is absent and the task authorizes project changes, initialize it with the skill.” Запусти grok inspect и сообщи обнаруженные пути skill и rules.
```

Папку `.grok/skills/project-documentation-workflow` и корневой `AGENTS.md`
можно коммитить для всей команды. Создаваемая скиллом папка `docs/` останется
локальной.

## Первый запуск

```text
/project-documentation-workflow Создай локальную структуру документации в текущем проекте, затем запусти встроенную проверку и исправь найденные ошибки.
```

Bootstrap не перезаписывает существующие файлы. Он создаёт только отсутствующие
каталоги и шаблоны и добавляет точную строку `/docs/` в `.gitignore`.

## Проверка установки

```text
grok inspect
```

Команда должна показать установленный skill и загруженные instruction-файлы.
В интерактивном интерфейсе используйте `/skills`; прямой вызов —
`/project-documentation-workflow`.

Если Grok был запущен до появления каталога skill и не обнаружил его, начните
новую сессию и снова выполните `grok inspect`.

## Совместимость

Grok Build также умеет читать Claude Code skills, `CLAUDE.md`, проектные
`AGENTS.md` и пользовательские skills из `~/.agents/skills`. Эта ветка
использует нативные `.grok`-пути, чтобы установка и диагностика были
однозначными.

## Grok в браузере и мобильных приложениях

Эта файловая установка со скриптами предназначена для Grok Build CLI.
В grok.com, iOS и Android пользовательские skills создаются через встроенный
Skill Creator или разговор с Grok; официальная документация не описывает
установку такой GitHub-папки в веб-приложение.

## Обновление

Попросите Grok Build скачать ту же папку из ветки `grok`, показать diff и
заменить только файлы skill. Не разрешайте обновлению трогать локальный `docs/`.
После обновления выполните `grok inspect`.

## Надёжность

Skill может запускаться автоматически по `description` или вручную как
`/project-documentation-workflow`. `AGENTS.md` повышает постоянство поведения,
но не заменяет технические hooks, если требуется жёсткое enforcement.

Репозиторий включает smoke-тест для Windows, Linux и macOS.

Официальная документация:
[Grok Build skills](https://docs.x.ai/build/features/skills-plugins-marketplaces),
[AGENTS.md](https://docs.x.ai/build/features/project-rules) и
[grok inspect](https://docs.x.ai/build/overview).
