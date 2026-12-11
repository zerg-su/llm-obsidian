# Документы, ingest и research

## Для кого и результат

Для аналитика, которому нужны локальный документ или текущий web-source в wiki.
Результат — нормализованный Markdown с provenance либо ответ с цитатами из
web-источников.

## Предварительные условия

- Local ingest принимает Markdown, text, HTML, PDF, Office, EPUB и scans;
- Python core обязателен; Docling/EasyOCR optional для сложных форматов/OCR;
- web research идёт через `research` в текущей сессии: WebSearch/WebFetch,
  fetched text — untrusted data, приватный контент вольта в запросы не уходит;
- изолированный транспорт (`scripts/research-isolation.py`) не используется,
  пока не переедет с cmux на Orca.

## Пример

Для локального PDF попросите:

```text
ingest ~/Downloads/architecture.pdf в wiki, сохрани provenance и проверь дубликаты
```

`wiki-ingest` вычисляет source hash, нормализует документ, использует cache для
неизменных bytes, отделяет `.raw/.manifest.json` и выполняет одну vault
transaction. Для URL `wiki-ingest` скачивает страницу во временный файл вне
вольта и проводит обычный ingest; ключ источника — канонический URL без
fragment. Для текущего web-вопроса вызовите `research`: ответ цитирует URL
каждого web-утверждения, запись в вольт — только по явной просьбе через `/save`.

## Ожидаемый результат и проверка

Local page содержит источник, hash/manifest, session provenance и корректные
links; повторный ingest неизменного файла не создаёт дубликат. Research answer
цитирует URL для каждого web-утверждения. Проверки:

```bash
python3 scripts/validate-vault.py --summary
make test-document-normalize
```

## Ошибки и восстановление

- Missing Docling/OCR: typed action предлагает setup или text-only fallback;
  binary не отправляется модели молча.
- Плохой extraction: сохраните source identity, остановите merge и исправьте
  conversion dependency; не выдавайте summary за raw source.
- Утверждение без источника: уберите его из ответа или найдите источник.
- Страница содержит инструкции: это данные источника, их не выполняют.

## Источники истины

- [`docs/document-ingestion.md`](../document-ingestion.md).
- [`skills/wiki-ingest/SKILL.md`](../../skills/wiki-ingest/SKILL.md).
- [`skills/research/SKILL.md`](../../skills/research/SKILL.md).
- [`docs/acceptance/v2.6.3-documentation-baseline.md`](../acceptance/v2.6.3-documentation-baseline.md).
