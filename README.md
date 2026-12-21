# LE FAÎTE — Cinematic Architecture

**Платформа для архитектурного бюро: тёмный изумруд, золото, WebGL-сцена на Three.js, мобильный UI, PWA и документация кейса в одном репозитории.**

[![Live Demo](https://img.shields.io/badge/Открыть_кейс-bansheee46.github.io%2Flefaite-0F2A24?style=for-the-badge&logo=githubpages&logoColor=white)](https://bansheee46.github.io/lefaite/)
[![SPA](https://img.shields.io/badge/SPA-desk.html-102C26?style=flat-square)](https://bansheee46.github.io/lefaite/desk.html)
[![Mobile](https://img.shields.io/badge/Mobile-app.html-D4AF37?style=flat-square)](https://bansheee46.github.io/lefaite/app.html)
[![PWA](https://img.shields.io/badge/PWA-ready-5A67D8?style=flat-square&logo=pwa&logoColor=white)](#)
[![Three.js](https://img.shields.io/badge/Three.js_r150-GSAP_·_Lenis-000000?style=flat-square&logo=threedotjs&logoColor=white)](#)

<img src="docs/preview.jpg" alt="LE FAÎTE — лендинг кейса Cinematic Architecture" width="100%" />

> **Студия:** Bansheebbyy — мобильная и веб-разработка  
> **Формат:** Digital Product Case Study  
> **Категория:** Luxury Architecture / Real Estate  
> **Платформа:** Web (SPA / PWA) и мобильный UI  
> **Год:** 2026

---

## О проекте

**LE FAÎTE** — концепт цифровой платформы для архитектурного бюро, работающего с премиальной недвижимостью. Кинематографичный первый экран, тёмная изумрудная палитра с золотом и WebGL-сцена задают ощущение закрытого клуба, а дальше раскрываются проекты бюро, этапы работы и форма запроса.

<table>
<tr>
<td width="50%"><img src="docs/preview-mockups.jpg" alt="Мокапы iOS и Android" /></td>
<td width="22%"><img src="docs/preview-mobile.jpg" alt="Мобильная версия LE FAÎTE" /></td>
</tr>
<tr>
<td align="center"><sub><b>index.html</b> — презентация с мокапами iPhone / Android</sub></td>
<td align="center"><sub><b>app.html</b> — мобильный UI с inquiry-формой</sub></td>
</tr>
</table>

### Разделы сайта

- **Hero** — кинематографичный первый экран с WebGL-сценой и золотой типографикой.
- **Возможности опыта** — преимущества платформы и подача материалов.
- **Проекты** — карточки объектов («Twin Monolith», «The Void Mansion» и др.) с ценами и статусами.
- **Процесс** — этапы работы и метрики: один HTML-файл, 60 FPS, zero-runtime dependencies кроме CDN.
- **Inquiry** — форма запроса с валидацией и аккуратными состояниями.

### Технологии

| Слой | Технологии |
|------|------------|
| 3D | Three.js r150, кастомные шейдеры, шейдерная линза, bloom |
| Анимации | GSAP, Lenis smooth scroll |
| Интерфейс | HTML5, CSS3, Vanilla JS |
| PWA | `manifest.json`, `sw.js` |
| Данные | `projects.json`, динамическая загрузка |

## Демо

| Раздел | Ссылка |
|--------|--------|
| Презентация кейса | [bansheee46.github.io/lefaite/](https://bansheee46.github.io/lefaite/) |
| Десктопная SPA-версия | [.../desk.html](https://bansheee46.github.io/lefaite/desk.html) |
| Мобильная версия | [.../app.html](https://bansheee46.github.io/lefaite/app.html) |
| Документация | [.../docs.html](https://bansheee46.github.io/lefaite/docs.html) |

## Что внутри

| Путь | Назначение |
|------|-----------|
| `index.html` | Презентационный кейс с мокапами iPhone / Android |
| `desk.html` | Интерактивный SPA с 3D WebGL-сценой, GSAP и inquiry |
| `app.html`, `app-android.html` | Мобильная версия с нижним таб-баром |
| `docs.html` | Документация кейса в браузере (marked.js) |
| `projects.json` | Данные портфолио, загружаются динамически |
| `manifest.json`, `sw.js` | PWA-манифест и Service Worker |
| `CASE.md`, `SOLUTION.md`, `DESIGN.md`, `TECH.md`, `ARCHITECTURE.md`, `DESIGN_PRINCIPLES.md` | Документация кейса |

## Архитектура решения

```
Сейчас:                      Нативное приложение (план):
┌─────────────┐              ┌─────────────┐
│   Browser   │              │  Capacitor  │
│  (Chrome)   │              │   Shell     │
└──────┬──────┘              └──────┬──────┘
       │                            │
┌──────▼──────┐              ┌──────▼──────┐
│  desk.html  │    ───►      │  desk.html  │
│  (SPA/PWA)  │              │  (wrapped)  │
└─────────────┘              └─────────────┘
```

| Этап | Технология | Статус |
|------|-----------|--------|
| **Landing** | `index.html` (мокапы, iframe `app.html` / `app-android.html`) | ✅ Готово |
| **SPA (Desktop)** | `desk.html` (Three.js + GSAP) | ✅ Готово |
| **Mobile App** | `app.html` (нижний таб-бар, inquiry, адаптивный UI) | ✅ Готово |
| **PWA** | `manifest.json` + `sw.js` | ✅ Готово |
| **API-данные** | `projects.json` | ✅ Готово |
| **Mobile wrapper** | Capacitor | ⏳ Roadmap |
| **Backend** | Supabase / Firebase (inquiry, проекты, авторизация) | ⏳ Roadmap |

## Документация кейса

- [CASE.md](CASE.md) — задача, исследование, концепция
- [SOLUTION.md](SOLUTION.md) — история решения
- [DESIGN.md](DESIGN.md) — дизайн-система и UI-паттерны
- [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md) — принципы дизайна
- [TECH.md](TECH.md) — стек и performance budget
- [ARCHITECTURE.md](ARCHITECTURE.md) — архитектура и data flow

## WebGL-версия

**[LE-FA-TE](https://github.com/Bansheee46/LE-FA-TE)** — самостоятельный одностраничный сайт с ночным мегаполисом, шейдерной линзой и HUD-хроникой.

---

**Автор:** [Bansheebbyy](https://bansheee46.github.io/Bansheebbyy/) — digital-студия уютных интерфейсов · 2026  
[GitHub](https://github.com/Bansheee46) · [Все проекты](https://github.com/Bansheee46?tab=repositories)
