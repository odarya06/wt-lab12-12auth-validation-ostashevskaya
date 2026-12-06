# Материалы к отчёту WT-12

- `otchet/wt-lab12-ostashevskaya.docx` — отчёт по лабораторной работе;
- `otchet/wt-lab12-ostashevskaya.pdf` — PDF-версия отчёта;
- `screenshots/` — скриншоты интерфейса, кода и терминала;
- `terminal/` — сохранённый вывод команд;
- `tools/make-report.py` — сборка отчёта DOCX;
- `tools/render_ui.py` — скриншоты страниц и сценариев авторизации;
- `tools/render_code.py` — рендер фрагментов кода;
- `tools/render_terminal.py` — рендер вывода команд;
- `tools/check_scenarios.py` — автоматическая проверка сценариев;
- `tools/structure.py` — дерево структуры проекта.

## Пересборка

```bash
python3 docs/tools/check_scenarios.py
python3 docs/tools/structure.py
python3 docs/tools/render_ui.py
python3 docs/tools/render_code.py
python3 docs/tools/render_terminal.py
python3 docs/tools/make-report.py
```
