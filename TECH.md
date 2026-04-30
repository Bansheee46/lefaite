# TECHNOLOGY STACK: LE FAÎTE

> Кейс мобильной и веб-разработки от студии **Bansheebbyy**.
> LE FAÎTE — вымышленный бренд, используемый для демонстрации технических возможностей.

## Core

| Технология | Версия | Назначение |
|------------|--------|------------|
| HTML5 | — | Разметка, семантика |
| CSS3 | — | Стили, анимации, glassmorphism |
| Vanilla JavaScript | ES2020+ | Логика, SPA-роутинг, inquiry |
| Three.js | r150 (CDN module) | 3D-сцена, instanced towers, bloom |
| GSAP | 3.12.2 (CDN) | Анимации, ScrollTrigger, timelines |
| Lenis | 1.0.29 (CDN) | Smooth scroll, inertia |

## Why No Framework?

Проект — **дизайнерский кейс**, а не production SaaS. Цель: продемонстрировать максимальный контроль над:
- WebGL-контекстом (Three.js напрямую с ES modules)
- Производительностью анимаций (GSAP оптимизирует reflow/repaint)
- Каждым пикселем UI (vanilla CSS без оберток)
- Постобработкой (EffectComposer, Bloom, Lens Shader)

Для реального production на 100+ проектов использовал бы: **React + Next.js + React Three Fiber**.

---

## Dark Glass Implementation

Реализация glass-материала для тёмных интерфейсов через CSS:

| Слой | Техника | CSS |
|------|---------|-----|
| **Blur / Lensing** | `backdrop-filter` с saturate + brightness | `blur(24px) saturate(140%) brightness(1.1)` |
| **Highlight Overlay** | Градиент + `mix-blend-mode: overlay` | Псевдоэлемент `::before` |
| **Refraction** | Множественные radial-gradient | Псевдоэлемент `::after` с soft-light |
| **Dynamic Shadow** | Многослойные box-shadow | Тень + inset glow |
| **Touch Illumination** | Активный псевдоэлемент | `:active::before` с золотым градиентом |

**Ключевой инсайт:** В тёмных интерфейсах glassmorphism требует `brightness(1.1)` и более высокого `saturate()` для читаемости. Простой `blur()` теряется на чёрном фоне.

---

## Performance Budget

| Метрика | Целевое значение |
|---------|------------------|
| First Contentful Paint | < 1.5s |
| Largest Contentful Paint | < 2.5s |
| Time to Interactive | < 3.5s |
| Total Blocking Time | < 200ms |
| Cumulative Layout Shift | < 0.1 |

## Optimizations Applied

### Loading
- [x] Preloader с shutter-эффектом и прогрессивной загрузкой
- [x] WebGL compile + pre-render до показа контента
- [x] Images: `loading="lazy"` для off-screen

### Runtime
- [x] `will-change: transform` для анимированных элементов
- [x] `transform3d()` для GPU-acceleration
- [x] Debounced resize handler
- [x] RequestAnimationFrame для курсора и 3D (не setInterval)
- [x] InstancedMesh для архитектуры (2 draw calls вместо 300+)

### Mobile
- [x] `devicePixelRatio` capped at 1.5 (вместо 2)
- [x] Упрощенная 3D-сцена на мобильных (30 floors вместо 50)
- [x] Отключен кастомный курсор на touch-устройствах
- [x] `@media (hover: hover)` для hover-эффектов

### Bundle
- [x] Zero npm dependencies (все через CDN)
- [x] Single HTML file (для демонстрации)
- [ ] В production: tree-shaking, code-splitting

---

## Browser Support

| Браузер | Версия | WebGL | Notes |
|---------|--------|-------|-------|
| Chrome | 90+ | Full | Рекомендуется |
| Firefox | 88+ | Full | Рекомендуется |
| Safari | 14+ | Full | ES modules support |
| Edge | 90+ | Full | Рекомендуется |
| Mobile Safari | 14+ | Partial | Требует touch-action: none |

---

## Data Model

### Project
```typescript
interface Project {
    id: number;
    name: string;
    location: 'paris' | 'dubai' | 'monaco';
    description: string;
    price_range: string;
    image: string; // Unsplash URL
    badge?: string; // "Signature", "New"
    specs?: string; // "150m · 45 floors · 2027"
}
```

### Inquiry
```typescript
interface InquiryItem extends Project {
    added_at: string; // ISO date
}

interface Inquiry {
    items: InquiryItem[];
    message: string;
    customer: { name: string; email: string; phone?: string };
}
```

---

## CDN Resources

```html
<!-- Three.js (ES modules via importmap) -->
<script type="importmap">
  { "imports": {
    "three": "https://unpkg.com/three@0.150.1/build/three.module.js",
    "three/addons/": "https://unpkg.com/three@0.150.1/examples/jsm/"
  }}
</script>

<!-- GSAP -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>

<!-- Lenis -->
<script src="https://cdn.jsdelivr.net/gh/studio-freight/lenis@1.0.29/bundled/lenis.min.js"></script>

<!-- Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Italiana&family=Manrope:wght@200;300;400;600&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
```

---

## Future Stack (Production)

Если кейс развивать в реальный продукт:

| Слой | Технология |
|------|----------|
| Frontend | React 18 + TypeScript |
| Framework | Next.js 14 (App Router) |
| 3D | React Three Fiber + Drei |
| State | Zustand |
| Styling | Tailwind CSS + CSS Modules |
| API | tRPC или GraphQL |
| DB | PostgreSQL + Prisma |
| Auth | NextAuth.js |
| Deploy | Vercel |

---

## Capacitor (Mobile Wrapper)

Если понадобится нативное приложение:

| Платформа | Технология | Сложность |
|-----------|-----------|-----------|
| Desktop (Win/Mac/Linux) | Electron (wrapping index.html) | Низкая |
| Mobile (iOS/Android) | Capacitor (WebView + native plugins) | Средняя |
| PWA | Service Worker + Web App Manifest | Низкая |

**Преимущество:** Один код (`index.html` / `app.html`) — все платформы. Не нужен React Native.
