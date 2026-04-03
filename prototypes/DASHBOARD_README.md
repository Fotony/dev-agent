# Mission Control Dashboard v2.0

**Bloomberg-style терминал с real-time данными**

---

## 📁 Структура файлов

```
dev-agent/
├── mission-control.html          # Главный дашборд (открыть в Chrome)
├── dashboard-data.json           # Данные (обновляется автоматически)
├── flint-insights.json           # Данные от агента Flint
└── scripts/
    └── update_dashboard.py       # Скрипт обновления данных (каждые 60 сек)
```

---

## 🚀 Быстрый старт

### Вариант A: Статичный мокап (готово сейчас)

Просто открой файл в Chrome:

```
file:///Users/claw/.openclaw/workspace/agents/dev-agent/mission-control.html
```

 Dashboard покажет **моковые данные** из `dashboard-data.json`.

### Вариант B: Real-time режим (с автообновлением)

**1. Запусти фоновый скрипт обновления:**

```bash
# В отдельном терминале
cd /Users/claw/.openclaw/workspace/agents/dev-agent
python3 scripts/update_dashboard.py &

# Или через cron (каждую минуту)
* * * * * python3 ~/.openclaw/workspace/agents/dev-agent/scripts/update_dashboard.py
```

**2. Открой дашборд в Chrome:**

```
file:///Users/claw/.openclaw/workspace/agents/dev-agent/mission-control.html
```

**3. Дашборд будет обновляться каждые 60 секунд:**
- Реальные цены BTC, ETH, SOL (CoinGecko API)
- GNK price
- Fear & Greed Index
- USD/RUB курс
- Данные из `flint-insights.json`

---

## 🎯 Дизайн (Bloomberg Terminal Style)

**Компактная компоновка:**
- Строго `100vh` — без скролла
- CSS Grid: 2 колонки × 2 ряда
- Header bar: 48px
- 4 панели с данными

**Панели:**
1. **Crypto Markets** — BTC, ETH, SOL, GNK (real-time prices)
2. **DeFi Positions** — Aave HF, Jupiter HF (цветовая индикация SAFE/WARNING/DANGER)
3. **Geopolitics & Macro** — Gold, Brent Oil, USD/RUB, Fear & Greed, Iran Alert, FOMC Countdown
4. **Flint Insights** — AI research summary от агента Flint

**Цветовая схема:**
- Фон: `#0a0e14` (тёмно-синий)
- Панели: `#111820`
- Акцент: `#58a6ff` (голубой)
- Успех: `#3fb950` (зелёный)
- Предупреждение: `#d29922` (жёлтый)
- Опасность: `#f85149` (красный)

**Типографика:**
- JetBrains Mono — для чисел и кода
- Inter — для текста

---

## 🔧 Интеграция с Flint Agent

**Как Flint обновляет данные:**

1. Flint agent пишет в файл `flint-insights.json`:

```json
{
  "title": "Flint Research Analysis",
  "last_updated": "2026-04-03T22:45:00+03:00",
  "summary": "Краткий анализ ситуации...",
  "key_points": [
    "Пункт 1",
    "Пункт 2"
  ],
  "risk_level": "Medium",
  "confidence": 0.78
}
```

2. Python-скрипт `update_dashboard.py` автоматически подтягивает этот файл
3. Дашборд отображает данные в панели "Flint Insights"

**Формат `flint-insights.json`:**
- `title`: Заголовок отчёта
- `last_updated`: ISO timestamp
- `summary`: Краткая сводка (1-2 предложения)
- `key_points`: массив строк (3-5 пунктов)
- `risk_level`: "Low" | "Medium" | "High" | "Critical"
- `confidence`: 0.0 - 1.0

---

## 📡 Real-time Update

**Как работает обновление:**

1. `update_dashboard.py` запускается каждую минуту
2. Fetch'ит данные с API:
   - CoinGecko (crypto prices)
   - Alternative.me (Fear & Greed)
   - Open Exchange Rates (USD/RUB)
3. Обновляет `dashboard-data.json`
4. JavaScript в `mission-control.html` делает fetch файла каждые 60 секунд
5. UI обновляется автоматически

**Горячая клавиша:**
- Нажми `R` в браузере — принудительное обновление

---

## 🛠️ Настройка

### Изменить интервал обновления

В `mission-control.html`, найти строку:
```javascript
updateInterval = setInterval(loadData, 60000);
```
Заменить `60000` (60 сек) на нужное значение в миллисекундах.

### Добавить новые API

В `scripts/update_dashboard.py`:
1. Добавить функцию fetch'а (пример: `get_fear_greed()`)
2. Вызвать её в `update_dashboard()`
3. Сохранить в `new_data`
4. Обновить JSON структуру

### Изменить layout

В `<style>` секции `mission-control.html`:
```css
.main-content {
    grid-template-columns: 1fr 380px;  /* Изменить ширину правой колонки */
    grid-template-rows: 1fr 1fr;       /* Изменить высоту рядов */
}
```

---

## 🐛 Troubleshooting

**Дашборд не обновляется:**
- Проверь что `update_dashboard.py` запущен
- Проверь консоль браузера (F12) на ошибки
- Убедись что `dashboard-data.json` обновляется (посмотри timestamp)

**Flint Insights не отображается:**
- Проверь что файл `flint-insights.json` существует
- Убедись что JSON валидный
- Flint agent должен записывать данные в правильном формате

**Цены криптовалют не обновляются:**
- CoinGecko API может иметь rate limits
- Проверь интернет-соединение
- API бесплатное, но ~10-30 requests/minute макс

**Дашборд не влазит в экран:**
- Убедись что браузер не zoom'лён (Ctrl+0 / Cmd+0)
- Попробуй Full Screen (F11)

---

## 📸 Скриншот для Тони

1. Открой дашборд в Chrome
2. Нажми F11 (Full Screen)
3. Сделай скриншот (Cmd+Shift+4 на Mac)
4. Готово!

**Что будет видно:**
- Реальные цены крипты
- DeFi Health Factors с цветовой индикацией
- Геополитика: золото, нефть, USD/RUB, Iran Alert
- FOMC Countdown
- Flint Insights (если Flint записал данные)
- Status bar с последним обновлением

---

## 🔄 Следующие шаги

1. **Добавить графики:** Использовать Chart.js для sparklines
2. **WebSocket:** Заменить polling на real-time push updates
3. **Backend API:** Flask/FastAPI вместо JSON файла
4. **Auth:** Добавить простую авторизацию (если публичный URL)
5. **Mobile:** Адаптивный layout для телефонов

---

**Версия:** 2.0  
**Дата:** 2026-04-03  
**Автор:** Dev-Agent (Чип) 🛠️
