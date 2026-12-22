# Схема сервиса с AI-интеграцией

```mermaid
flowchart LR
    %% ==================== СТИЛИ ====================
    classDef user fill:#0f172a,stroke:#94a3b8,stroke-width:2px,color:#f8fafc
    classDef core fill:#111827,stroke:#cbd5e1,stroke-width:1.5px,color:#f1f5f9
    classDef ai fill:#1e1b4b,stroke:#818cf8,stroke-width:2px,color:#e0e7ff
    classDef db fill:#1c1917,stroke:#f59e0b,stroke-width:1.5px,color:#fef3c7
    classDef ext fill:#172554,stroke:#38bdf8,stroke-width:1.5px,color:#e0f2fe
    classDef threat fill:#3b0d11,stroke:#ef4444,stroke-width:2px,stroke-dasharray: 6 4,color:#fecaca
    classDef zone fill:#090d16,stroke:#334155,stroke-width:1px,stroke-dasharray: 3 3,color:#94a3b8

    subgraph TOP["⚠️ Фреймворк: STRIDE + OWASP LLM Top-10 + 152-ФЗ («Перекладывание ИИ-шных рисков»)"]
        direction LR
        T1["Prompt Injection / Jailbreak<br/>(системный промпт поехал)"]:::threat
        T2["Галлюцинация LLM-as-a-Judge<br/>(гневный вердикт не по делу)"]:::threat
        T3["Утечка ПДн (152-ФЗ)<br/>(логины/паспорта в LLM API)"]:::threat
        T4["Data Poisoning / RAG-инъекции<br/>(отравление базы знаний)"]:::threat
        T5["Excessive Agency<br/>(ИИ дёргает опасные тулзы)"]:::threat
    end

    subgraph Z_CLIENT["Клиентская зона (недоверенная)"]
        User["Пользователь<br/>(логин, пароль,<br/>комменты, промпт)"]:::user
        Front["Web-портал / Mini-App<br/>(UI + AI-чат)"]:::core
        BadPrompt["🦠 Вредоносный промпт /<br/>XSS / Подмена запроса"]:::threat
    end

    subgraph Z_EDGE["Периметр / Защита"]
        WAF["WAF + API Gateway<br/>TLS, rate-limit, проверка JWT"]:::core
        T_DDoS["🔥 УГРОЗА: DDoS / Взлом API /<br/>Credential Stuffing"]:::threat
    end

    subgraph Z_BACKEND["Бэкенд (доверенная зона)"]
        Auth["Auth-сервис<br/>OIDC, JWT, MFA"]:::core
        Backend["API Backend<br/>(CRUD, бизнес-логика,<br/>передача данных по ручкам)"]:::core
        Orch["AI-Оркестратор / Chat Proxy<br/>(сборка промпта, tools,<br/>guardrails, память)"]:::ai
        Mod["Модерация (Human)<br/>«написать гневный вердикт»,<br/>корректировки, баны"]:::core
        AI_Mod["AI Модерация /<br/>LLM-as-a-Judge<br/>(автовердикты да/нет)"]:::ai
        AI_Rec["AI Рекомендации<br/>(лента, триггеры)"]:::ai
        Worker["Воркер / Очередь<br/>индексация RAG, события"]:::core
    end

    subgraph Z_DATA["Хранилища данных"]
        DB[("БД (Postgres)<br/>ПДн, посты, баны,<br/>статусы (152-ФЗ)")]:::db
        VectorDB[("Векторная БД (RAG)<br/>эмбеддинги доков<br/>и комментариев")]:::db
        Redis[("Redis / Кэш<br/>сессии, refresh-токены,<br/>рекомендации")]:::db
        MQ[["RabbitMQ / Kafka<br/>события, логи,<br/>очередь модерации"]]:::core
    end

    subgraph Z_EXT["Внешние сервисы (риск утечки!)"]
        LLM["LLM API<br/>(внешний провайдер /<br/>GigaChat / OpenAI)"]:::ext
        Notif["Email / SMS / Push шлюз"]:::ext
    end

    subgraph Z_THREATS["Векторы атак и приколы ИБ"]
        Th_Client["УГРОЗА: Prompt Injection /<br/>кража JWT из localStorage"]:::threat
        Th_PII["УГРОЗА 152-ФЗ: Слив ПДн<br/>(промпт с ФИО/телефоном уходит<br/>во внешнюю LLM API)"]:::threat
        Th_RAG["УГРОЗА RAG: Cross-tenant утечка<br/>(ИИ достал чужой документ<br/>без фильтра по user_id)"]:::threat
        Th_Judge["УГРОЗА LLM-as-a-Judge:<br/>Галлюцинация / обход бана<br/>(промпт-инъекция в комменте<br/>ломает вердикт судьи)"]:::threat
        Th_Agency["УГРОЗА Агенту: Tool Abuse<br/>(ИИ по промпту вызывает<br/>бан/удаление/рассылку)"]:::threat
        Th_SQL["УГРОЗА: SQLi / IDOR в админке /<br/>утечка всей БД"]:::threat
        Th_Poison["УГРОЗА: Data Poisoning<br/>(отравление RAG через<br/>воркер/комменты)"]:::threat
    end

    User -->|"логин, пароль, коммент, промпт"| Front
    Front -->|"HTTPS / JSON"| WAF
    WAF -->|"JWT + запрос"| Auth
    WAF -->|"API-запрос"| Backend
    Auth <-->|"сессии / токены"| Redis

    Backend -->|"задача / статус"| Orch
    Orch <-->|"ответ LLM / стриминг"| Front
    Backend <-->|"данные юзеров, комменты"| DB
    Backend -->|"рекомендации да/нет"| AI_Rec
    AI_Rec <-->|"фичи / данные"| DB
    Backend <-->|"на модерацию / вердикты"| Mod
    Backend <-->|"автопроверка контента"| AI_Mod
    Mod -->|"админка? / баны"| DB
    Orch <-->|"поиск контекста"| VectorDB
    Orch -->|"сборка промпта + tools"| LLM
    Backend -->|"события"| MQ
    MQ -->|"индексация / логи"| Worker
    Worker -->|"эмбеддинги"| VectorDB
    Backend -->|"уведомления"| Notif
    Notif -->|"email / push"| User

    BadPrompt -.->|"искажает ввод / Jailbreak"| Front
    User -.->|"вредоносный промпт"| Th_Client
    Th_Client -.-> Front
    T_DDoS -.->|"атакует API / WAF"| WAF
    Front -.->|"SQLi / перебор IDOR"| Backend
    Th_SQL -.-> Backend
    Th_SQL -.-> DB
    Orch -.->|"передача данных по ручкам!<br/>(ПДн без маскирования)"| LLM
    Th_PII -.->|"слив 152-ФЗ в логи и внешку"| LLM
    Th_PII -.-> DB
    Backend -.->|"Prompt Injection в коммент"| AI_Mod
    Th_Judge -.->|"обход правил / гневный вердикт<br/>на невиновного"| AI_Mod
    Th_Judge -.-> Mod
    Th_RAG -.->|"нет фильтра по user_id"| VectorDB
    VectorDB -.->|"чужие ПДн в ответе ИИ"| Orch
    Th_Poison -.->|"отравленные доки"| Worker
    Worker -.->|"Data Poisoning"| VectorDB
    Th_Agency -.->|"вызов опасных tool-calls"| Orch
    Orch -.->|"неавторизованный бан /<br/>удаление данных"| Backend

    class TOP,Z_CLIENT,Z_EDGE,Z_BACKEND,Z_DATA,Z_EXT,Z_THREATS zone
```