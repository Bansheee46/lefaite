# SOLUTION: От концепции к кинематографичному Web-опыту

> **Проект:** LE FAÎTE Architecture Case Study  
> **Дата:** 2026-04-30  
> **Автор:** bansheebbyy + OpenCode AI Agent

---

## Исходная задача

Создать максимально атмосферный цифровой продукт для вымышленного архитектурного бюро LE FAÎTE. Формат — кейс в портфолио.

Изначальная концепция: **React + Next.js + React Three Fiber** — чтобы показать «production-grade» стек.

---

## Этап 1: Попытка React + Next.js + R3F

### Что планировали
- Next.js 14 App Router (SSR, image optimization)
- React Three Fiber + Drei (declarative 3D)
- GSAP ScrollTrigger через React refs
- Lenis через хук
- Vercel deployment

### Что пошло не так

#### Проблема 1: SSR и WebGL
```
Next.js пытается рендерить Three.js на сервере:
  ReferenceError: window is not defined
  
Решение: dynamic imports with ssr: false
Потрачено: ~15 минут на оборачивание каждого 3D-компонента
```

#### Проблема 2: React lifecycle vs Animation loop
```
React rerender → GSAP убивает ScrollTrigger
React Strict Mode → double mount → двойной canvas
Lenis + React state → conflict между RAF и React scheduler
```

#### Проблема 3: Bundle size
```
Even with tree-shaking:
  three: ~600kb
  @react-three/fiber: ~100kb
  @react-three/drei: ~200kb
  gsap: ~100kb
Total > 1MB gzipped for a case study
```

**Вывод:** Для демо / кейса / портфолио — **сложность неоправдана**.

---

## Этап 2: Переосмысление

### Вопрос: зачем нам React?

| Аргумент "за" | Реальность для кейса |
|--------------|---------------------|
| "React выглядит профессиональнее" | Клиент смотрит на результат, а не на package.json |
| "SSR для SEO" | Архитектурное бюро не зависит от organic search |
| "Компонентная архитектура" | Можно показать через CSS-модули в одном HTML |
| "Image optimization" | Unsplash + lazy loading достаточно |

### Вопрос: что у нас уже работает?

**Оригинальный `index.html` (LE-FAÎTE source):**
- ✅ Three.js WebGL-сцена с instanced towers + bloom + lens shader
- ✅ GSAP ScrollTrigger + Lenis smooth scroll
- ✅ Preloader с shutter-эффектом
- ✅ Film grain, vignette, viewfinder, timecode
- ✅ Custom cursor с mix-blend-mode
- ✅ Tilt-карточки, skew-заголовки
- ✅ Responsive (mobile/desktop)
- ✅ Запускается за 10 секунд (`python3 -m http.server`)

**Вывод:** У нас уже есть продукт. Добавить SPA-роутинг, inquiry store и мобильную версию — проще, чем переписывать на React.

---

## Этап 3: Итоговое решение

### Архитектура

```
┌─────────────────────────────────────────────────────┐
│                  ПРЕЗЕНТАЦИЯ КЛИЕНТУ                │
│                                                      │
│  ┌──────────────────────────────────────────────┐   │
│  │  landing.html (презентационная страница)       │   │
│  │  • CSS-мокап iPhone / Android                  │   │
│  │  • iframe: app.html / app-android.html         │   │
│  │  • Скролл-сторителлинг фич                     │   │
│  │  • Метрики и storytelling                      │   │
│  └──────────────────────────────────────────────┘   │
│                                                      │
├─────────────────────────────────────────────────────┤
│                  РАБОЧИЙ ПРОДУКТ                     │
│                                                      │
│  ┌──────────────────────────────────────────────┐   │
│  │  index.html (SPA / PWA)                        │   │
│  │  • Three.js 3D Hero (towers, bloom, lens)      │   │
│  │  • GSAP анимации + ScrollTrigger               │   │
│  │  • Inquiry Store (vanilla JS)                  │   │
│  │  • 4 экрана (Home, Projects, Manifesto, Contact)│   │
│  │  • Service Worker (offline)                    │   │
│  │  • manifest.json (установка на экран)            │   │
│  └──────────────────────────────────────────────┘   │
│                                                      │
│  ┌──────────────────────────────────────────────┐   │
│  │  app.html (Mobile SPA)                         │   │
│  │  • Нижний таб-бар                              │   │
│  │  • Inquiry, портфолио, форма                  │   │
│  │  • Оптимизирован под iframe в мокапе           │   │
│  └──────────────────────────────────────────────┘   │
│                                                      │
├─────────────────────────────────────────────────────┤
│                  БУДУЩЕЕ (ЕСЛИ НУЖНО)                │
│                                                      │
│  ┌─────────────────┐  ┌──────────────────────────┐   │
│  │  Capacitor      │  │  Electron                │   │
│  │  (mobile app)   │  │  (desktop app)             │   │
│  │  • iOS/Android  │  │  • Win/Mac/Linux           │   │
│  │  • Push, Pay    │  │  • WebView + native        │   │
│  └─────────────────┘  └──────────────────────────┘   │
│                                                      │
└─────────────────────────────────────────────────────┘
```

### Почему это правильно

| Критерий | React + Next.js | Web (index.html) |
|----------|-------------|------------------|
| **Время запуска** | 1+ час настройки | 10 секунд |
| **Зависимости** | 100+ npm пакетов | 3 CDN (Three.js, GSAP, Lenis) |
| **Совместимость** | Node version lock-in | Любой браузер |
| **Демо клиенту** | Vercel deploy + QR | Ссылка в мессенджер |
| **Портфолио** | GitHub + CI/CD | GitHub Pages мгновенно |
| **3D** | R3F (ограничен) | WebGL (полный, ES modules) |
| **Postprocessing** | @react-three/postprocessing | EffectComposer напрямую |
| **Анимации** | GSAP через refs | GSAP напрямую, ScrollTrigger |

### Что потеряли (и почему это ок)

| Фича | Почему не критично |
|------|-------------------|
| SSR / SEO | Архитектурное бюро не продаёт через поиск |
| TypeScript | Для кейса — nice to have |
| Component library | Можно показать через CSS-модули |
| CI/CD | Для портфолио — не требуется |

---

## Технические уроки

### Урок 1: React — оверхед для демо
React оправдан, когда:
- Есть команда (2+ разработчика)
- Нужен SSR / SEO
- Есть backend с API
- Проект живой, не кейс

Для одноразового кейса — **Vanilla Web побеждает по всем параметрам**.

### Урок 2: WebGL === production 3D
Three.js в браузере:
- Работает на iPhone Safari (60fps)
- Работает на Android Chrome
- Не требует нативных модулей
- ES modules через importmap — чистый, современный код

### Урок 3: GSAP + Lenis === кинематографичный scroll
Lenis обеспечивает инерцию и smooth scroll. GSAP ScrollTrigger синхронизирует анимации с позицией скролла. Вместе они дают ощущение «монтажной склейки» при прокрутке — то, что делает сайт кинематографичным.

---

## Roadmap (приоритизированный)

| Приоритет | Задача | Технология | Время |
|-----------|--------|-----------|-------|
| **P0** | ✅ `index.html` SPA | Three.js + GSAP + Lenis | Готово |
| **P1** | ✅ `app.html` mobile | HTML + CSS + JS | Готово |
| **P1** | ✅ `landing.html` с мокапом | HTML + CSS + iframe | Готово |
| **P2** | ✅ PWA (manifest + SW) | Web App Manifest | Готово |
| **P3** | Backend (проекты, inquiry) | Supabase / Firebase | 4-8 часов |
| **P4** | Desktop приложение | Electron (wrapping index.html) | 2-3 часа |
| **P5** | Mobile приложение (если клиент попросит) | Capacitor (wrapping app.html) | 4-8 часов |

---

## Философия

> **«Лучший код — тот, который работает.»**

Мы потратили ~1 час на попытки заставить React + Next.js работать с Three.js и GSAP. За это время `index.html` уже был готов, атмосферен, и демонстрирует всё, что нужно для кейса.

**Не гонись за технологиями. Гонись за результатом.**

---

*Fin. Решение задокументировано. Код работает. Кейс готов к показу.*
