# Схема Opal Workflow: VPN Watchdog

**Цель:** Перенести задачу мониторинга VPN из OpenClaw cron в Google Opal

---

## Текущее состояние (OpenClaw)

**Job ID:** `01c963ca-94f5-46bb-84ef-f5b36ea36cec`  
**Имя:** `vpn-watchdog`  
**Крон:** Каждые 3 часа (`10800000 ms`)  
**Зона:** Europe/Moscow  

**Текущий промпт для агента:**
```
Проверь AdGuard VPN:
1. Выполни: pgrep -x 'AdGuard VPN'
2. Если пустой вывод — VPN выключен. Выполни: open -a 'AdGuard VPN' && sleep 5 && pgrep -x 'AdGuard VPN'
3. Если перезапустил — отправь в Telegram через curl
4. Если работает — ответь HEARTBEAT_OK
```

---

## Схема Workflow в Opal

### Визуальная структура

```
┌─────────────────────┐
│  TRIGGER           │
│  Schedule          │
│  Every 3 hours     │
│  (0 */3 * * *)     │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  ACTION 1          │
│  Check VPN Status  │
│  Command:          │
│  pgrep -x          │
│  'AdGuard VPN'     │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  CONDITIONAL       │
│  Is output empty?  │
└──────┬──────┬──────┘
       │      │
  YES  │      │  NO
       │      │
       ▼      ▼
  ┌────────┐ ┌────────────┐
  │ ACTION │ │ ACTION     │
  │ 2-5    │ │ 6 (Log)    │
  └────────┘ └────────────┘
```

---

## Детальное описание шагов

### 1. TRIGGER: Schedule
- **Тип:** Cron / Interval
- **Настройка:** 
  - Mode: "Every X hours"
  - Interval: 3 hours
  - Timezone: Europe/Moscow
  - Cron expression: `0 */3 * * *`
- **Описание:** Запускает workflow каждые 3 часа

---

### 2. ACTION 1: Check VPN Status
- **Тип:** Execute Command (Mac Terminal)
- **Настройка:**
  ```bash
  pgrep -x 'AdGuard VPN'
  ```
- **Output:** Process ID (число) или empty
- **Переменная:** Сохранить как `vpn_pid`
- **Description:** "Проверка работает ли AdGuard VPN"

---

### 3. CONDITIONAL: VPN Running?
- **Тип:** If/Else Branch
- **Условие:**
  ```
  IF vpn_pid is empty OR vpn_pid == ""
  ```
- **True (YES):** Переход к ACTION 2 (VPN не работает)
- **False (NO):** Переход к ACTION 6 (VPN работает)

---

### BRANCH: VPN НЕ работает (YES)

#### 4. ACTION 2: Restart VPN
- **Тип:** Execute Command
- **Настройка:**
  ```bash
  open -a 'AdGuard VPN'
  ```
- **Wait:** 5 seconds (добавить Action: Wait/Delay 5000ms)
- **Description:** "Запуск AdGuard VPN"

#### 5. ACTION 3: Verify Restart
- **Тип:** Execute Command
- **Настройка:**
  ```bash
  pgrep -x 'AdGuard VPN'
  ```
- **Output:** Сохранить как `vpn_new_pid`
- **Description:** "Проверка что VPN запустился"

#### 6. CONDITIONAL 2: Restart Successful?
- **Условие:**
  ```
  IF vpn_new_pid is NOT empty
  ```
- **True:** Переход к ACTION 4 (отправить success алерт)
- **False:** Переход к ACTION 5 (отправить failure алерт)

#### 7. ACTION 4: Send Success Alert
- **Тип:** HTTP Request (POST)
- **URL:**
  ```
  https://api.telegram.org/bot8740254202:AAF6aynSq6s2wQAsiq5zi9iwQ0QbSunGEfE/sendMessage
  ```
- **Method:** POST
- **Headers:**
  ```json
  {
    "Content-Type": "application/json"
  }
  ```
- **Body:**
  ```json
  {
    "chat_id": "-1003761395148",
    "text": "✅ AdGuard VPN был выключен, перезапустил автоматически",
    "message_thread_id": 1799
  }
  ```
- **Description:** "Алерт в Telegram об успешном перезапуске"

#### 8. ACTION 5: Send Failure Alert
- **Тип:** HTTP Request (POST)
- **URL:** тот же Telegram Bot API
- **Body:**
  ```json
  {
    "chat_id": "-1003761395148",
    "text": "🔴 ERROR: Не удалось перезапустить AdGuard VPN. Проверь вручную.",
    "message_thread_id": 1799
  }
  ```
- **Description:** "Алерт в Telegram о неудачном перезапуске"

---

### BRANCH: VPN работает (NO)

#### 9. ACTION 6: Log to Google Sheets
- **Тип:** Google Sheets - Append Row
- **Spreadsheet:** "VPN Status Log" (создать или выбрать существующий)
- **Sheet:** Sheet1
- **Row Data:**
  ```
  Column A: =NOW() (timestamp)
  Column B: "OK" (status)
  Column C: vpn_pid (PID процесса)
  Column D: "Europe/Moscow" (timezone)
  ```
- **Description:** "Лог успешной проверки в Google Sheets"

---

## Полный визуальный workflow

```
[Schedule: Every 3h]
        │
        ▼
[Command: pgrep -x 'AdGuard VPN']
        │
        ▼
[Check: Output empty?]
    ┌───┴────┐
   YES       NO
    │         │
    ▼         ▼
[Command:    [Sheets: Log OK]
 open -a        │
 'AdGuard VPN'] │
    │           │
[Wait: 5s]      │
    │           │
    ▼           │
[Command:       │
 pgrep -x       │
 'AdGuard VPN'] │
    │           │
    ▼           │
[Check:         │
 Output empty?] │
   ┌──┴──┐     │
  YES    NO    │
   │      │    │
   ▼      ▼    │
[TG:    [TG:   │
Error] Success]│
   │      │    │
   └──┬───┘    │
      │        │
      ▼        ▼
   [End]    [End]
```

---

## Настройка в Google Opal

### Шаг 1: Создать новый workflow

1. Перейди в https://opal.google/
2. Нажми **"Create Workflow"**
3. Опиши: "VPN мониторинг каждые 3 часа с алертами в Telegram"
4. Opal сгенерирует базовую схему

### Шаг 2: Добавить Trigger

1. Нажми **"Add Trigger"**
2. Выбери **"Schedule"**
3. Настрой:
   - Recurrence: **"Every 3 hours"**
   - Start time: Сейчас (или конкретное время)
   - Timezone: **Europe/Moscow**
4. Сохрани

### Шаг 3: Добавить Action - Проверка VPN

1. Нажми **"Add Action"**
2. Выбери **"Run Command"** (или "Execute Shell")
3. Введи команду:
   ```bash
   pgrep -x 'AdGuard VPN'
   ```
4. Назови выходную переменную: `vpn_pid`
5. Сохрани

### Шаг 4: Добавить Conditional

1. Нажми **"Add Step"** → **"Conditional"**
2. Условие:
   ```
   vpn_pid == "" OR vpn_pid == null
   ```
3. Label: "VPN is NOT running"
4. Сохрани

### Шаг 5: Настроить YES branch (VPN выключен)

#### 5a. Restart VPN
1. В YES branch добавь **"Run Command"**
2. Команда:
   ```bash
   open -a 'AdGuard VPN'
   ```
3. После этой команды добавь **"Wait"** → 5 seconds

#### 5b. Verify restart
1. Добавь ещё один **"Run Command"**
2. Команда:
   ```bash
   pgrep -x 'AdGuard VPN'
   ```
3. Переменная: `vpn_new_pid`

#### 5c. Check if restart succeeded
1. Добавь **"Conditional"**
2. Условие:
   ```
   vpn_new_pid != "" AND vpn_new_pid != null
   ```

#### 5d. Send Telegram alert (Success)
1. В YES branch добавь **"HTTP Request"**
2. Method: POST
3. URL: `https://api.telegram.org/bot8740254202:AAF6aynSq6s2wQAsiq5zi9iwQ0QbSunGEfE/sendMessage`
4. Headers: `Content-Type: application/json`
5. Body:
   ```json
   {
     "chat_id": "-1003761395148",
     "message_thread_id": 1799,
     "text": "✅ AdGuard VPN был выключен, перезапустил автоматически"
   }
   ```

### Шаг 6: Настроить NO branch (VPN работает)

1. В NO branch добавь **"Google Sheets"**
2. Action: **"Append Row"**
3. Выбери spreadsheet: "VPN Status Log" (или создай новый)
4. Row values:
   ```
   A1: {{NOW()}}
   B1: "OK"
   C1: {{vpn_pid}}
   D1: "Europe/Moscow"
   ```

### Шаг 7: Тестирование

1. Нажми **"Test Workflow"**
2. Opal запустит workflow немедленно (without waiting for schedule)
3. Проверь:
   - Output команд корректный
   - Conditional работает правильно
   - Telegram сообщение приходит (если VPN был выключен)
   - Лог в Sheets добавляется (если VPN работал)

### Шаг 8: Активация

1. Нажми **"Enable"** или **"Activate"**
2. Workflow будет выполняться каждые 3 часа автоматически
3. Проверь логи выполнения в Opal dashboard

### Шаг 9: Отключить старый cron (опционально)

Если Opal workflow работает стабильно 1-2 недели:

```bash
openclaw cron remove vpn-watchdog
```

Или отключить (без удаления):

```bash
openclaw cron update 01c963ca-94f5-46bb-84ef-f5b36ea36cec --patch '{"enabled": false}'
```

---

## Troubleshooting

### Проблема: Opal не может выполнить команды на Mac

**Решение:**
- Opal работает в облаке Google, не на твоём Mac Mini
- Для локальных команд нужен VPN или туннель
- **Вариант A:** Использовать Google Cloud Function для SSH на Mac
- **Вариант B:** Оставить VPN watchdog в OpenClaw (локальный), перенести в Opal только задачи с API

### Проблема: Доступ к Opal закрыт в РФ

**Решение:**
- Подключи VPN с US endpoint перед входом на opal.google
- Или используй Google аккаунт с US billing country

### Проблема: Telegram Bot API не работает из Opal

**Решение:**
- Убедись что webhook не конфликтует с OpenClaw
- Opal использует HTTP requests — никаких ограничений
- Проверь токен бота и chat_id

### Проблема: Google Sheets integration не подключается

**Решение:**
- Авторизуй Opal с доступом к Google Sheets
- Создай spreadsheet заранее
- Дай название "VPN Status Log"
- Проверь что Opal имеет permission на редактирование

---

## Альтернатива: Полностью в Opal без локальных команд

Если Opal не может выполнять команды на Mac, создай альтернативный workflow:

```
[Schedule: Every 3h]
    │
    ▼
[HTTP Request: GET http://127.0.0.1:18789/health]
    │
    ▼
[Check: gateway.status == "ok"]
    │
    ▼
[IF: Error]
    │
    ▼
[Telegram Alert: Gateway Down]
```

Это проверяет OpenClaw Gateway API вместо локального VPN процесса.

---

## Сравнение с OpenClaw cron

| Критерий | OpenClaw | Opal |
|----------|----------|------|
| **Локальные команды** | ✅ Да (exec) | ❌ Нет (cloud) |
| **Telegram интеграция** | Через curl | Встроенный HTTP |
| **Логирование** | В сессии | Google Sheets |
| **Отладка** | История сессии | Opal dashboard |
| **Uptime зависимость** | Mac Mini должен работать | Google Cloud (99.9%) |
| **AI помощь** | Через agent prompt | Нативная Gemini |
| **Стоимость** | Бесплатно | Бесплатно (эксперимент) |

---

**Рекомендация:** Для задач с локальными командами (VPN, gateway health) оставить в OpenClaw. В Opal перенести задачи которые работают с внешними API (например, отправка ежедневных отчётов, интеграция с Google Workspace).

🛠️ *Готово!*
