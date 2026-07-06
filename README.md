# Project Documentation Workflow for Google Antigravity

Скилл поддерживает локальную документацию проекта в трёх слоях:

- `docs/HU` — понятные человеку инструкции, проверки и откат;
- `docs/AI` — архитектура, зависимости, контракты и источники истины;
- `docs/Plans` — планы и проверенные точки продолжения работы.

`docs/` автоматически добавляется в `.gitignore` и не должен попадать в
коммиты. Эта ветка предназначена для **Google Antigravity** и Antigravity CLI.

## Репозиторий

Канонический адрес ветки:
`https://github.com/martferrow/project-documentation-workflow/tree/antigravity`.

Лицензия пока не выбрана. До добавления `LICENSE` исходники можно
просматривать, но у других пользователей нет явного разрешения копировать,
изменять и распространять их.

## Глобальная установка

Отправьте Antigravity один промт:

```text
Установи skill из https://github.com/martferrow/project-documentation-workflow/tree/antigravity/skills/project-documentation-workflow глобально для Google Antigravity: скопируй папку skill в ~/.gemini/config/skills/project-documentation-workflow. Не перезаписывай существующую папку без моего подтверждения. Затем аккуратно добавь в ~/.gemini/GEMINI.md, не удаляя существующие инструкции: “For every non-trivial project task, use the project-documentation-workflow skill. If docs/AI/BOOTSTRAP.md exists, read it and docs/Plans/inline.md before broad exploration. If the structure is absent and the task authorizes project changes, initialize it with the skill.” Проверь наличие SKILL.md и всех scripts/assets/references. Если skill не появился в текущем чате, попроси открыть новый чат или перезапустить Antigravity.
```

Папка `~/.gemini/config/skills` делает skill доступным глобально, а
`~/.gemini/GEMINI.md` добавляет постоянное правило. Правило нужно потому, что
автоматический выбор skill остаётся решением модели.

## Установка только в текущий проект

Откройте проект в Antigravity и отправьте:

```text
Установи skill из https://github.com/martferrow/project-documentation-workflow/tree/antigravity/skills/project-documentation-workflow только для текущего workspace: помести папку skill в <workspace-root>/.agents/skills/project-documentation-workflow. Не перезаписывай существующую папку без моего подтверждения. Затем создай или аккуратно обнови workspace rule <workspace-root>/.agents/rules/project-documentation-workflow.md, не удаляя существующие правила, таким текстом: “For every non-trivial project task, use the project-documentation-workflow skill. If docs/AI/BOOTSTRAP.md exists, read it and docs/Plans/inline.md before broad exploration. If the structure is absent and the task authorizes project changes, initialize it with the skill.” Проверь структуру skill и сообщи изменённые пути.
```

Папку `.agents/skills/project-documentation-workflow` и rule в
`.agents/rules/` можно коммитить для всей команды. Создаваемая скиллом папка
`docs/` останется локальной.

## Первый запуск

```text
Используй project-documentation-workflow skill: создай локальную структуру документации в текущем проекте, затем запусти встроенную проверку и исправь найденные ошибки.
```

Bootstrap не перезаписывает существующие файлы. Он создаёт только отсутствующие
каталоги и шаблоны и добавляет точную строку `/docs/` в `.gitignore`.

## Проверка установки

В Antigravity можно спросить:

```text
What skills are available?
```

В Antigravity CLI используйте:

```text
/skills
```

Если Antigravity был запущен до появления каталога skill и не обнаружил его,
начните новый чат или перезапустите Antigravity.

## Совместимость

Antigravity skills используют открытый формат `SKILL.md`, поэтому сама папка
skill почти совпадает с Codex-веткой. Отличаются только установочные пути и
файлы постоянных правил.

Эта ветка использует текущие нативные пути Antigravity:

- глобальные skills: `~/.gemini/config/skills/<skill-folder>/`;
- workspace skills: `<workspace-root>/.agents/skills/<skill-folder>/`;
- глобальное правило: `~/.gemini/GEMINI.md`;
- workspace rules: `<workspace-root>/.agents/rules/`.

В старых материалах может встречаться `.agent/skills`; эта ветка намеренно
использует `.agents/skills`, чтобы соответствовать актуальной документации.

## Обновление

Попросите Antigravity скачать ту же папку из ветки `antigravity`, показать diff
и заменить только файлы skill. Не разрешайте обновлению трогать локальный
`docs/`.

## Надёжность

Skill может запускаться автоматически по `description` или вручную через прямое
упоминание `project-documentation-workflow skill`. Rule повышает постоянство
поведения, но не заменяет технические hooks, если требуется жёсткое
enforcement.

Репозиторий включает smoke-тест для Windows, Linux и macOS.

Официальная документация:
[Antigravity Agent Skills](https://antigravity.google/docs/skills),
[Rules & Workflows](https://antigravity.google/docs/rules-workflows) и
[Best Practices](https://antigravity.google/docs/cli/best-practices).
