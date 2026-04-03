# Промпт для Google AI Studio Build

**Использование:** Скопируй этот текст в Google AI Studio → Build mode → введи промпт

---

## Промпт

```
Создай полнофункциональный интерактивный дашборд "Mission Control" для мониторинга криптовалют и геополитических данных.

Технические требования:
- React 18 + TypeScript
- Tailwind CSS для стилей
- Реактивные компоненты с автообновлением каждые 5 минут
- Тёмная тема (фон: #0d1117, акценты: #58a6ff для инфо, #f78166 для алертов)
- Адаптивный дизайн (grid layout: 3 колонки desktop, 1 колонка mobile)
- Framer Motion для плавных анимаций при обновлении данных
- Recharts для графиков изменения цен

Структура дашборда:

## 1. Header (sticky top)
- Заголовок: "🖥️ Mission Control Dashboard"
- Timestamp последнего обновления: "Обновлено: [дата время MSK]"
- Индикатор статуса: зелёный кружок если все системы OK, красный если есть ошибки
- Кнопка "Force Update" для ручного обновления

## 2. System Status (верхняя панель, 4 карточки в ряд)
Карточка 1: VPN
- Иконка: 🔒
- Статус: "Connected" / "Disconnected"
- Цвет: зелёный/красный
- Последняя проверка: время

Карточка 2: Gateway
- Иконка: 🌐
- Статус: "Healthy" / "Error"
- Uptime: XX часов
- HTTP 200/500

Карточка 3: Cron Jobs
- Иконка: ⏰
- Текст: "22 active, 0 errors"
- Если ошибки > 0 — красный фон
- Tooltip: список job'ов с consecutiveErrors > 0

Карточка 4: Database
- Иконка: 🗄️
- PostgreSQL: "Connected" / "Disconnected"
- Размер базы: XX MB

## 3. Crypto Prices (3 карточки в ряд)
Каждая карточка содержит:
- Название + иконка (BTC 🟠, ETH 🔵, SOL 🟣)
- Текущая цена: $XX,XXX.XX
- 24h изменение: +X.XX% (зелёный) или -X.XX% (красный)
- Мини-график sparkline (последние 24 часа)
- Клик по карточке открывает модалку с деталями

API: CoinGecko
GET https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd&include_24hr_change=true

## 4. DeFi Positions (2 карточки)
Карточка 1: Aave V3 (Arbitrum)
- Label: "Aave Health Factor"
- Большое число: 1.85
- Цвет фона: зелёный (>1.5), жёлтый (1.3-1.5), красный (<1.3)
- Collateral: BTC + ETH
- Borrowed: USDC $X,XXX
- LTV: XX%
- Предупреждение если HF < 1.5: "⚠️ Risk Zone"

Карточка 2: Jupiter Lend (Solana)
- Label: "Jupiter HF"
- Health Factor: 2.10
- Collateral: JLP
- Borrowed: USDC
- Цветовая индикация как у Aave

API: Локальный скрипт defi_chrome_monitor.py --json
Или mock данные для прототипа:
{
  "aave": {"health_factor": 1.85, "collateral_usd": 50000, "borrowed_usd": 25000, "ltv": 0.50},
  "jupiter": {"health_factor": 2.10, "collateral_usd": 30000, "borrowed_usd": 12000, "ltv": 0.40}
}

## 5. Геополитика (2 колонки)
Левая колонка:
- Золото: $XXXX.XX / oz (изменение за 24h)
- Серебро: $XX.XX / oz
- Нефть Brent: $XX.XX / barrel

Правая колонка:
- USD/RUB: XX.XX (курс рубля)
- US M2 Money Supply: $XX.XT (YoY +X.X%)
- Fear & Greed Index: XX (Greed/Fear) с emoji-индикатором

API:
- Золото/серебро: https://api.coingecko.com/api/v3/simple/price?ids=tether-gold,pax-gold&vs_currencies=usd
- Нефть: search "Brent oil price" или API
- USD/RUB: https://open.er-api.com/v6/latest/USD (найди RUB rate)
- M2: search "US M2 money supply 2026"
- Fear & Greed: https://api.alternative.me/fng/?limit=1

## 6. FOMC Countdown
- Заголовок: "📅 Next FOMC Meeting"
- Большой countdown timer: "45 days 12:34:56"
- Дата: "April 29, 2026"
- Прогресс бар: сколько прошло с последнего заседания
- Список ближайших дат 2026:
  - Apr 29
  - May 5-6
  - Jun 16-17
  - Jul 28-29
  - Sep 15-16
  - Oct 27-28
  - Dec 15-16

## 7. GNK Token
- Цена: $0.XXX
- 24h change: +/-X%
- Market Cap: $XXM
- Volume: $X.XM
- Цель Тони: "Target: < $0.60" (показать как horizontal line на мини-графике)

API: https://api.coingecko.com/api/v3/simple/price?ids=gnk&vs_currencies=usd&include_24hr_change=true
или локальный скрипт gnk_monitor.py

## 8. AI Insights Box (широкий блок внизу)
- Заголовок: "🧠 AI Insights"
- Контейнер для текста от Gemini:
  - Краткая сводка рынка (2-3 предложения)
  - Предупреждения о рисках (если BTC падает >5%, нефть >$100, HF < 1.5)
  - Рекомендации (что делать Тони сегодня)
- Пример текста:
  "BTC растёт на 3% за 24h, позитивный настрой. Ваш Aave HF в безопасной зоне (1.85). Нефть Brent стабилизировалась на $75. Следующее заседание FOMC через 45 дней — ожидайте волатильности."

Этот блок обновляется через Gemini API после каждого сбора данных.

## 9. Alerts Panel (collapsible sidebar справа)
- Показывать если есть активные алерты
- Список предупреждений:
  - 🔴 BTC down 5% (критический)
  - 🟡 VPN disconnected 2h ago
  - 🟢 DeFi HF OK
- Каждый алерт: иконка + текст + время
- Можно закрыть алерт (dismiss)

## Функциональность:

### Автообновление
- Fetch данных каждые 5 минут
- Показывать skeleton loader во время загрузки
- Плавный fade-in при обновлении

### Force Update
- Кнопка в header
- При клике: немедленно fetch все API
- Показать loading spinner
- Обновить timestamp

### Error Handling
- Если API недоступен — показать последнюю успешную цену + "⚠️ stale data"
- Retry логику (3 попытки с 5s интервалом)
- Fall back на mock данные если все retry провалились

### Анимации
- Числа анимируются при изменении (counting animation)
- Карточки с slight hover effect (scale 1.02)
- Progress bars с smooth transition

### Мобильная версия
- Single column layout
- Карточки занимают 100% width
- Алерты panel внизу вместо sidebar
- Уменьшенные шрифты (text-sm)

## Моковые данные для прототипа:

```typescript
const mockData = {
  crypto: {
    bitcoin: { usd: 94521, usd_24h_change: 2.34 },
    ethereum: { usd: 3245, usd_24h_change: -1.23 },
    solana: { usd: 178, usd_24h_change: 5.67 }
  },
  defi: {
    aave: { health_factor: 1.85, collateral_usd: 50000, borrowed_usd: 25000, ltv: 0.50 },
    jupiter: { health_factor: 2.10, collateral_usd: 30000, borrowed_usd: 12000, ltv: 0.40 }
  },
  geopolitics: {
    gold: 2345.67,
    silver: 28.45,
    oil_brent: 75.32,
    usd_rub: 92.50,
    m2_supply: "21.5T",
    m2_yoy: 5.2,
    fear_greed: 72 // "Greed"
  },
  fomc: {
    next_meeting: "2026-04-29",
    days_until: 26,
    upcoming: ["Apr 29", "May 5-6", "Jun 16-17"]
  },
  gnk: {
    price: 0.73,
    change_24h: -2.1,
    market_cap: 73000000,
    volume: 1200000
  },
  system: {
    vpn: "connected",
    gateway: "healthy",
    cron_errors: 0,
    database: "connected"
  }
};
```

## Цветовая схема:

- Фон: #0d1117 (тёмно-серый)
- Карточки: #161b22 (чуть светлее)
- Границы: #30363d
- Текст основной: #c9d1d9
- Текст вторичный: #8b949e
- Зелёный (успех): #3fb950
- Красный (алерт): #f85149
- Жёлтый (предупреждение): #d29922
- Синий (инфо): #58a6ff

## Шрифты:
- Inter или SF Pro (system-ui fallback)
- Заголовки: font-bold 24-32px
- Текст: 14-16px
- Моно для чисел: font-mono

## Импорты:
```
import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { LineChart, Line, ResponsiveContainer } from 'recharts';
```

Создай полный рабочий React компонент App.tsx с TypeScript типами, используя эти данные. Сделай код production-ready с обработкой ошибок и loading states.
```

---

## Как использовать:

1. Открой [Google AI Studio](https://aistudio.google.com)
2. Перейди в **Build mode**
3. Вставь промпт выше
4. Нажми **Generate**
5. AI Studio создаст код за ~2-5 минут
6. Протестируй в preview
7. Нажми **Deploy** → Google Cloud Run
8. Получишь live URL типа: `https://mission-control-xxx.run.app`

## Кастомизация после генерации:

- Добавь реальные API endpoint'ы вместо mock данных
- Подключи Gemini API для AI Insights
- Настрой Firebase для real-time обновлений (если нужно)
- Добавь аутентификацию если дашборд приватный

---

**Готово!** 🚀
