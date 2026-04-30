# LE FAÎTE — Case Study by Bansheebbyy Studio

> **Формат:** Digital Product Case Study  
> **Категория:** Luxury Architecture / Real Estate  
> **Платформа:** Web (SPA / PWA)  
> **Год:** 2026  
> **Студия:** Bansheebbyy — демонстрация мобильной и веб-разработки

---

## Что внутри

| Путь | Назначение |
|------|-----------|
| `README.md` | Инструкции по запуску. Кейс студии Bansheebbyy |
| `SOLUTION.md` | История решения: от концепции к финальному подходу |
| `CASE.md` | Полный разбор кейса: задача, исследование, концепция |
| `DESIGN.md` | Дизайн-система и UI-паттерны |
| `TECH.md` | Технический стек и performance budget |
| `ARCHITECTURE.md` | Архитектура приложения и data flow |
| `DESIGN_PRINCIPLES.md` | Принципы дизайна: от «ИИ-шного» к человеческому |
| `index.html` | **Главный продукт** — интерактивный веб-SPA (3D WebGL, GSAP, inquiry) |
| `landing.html` | Презентационная страница с мокапами iPhone / Android |
| `app.html` | **Мобильная версия** с нижним таб-баром, для iframe в мокапе |
| `app-android.html` | Android-вариант мобильного UI |
| `docs.html` | **Документация** — обёртка для чтения .md файлов в браузере (marked.js) |
| `projects.json` | API-like данные портфолио (загружаются динамически) |
| `manifest.json` | PWA манифест |
| `sw.js` | Service Worker для оффлайн-работы |
| `icon.svg` | Иконка приложения |

---

## Быстрый старт

Открой терминал в папке проекта:

```bash
cd /home/bansheebbyy/Projects/App-case-lefaite
python3 -m http.server 8000
```

**Презентация клиенту:** `http://localhost:8000/landing.html` — лендинг с мокапом телефона, внутри которого работает реальное приложение `app.html`  
**Десктоп / планшет:** `http://localhost:8000/index.html` — полноценный SPA с 3D WebGL-сценой  
**Мобильное:** `http://localhost:8000/app.html` — мобильная версия с нижним таб-баром и inquiry-формой  
**Документация:** `http://localhost:8000/docs.html` — чтение всех .md файлов прямо в браузере

> `landing.html` содержит iframe с `app.html` и `app-android.html` — мокап выглядит и работает как настоящее приложение: табы, inquiry, просмотр проектов.  
> `index.html` — десктопная версия с Three.js, GSAP, glassmorphism-панелями и PWA (manifest + Service Worker).

---

## Архитектура решения

```
Сейчас:                      Будущее (если нужен нативный бинарник):
┌─────────────┐              ┌─────────────┐
│   Browser   │              │  Capacitor  │
│  (Chrome)   │              │   Shell     │
└──────┬──────┘              └──────┬──────┘
       │                            │
┌──────▼──────┐              ┌──────▼──────┐
│  index.html │    ───►      │  index.html │
│  (SPA/PWA)  │              │  (wrapped)  │
└─────────────┘              └─────────────┘
```

| Этап | Технология | Статус |
|------|-----------|--------|
| **SPA (Desktop)** | `index.html` (Three.js + GSAP) | ✅ Готово |
| **Mobile App** | `app.html` (нижний таб-бар, inquiry, адаптивный UI) | ✅ Готово |
| **Landing** | `landing.html` (мокапы, iframe `app.html`/`app-android.html`) | ✅ Готово |
| **PWA** | `manifest.json` + `sw.js` | ✅ Готово |
| **API-данные** | `projects.json` (динамическая загрузка портфолио) | ✅ Готово |
| **Mobile wrapper** | Capacitor (wrapping `app.html`) | ⏳ Roadmap |
| **Backend** | Supabase / Firebase (inquiry, проекты, auth) | ⏳ Roadmap |

---

*Fin. Подробности эволюции решения — в `SOLUTION.md`.*
