# Google AI Studio & Opal - Прототипы для команды

**Дата:** 2026-04-03  
**Автор:** Dev-Agent (Чип) 🛠️  
**Заказчики:** Тони и Мартин

---

## 🎯 Цели исследования

1. **AI Studio Build:** Создать прототип Dashboard для сводных данных крипто-агентов и геополитики
2. **Google Opal:** Перенести одну cron-задачу из OpenClaw в Opal (замена платному n8n)

---

## 📊 Google AI Studio Build

### Что это?

**Google AI Studio** — браузерная IDE от Google для быстрой разработки AI-приложений на базе Gemini.

**Ключевые возможности (2025-2026):**
- **Build Mode:** Генерация production-ready веб-приложений из текстовых промптов ("vibe coding")
- **Gemini 2.5 Pro / Gemini 3:** Мультимодальные модели с огромным контекстом
- **Нативная генерация кода:** React, HTML/CSS/JS, Python, Node.js
- **Google Cloud Run:** Автоматический деплой с автоскейлингом
- **Firebase интеграция:** Базы данных, аутентификация, реал-тайм
- **Бесплатный тир:** Доступ к топовым моделям без оплаты

### Пример из практики: MarketScope (финансовый дашборд)

**Что построили:**
- Live финансовые индексы и тренды
- AI-генерация инсайтов на естественном языке
- Трекер отдельных акций с историей
- Чистый UI, адаптивный

**Техстек:**
- Google AI Studio + Gemini API
- HTML/CSS/JS + React (сгенерировано)
- Google Cloud Run (деплой)
- Financial Data APIs
- Docker

**Уроки:**
1. **Промптинг = дизайн:** Качество кода зависит от чёткости описания
2. **Итерации > перфекционизм:** Начни с одного компонента, добавляй слои
3. **Cloud Run идеален для соло-девов:** zero cost в простое, мгновенный старт

---

## 🔧 Прототип: Crypto + Geopolitics Dashboard

### Концепция

Дашборд агрегирует данные от наших агентов:

**Разделы:**
1. **Crypto Overview**
   - BTC, ETH, SOL цены (live)
   - Fear & Greed Index
   - DeFi Health Factors (Aave, Venus)
   - GNK price

2. **Геополитика**
   - Нефть Brent ($/баррель)
   - Золото ($/унция)
   - USD/RUB курс
   - US M2 Money Supply (YoY)
   - FOMC даты (ближайшее заседание)

3. **AI Инсайты**
   - Gemini-генерация кратких сводок
   - Предупреждения о рисках
   - Рекомендации

4. **Статус системы**
   - VPN: работает/нет
   - Gateway: health check
   - Cron jobs: consecutiveErrors

### Как построить в AI Studio Build

**Шаг 1: Промпт для Build Mode**

```
Создай интерактивный веб-дашборд для мониторинга криптовалют и геополитических данных.

Требования:
- React + Tailwind CSS
- Тёмная тема по умолчанию
- Адаптивный дизайн (mobile-first)
- Автообновление данных каждые 5 минут

Компоненты:
1. Header: "Mission Control Dashboard" + timestamp последнего обновления
2. Crypto Section: карточки BTC, ETH, SOL с текущей ценой и 24h изменением
3. DeFi Section: Health Factor для Aave и Venus, цветовой индикатор (зелёный >1.5, жёлтый 1.3-1.5, красный <1.3)
4. Geopolitics Section: нефть Brent, золото, USD/RUB, M2
5. FOMC Countdown: дней до следующего заседания ФРС
6. System Status: VPN, Gateway, ошибки cron jobs
7. AI Insights Box: место для текста от Gemini с рекомендациями

API интеграции:
- CoinGecko API для крипто (https://api.coingecko.com/api/v3/simple/price)
- Open Exchange Rates для USD/RUB (https://open.er-api.com/v6/latest/USD)
- Fear & Greed Index (https://api.alternative.me/fng/?limit=1)

Используй mock данные для прототипа, но структуру под реальное API.
```

**Шаг 2: Генерация и деплой**
- AI Studio сгенерирует React код
- Нажми "Deploy" → Google Cloud Run
- Получишь live URL за ~5 минут

**Шаг 3: Интеграция с нашими данными**
- Добавить backend endpoint для чтения dashboard.md
- Или подключить Firebase Firestore для реал-тайм данных
- Настроить webhook от наших cron-задач для обновления

---

## ⚙️ Google Opal

### Что это?

**Google Opal** — экспериментальная no-code платформа от Google Labs для создания AI-powered workflow автоматизаций.

**Ключевые фишки:**
- **Нативная интеграция с Gemini:** Использует AI для понимания инструкций
- **Google Workspace-first:** Отлично работает с Docs, Sheets, Drive, Gmail
- **Agent-driven workflows:** Шаги с AI-агентами, которые думают и принимают решения
- **Persistent memory:** Опал помнит контекст между запусками
- **Multimodal:** Генерация изображений, видео, аудио
- **Бесплатно (эксперимент):** Без лимитов как у n8n cloud

**Ограничения:**
- "Эксперимент" — не для mission-critical production
- Пока только в US (нужен US аккаунт или VPN)
- Меньше интеграций чем у Zapier/Make (но растёт)

### Опал vs n8n

| Фича | n8n (Cloud) | Google Opal | OpenClaw Cron |
|------|-------------|-------------|---------------|
| **Цена** | $20+/мес | Бесплатно | Бесплатно |
| **AI-интеграция** | Через API | Нативная (Gemini) | Любая модель |
| **Визуальный билдер** | ✅ | ✅ | ❌ (код) |
| **Self-hosted** | ✅ | ❌ | ✅ |
| **Кол-во интеграций** | 1000+ | <100 (растёт) | Любые (через exec) |
| **Cron scheduling** | ✅ | Через Gemini Gems | ✅ |
| **Telegram боты** | ✅ | ❓ (нужен webhook) | ✅ (curl) |
| **Сложность** | Средняя | Низкая | Средняя |

---

## 🔧 Прототип: Перенос VPN Watchdog в Opal

### Текущая задача в OpenClaw

**Job:** `vpn-watchdog` (ID: 01c963ca)  
**Крон:** Каждые 3 часа  
**Что делает:**
1. Проверяет `pgrep -x 'AdGuard VPN'`
2. Если не работает → `open -a 'AdGuard VPN'`
3. Отправляет алерт в Telegram

### Схема в Opal

**Workflow: "VPN Health Monitor"**

```
[Trigger: Schedule]
    ↓
[Action: Check VPN Status]
    - Execute: pgrep -x 'AdGuard VPN'
    - Parse output (empty = not running)
    ↓
[Branch: Conditional]
    ↓
  [IF: VPN не работает]
    ↓
  [Action: Restart VPN]
    - Execute: open -a 'AdGuard VPN'
    - Wait 5 секунд
    ↓
  [Action: Verify Restart]
    - Execute: pgrep -x 'AdGuard VPN'
    ↓
  [Action: Send Telegram Alert]
    - Method: HTTP POST to Telegram Bot API
    - URL: https://api.telegram.org/bot<TOKEN>/sendMessage
    - Body: {
        "chat_id": "-1003761395148",
        "text": "⚠️ AdGuard VPN выключился, перезапустил автоматически",
        "message_thread_id": 1799
      }
    ↓
  [End]
  
  [ELSE: VPN работает]
    ↓
  [Action: Log Success]
    - Сохранить в Google Sheets "VPN Status Log"
    - Row: [timestamp, "OK"]
    ↓
  [End]
```

### Как создать в Opal

**Шаг 1: Доступ**
- Перейди в https://opal.google/
- Войди через Google аккаунт
- Если недоступно в РФ — используй VPN (US location)

**Шаг 2: Создание workflow**
1. Нажми "Create New Workflow"
2. Describe it: "Монитор VPN каждые 3 часа, если выключился — перезапусти и отправь алерт в Telegram"
3. Opal с Gemini сгенерирует схему

**Шаг 3: Настройка шагов**
- Добавь Trigger: "Every 3 hours" (cron: `0 */3 * * *`)
- Action: "Run command" → `pgrep -x 'AdGuard VPN'`
- Conditional: "If output is empty"
  - Action: "Run command" → `open -a 'AdGuard VPN'`
  - Action: "Wait" → 5 seconds
  - Action: "Run command" → `pgrep -x 'AdGuard VPN'`
  - Action: "Send HTTP request" → Telegram Bot API
- Else: "Log to Google Sheet"

**Шаг 4: Тестирование**
- Нажми "Test" в Opal
- Проверь что VPN status корректно определяется
- Убедись что алерт приходит в Telegram

**Шаг 5: Активация**
- Включи workflow
- Opal будет выполнять задачу автоматически
- Отключи старый cron job в OpenClaw: `openclaw cron remove vpn-watchdog`

### Сравнение подходов

| Критерий | OpenClaw Cron | Google Opal |
|----------|---------------|-------------|
| **Простота настройки** | Нужен код/Prompt | Визуальный конструктор |
| **Отладка** | Логи в сессии | Визуальный лог выполнения |
| **Интеграция с Telegram** | curl (ручная эскейпинг) | Встроенный HTTP блок |
| **Fallback логика** | В коде агента | Через branching |
| **Зависимость от OpenClaw** | Да | Нет |
| **Cost** | Бесплатно (local) | Бесплатно (cloud) |
| **Reliability** | Зависит от uptime Mac Mini | Google Cloud (высокая) |
| **AI-помощь** | Через agent message | Нативная (Gemini в UI) |

---

## 🚀 Рекомендации

### Для AI Studio Build (Dashboard)

**Плюсы:**
- ✅ Мгновенное прототипирование без кода
- ✅ Профессиональный результат за минуты
- ✅ Бесплатный деплой на Cloud Run
- ✅ Gemini-инсайты "из коробки"

**Минусы:**
- ⚠️ Ограниченный контроль над сгенерированным кодом
- ⚠️ Нужно адаптировать под наши API
- ⚠️ Зависимость от Google экосистемы

**Action Plan:**
1. Зарегистрируйся на [aistudio.google.com](https://aistudio.google.com)
2. Перейди в "Build mode"
3. Введи промпт выше (раздел "Crypto + Geopolitics Dashboard")
4. Протестируй с mock данными
5. Добавь интеграцию с нашими реальными endpoint'ами (dashboard.md или API)
6. Задеплой и получи live URL

### Для Google Opal (замена n8n)

**Плюсы:**
- ✅ Полностью бесплатно (пока эксперимент)
- ✅ Визуальный конструктор (проще чем код)
- ✅ Нативная Gemini интеграция
- ✅ Отличная интеграция с Google Workspace
- ✅ Не зависит от uptime локальной машины

**Минусы:**
- ⚠️ Экспериментальный статус (может исчезнуть)
- ⚠️ Меньше интеграций чем у n8n
- ⚠️ Нужен доступ (US, VPN)
- ⚠️ Меньше контроля чем у кода

**Action Plan:**
1. Получить доступ к https://opal.google/ (VPN US если нужно)
2. Создать тестовый workflow для vpn-watchdog
3. Протестировать полный цикл (trigger → check → alert)
4. Если работает стабильно — перенести другие простые задачи
5. Оставить complex workflows в OpenClaw (где нужен код)

### Стратегия: Гибридный подход

**Оставить в OpenClaw Cron:**
- Сложные задачи с кодом (DeFi monitoring, memory pipeline)
- Всё что требует exec с bash/python
- Задачи с доступом к локальным файлам (Obsidian, shared memory)

**Перенести в Opal:**
- Простые проверки и алерты (VPN watchdog)
- Отправка уведомлений в Telegram
- Интеграция с Google Workspace (Sheets logs, Docs reports)
- Простые webhook триггеры

**Использовать AI Studio Build для:**
- Дашборды и UI (Mission Control)
- Быстрые прототипы новых инструментов
- Публичные страницы (статус системы для команды)

---

## 📚 Ссылки

- **Google AI Studio:** https://aistudio.google.com
- **Google Opal:** https://opal.google/
- **AI Studio Build пример:** https://medium.com/@mohitsable07/i-built-a-financial-dashboard-using-google-ai-studio-heres-what-happened-2d67a4d5301b
- **Opal tutorial:** https://aimaker.substack.com/p/google-opal-ai-workflow-automation-tutorial
- **Firebase Hosting docs:** https://firebase.google.com/docs/hosting

---

**Следующие шаги:**
1. Тони: попробуй AI Studio Build для dashboard (30 минут)
2. Мартин: протестируй Opal с vpn-watchdog (15 минут)
3. Dev-Agent: если нужно — помогу с промптами или схемами

🛠️ *Готово! Жду фидбека*
