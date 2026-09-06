# Whereby Connector — Preparation & Architecture

**Service**: Whereby  
**Target API**: Whereby Embedded REST API v1  
**Base URL**: `https://api.whereby.dev/v1`  
**Auth Mechanism**: API Key (Bearer token in Authorization header)  
**Scope**: Video conferencing, communication channels, call management and collaboration telemetry.

---

## 1. Executive Summary & Market Position
Whereby является одним из ключевых мировых решений в категории видеоконференций, онлайн-встреч и корпоративной связи.
Коннектор Imperal Cloud реализует безопасную интеграцию:
- Безопасное подключение через токен или OAuth-профиль с шифрованием в `ctx.secrets`;
- Полнофункциональное управление сессиями, комнатами или сообщениями;
- Value-add аудит доступности сервиса и учетных данных.

---

## 2. API Quirks & Архитектурные требования
1. **Точная типизация**: Строгие Pydantic-схемы для всех входных и выходных данных.
2. **Безопасная обработка токенов**: Секреты маскируются в логах и UI (`_mask()`).
3. **Обработка rate limits**: Поддержка корректного ответа при HTTP 429 / 401.
