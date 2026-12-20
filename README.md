# LE FAÎTE — Cinematic Architecture Case Study

**Luxury-платформа для архитектурного бюро: тёмный изумруд, золото, WebGL-сцена и мобильное приложение в одном кейсе.**

[![Live Demo](https://img.shields.io/badge/Открыть_кейс-bansheee46.github.io%2Flefaite-0F2A24?style=for-the-badge&logo=githubpages&logoColor=white)](https://bansheee46.github.io/lefaite/)
[![SPA](https://img.shields.io/badge/SPA-desk.html-102C26?style=flat-square)](https://bansheee46.github.io/lefaite/desk.html)
[![Mobile](https://img.shields.io/badge/Mobile-app.html-D4AF37?style=flat-square)](https://bansheee46.github.io/lefaite/app.html)
[![PWA](https://img.shields.io/badge/PWA-ready-5A67D8?style=flat-square&logo=pwa&logoColor=white)](#)
[![Three.js](https://img.shields.io/badge/Three.js_r150-GSAP_·_Lenis-000000?style=flat-square&logo=threedotjs&logoColor=white)](#)

<img src="docs/preview.jpg" alt="LE FAÎTE — лендинг кейса Cinematic Architecture" width="100%" />

> **Студия:** Bansheebbyy — мобильная и веб-разработка  
> **Формат:** Digital Product Case Study  
> **Категория:** Luxury Architecture / Real Estate  
> **Платформа:** Web (SPA / PWA)  
> **Год:** 2026

---

## О проекте

**LE FAÎTE** — концепт цифровой платформы для архитектурного бюро, работающего с премиальной недвижимостью. Проект показывает, как один HTML-файл может стать полноценной кинематографичной сценой: Three.js r150 через importmap, GSAP для хореографии, Lenis для плавного скролла, шейдерная линза, реагирующая на скорость прокрутки, и bloom-свечение.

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

## Разделы сайта

- **Hero** — кинематографичный первый экран с WebGL-сценой и золотой типографикой.
- **Возможности опыта** — преимущества платформы и подача материалов.
- **Проекты** — карточки объектов («Twin Monolith», «The Void Mansion» и др.) с ценами и статусами.
- **Процесс** — этапы работы и метрики (1 HTML-файл, 60 FPS, 0 зависимостей в рантайме кроме CDN).
- **Inquiry** — форма запроса с валидацией и красивыми состояниями.

## Что внутри

| Путь | Назначение |
|------|-----------|
| `index.html` | **Презентационный кейс** (по умолчанию) — лендинг с мокапами iPhone / Android и описанием проекта |
| `desk.html` | **Главный продукт** — интерактивный SPA с 3D WebGL-сценой, GSAP и inquiry |
| `app.html`, `app-android.html` | Мобильная версия с нижним таб-баром для iframe в мокапе |
| `docs.html` | Документация кейса в браузере (marked.js) |
| `projects.json` | Данные портфолио, загружаются динамически |
| `manifest.json`, `sw.js` | PWA-манифест и Service Worker |
| `CASE.md`, `SOLUTION.md`, `DESIGN.md`, `TECH.md`, `ARCHITECTURE.md`, `DESIGN_PRINCIPLES.md` | Полная документация кейса |

## Быстрый старт

```bash
git clone https://github.com/Bansheee46/lefaite.git
cd lefaite
python3 -m http.server 8000
```

| Что открыть | Адрес |
|-------------|-------|
| Презентация кейса | `http://localhost:8000/` (`index.html`) |
| Десктопная SPA-версия | `http://localhost:8000/desk.html` |
| Мобильная версия | `http://localhost:8000/app.html` |
| Документация | `http://localhost:8000/docs.html` |

## Архитектура решения

```
Сейчас:                      Будущее (если нужен нативный бинарник):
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
| **Backend** | Supabase / Firebase (inquiry, проекты, auth) | ⏳ Roadmap |

## Документация кейса

- [CASE.md](CASE.md) — задача, исследование, концепция
- [SOLUTION.md](SOLUTION.md) — история решения
- [DESIGN.md](DESIGN.md) — дизайн-система и UI-паттерны
- [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md) — принципы дизайна
- [TECH.md](TECH.md) — стек и performance budget
- [ARCHITECTURE.md](ARCHITECTURE.md) — архитектура и data flow

## О студии Bansheebbyy

Кейс создан студией **Bansheebbyy**: мобильная и веб-разработка, 3D и интерактив (Three.js, WebGL, GSAP), UI/UX дизайн и прототипирование, адаптивные интерфейсы и дизайн-системы.

---

*Fin. Подробности эволюции решения — в [SOLUTION.md](SOLUTION.md).*
