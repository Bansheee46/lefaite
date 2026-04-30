# ARCHITECTURE: LE FAÎTE

> Архитектурный разбор демонстрационного кейса студии **Bansheebbyy**. LE FAÎTE — вымышленный бренд, созданный для демонстрации мобильной и веб-разработки.

## Overview

SPA-приложение с единой точкой входа (`index.html`). Архитектура модульная внутри одного файла — функциональные блоки логически разделены комментариями.

В production это разбилось бы на отдельные файлы (см. раздел «Разбиение»).

---

## Module Structure

```
index.html
├── <head>
│   ├── Meta & SEO
│   ├── Fonts (Google Fonts)
│   ├── CSS Design System
│   └── External Scripts (Three.js, GSAP)
│
├── <body>
│   ├── Layer 1: Background
│   │   ├── 3D WebGL Canvas
│   │   ├── Film Grain Overlay
│   │   └── Vignette + Viewfinder
│   │
│   ├── Layer 2: UI Shell
│   │   ├── Custom Cursor (mix-blend-mode)
│   │   ├── Preloader (Shutter)
│   │   ├── Timecode
│   │   └── Navigation
│   │
│   ├── Layer 3: Pages (SPA Router)
│   │   ├── Hero Page (Main)
│   │   ├── Projects Page (Portfolio)
│   │   ├── Manifesto Page (Philosophy)
│   │   └── Contact Page
│   │
│   ├── Layer 4: Overlays
│   │   └── Inquiry Panel (Slide-out)
│   │
│   └── Layer 5: Toast Notifications
│
└── <script>
    ├── Module 1: 3D Scene (Three.js)
    │   ├── Scene, Camera, Renderer
    │   ├── EffectComposer (Bloom, Lens)
    │   ├── Instanced Architecture (Towers)
    │   ├── Particle System
    │   └── Lighting (Spot, Cyan)
    │
    ├── Module 2: Animations (GSAP)
    │   ├── Page Transitions
    │   ├── ScrollTrigger Reveals
    │   ├── Hero Entrance Timeline
    │   └── Inquiry Animations
    │
    ├── Module 3: State (Vanilla JS)
    │   ├── Inquiry Store (Wishlist)
    │   ├── Router State
    │   └── UI State (menu, inquiry, page)
    │
    ├── Module 4: Interactions
    │   ├── Custom Cursor Logic
    │   ├── Magnetic Buttons
    │   ├── Tilt Cards (3D tilt)
    │   └── Skew Titles
    │
    └── Module 5: Data
        ├── Projects Catalog (projects.json)
        └── Inquiry Operations
```

---

## State Management

### Inquiry Store (Vanilla)
```javascript
const inquiry = {
    items: [],      // Project[]
    
    add(project) { /* ... */ },
    remove(index) { /* ... */ },
    getCount() { /* ... */ },
    
    // Events via CustomEvent для декouплинга
    dispatchChange() {
        window.dispatchEvent(new CustomEvent('inquiry:updated'));
    }
};
```

### Router (Vanilla)
```javascript
const router = {
    currentPage: 'main', // 'main' | 'projects' | 'manifesto' | 'contact'
    
    navigate(pageId) { /* ... */ },
    
    // History API для production
    pushState(pageId) { /* ... */ }
};
```

---

## Component Hierarchy

```
App
├── ThreeCanvas (fixed, z-index: -1)
├── GrainOverlay (fixed, z-index: 900)
├── Vignette (fixed, z-index: 800)
├── Viewfinder (fixed, z-index: 850)
├── Timecode (fixed, z-index: 850)
├── Cursor (fixed, z-index: 10000)
├── Preloader (fixed, z-index: 9999)
├── Navigation (fixed, z-index: 5000)
├── Pages (absolute, z-index: 10-50)
│   ├── HeroPage
│   │   ├── HeroTitle
│   │   ├── HeroSubtitle
│   │   └── HeroCTA
│   ├── ProjectsPage
│   │   ├── LocationFilter
│   │   └── ProjectGrid
│   │       └── ProjectCard[]
│   ├── ManifestoPage
│   │   └── GlassPanel[]
│   └── ContactPage
│       ├── LocationsGrid
│       └── ContactForm
├── InquiryPanel (fixed, z-index: 2000)
└── Toast (fixed, z-index: 9998)
```

---

## Event Flow

```
User Action → DOM Event → Handler → State Update → Re-render → Animation

Пример:
Tap "Request Dossier" → onclick → inquiry.add() → inquiry:updated event 
→ InquiryPanel re-render → gsap.fromTo() для ripple
→ Toast show → Counter animation
```

---

## Performance Architecture

### Critical Path
1. HTML Parse → CSS Download → Fonts Download
2. JS Download → JS Execution
3. Three.js Init → Shader Compile → Bloom Init → First Render
4. Preloader Hide → Hero Animation Start

### Memory Management
- Three.js: `dispose()` для геометрий и материалов (при необходимости)
- GSAP: `kill()` для анимаций при смене страниц
- Event Listeners: passive для touch, remove при unmount
- EffectComposer: resize handler обновляет размеры рендер-таргетов

---

## Разбиение на файлы (Production)

Если вынести из одного HTML:

```
src/
├── index.html
├── css/
│   ├── base.css        /* CSS Variables, reset */
│   ├── components.css  /* Buttons, cards, badges */
│   ├── layouts.css     /* Grid, flex, sections */
│   ├── effects.css     /* Grain, vignette, glass */
│   └── animations.css  /* Keyframes, GSAP */
├── js/
│   ├── main.js         /* Entry point */
│   ├── router.js       /* SPA navigation */
│   ├── inquiry.js      /* Inquiry store */
│   ├── catalog.js      /* Project data */
│   ├── ui.js           /* Preloader, toast, cursor */
│   ├── interactions.js /* Tilt, magnetic, skew */
│   └── three/
│       ├── scene.js    /* Scene, camera, renderer */
│       ├── towers.js   /* InstancedMesh architecture */
│       ├── composer.js /* Bloom, lens, postprocess */
│       └── loop.js     /* Animation loop */
└── assets/
    ├── images/
    └── fonts/
```

---

## API Contract (Future)

### GET /api/projects
```json
{
  "locations": [
    {
      "id": "paris",
      "name": "Paris",
      "projects": [
        {
          "id": 1,
          "name": "Twin Monolith",
          "price_range": "€15M–€25M",
          "description": "...",
          "image_url": "...",
          "badge": "Signature"
        }
      ]
    }
  ]
}
```

### POST /api/inquiry
```json
{
  "projects": [{ "project_id": 1 }],
  "customer": { "name": "...", "email": "...", "phone": "..." },
  "message": "...",
  "budget_range": "€10M–€20M"
}
```
