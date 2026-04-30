# DESIGN SYSTEM: LE FAÎTE

> Дизайн-система для демонстрационного кейса студии **Bansheebbyy**. LE FAÎTE — вымышленный бренд.

## Philosophy

**«Cinematic Architecture»** — сайт должен быть таким же атмосферным, как ночной вид на мегаполис из пентхауса. Каждый пиксель — часть декорации. Каждый переход — монтажная склейка.

---

## Platform Guidelines

### Desktop
- Custom cursor (mix-blend-mode: difference, кольцо → заполненный круг при hover)
- Three.js WebGL-сцена на весь экран с постобработкой (bloom + lens)
- Film grain overlay (opacity 0.05, steps-анимация)
- Viewfinder corners (рамка в углах экрана)
- Hover-эффекты: tilt, skew titles, magnetic buttons

### Mobile
- Safe Area соблюдение
- Bottom tab bar (Home, Projects, Manifesto, Contact)
- Touch targets ≥ 44×44px
- Отключён custom cursor, упрощена 3D-сцена (меньше floors)
- Haptic feedback на tap

---

## Dark Glass Material

> **Источник:** Интерпретация Apple Liquid Glass для тёмных интерфейсов.

### Принципы
1. **Lensing** — материал динамически изгибает свет на тёмном фоне
2. **Inner Glow** — при касании элемент «освещается» изнутри золотым
3. **Dynamic Shadows** — тени адаптируются: мягче на тёмном фоне
4. **Organic Shapes** — закруглённые формы, повторяющие геометрию экрана
5. **No Glass-on-Glass** — не стекировать glass-элементы друг на друга

### CSS-реализация
```css
/* Базовый Dark Glass */
.dark-glass {
  background: linear-gradient(135deg, rgba(255,255,255,.06), rgba(255,255,255,.02));
  backdrop-filter: blur(24px) saturate(140%) brightness(1.1);
  border: 1px solid rgba(255,255,255,.10);
  box-shadow: 0 12px 40px rgba(0,0,0,.4), 0 2px 8px rgba(255,255,255,.03) inset;
}
/* Highlight overlay — lensing эффект */
.dark-glass::before {
  background: linear-gradient(180deg, rgba(255,255,255,.08) 0%, transparent 40%, rgba(255,255,255,.04) 100%);
  mix-blend-mode: overlay;
}
/* Touch illumination (gold) */
.dark-glass:active::before {
  background: linear-gradient(180deg, rgba(212,175,55,.10) 0%, transparent 100%);
  opacity: 1; transition: opacity .2s;
}
```

---

## Color Palette

### Primary
| Токен | HEX | Usage |
|-------|-----|-------|
| `void` | `#030303` | Фон, текст на светлом |
| `gold` | `#d4af37` | Акцент, hover, CTA, active states |
| `ivory` | `#e0e0e0` | Основной текст |
| `ash` | `#666666` | Вторичный текст, метки |

### Surface Colors
| Токен | HEX | Usage |
|-------|-----|-------|
| `obsidian` | `#0a0a0a` | Фон карточек, панелей |
| `graphite` | `#141414` | Pressed state, hover background |
| `steel` | `#444444` | Divider, inactive |

### Semantic
| Токен | HEX | Usage |
|-------|-----|-------|
| `success` | `#7FB88A` | Inquiry sent |
| `warning` | `#C9A84C` | Loading |
| `error` | `#B5423F` | Error, Remove |

---

## Typography

| Элемент | Size (Desktop) | Size (Mobile) | Weight | Line-height |
|---------|---------------|----------------|--------|-------------|
| H1 (Hero) | clamp(3rem, 7vw, 6.5rem) | clamp(2rem, 9vw, 3rem) | 400 | 0.95 |
| H2 (Section) | clamp(2rem, 4vw, 3.5rem) | clamp(2rem, 4vw, 3rem) | 400 | 1.1 |
| H3 (Card title) | 1.3–1.6rem | 1.25rem | 400 | 1.15 |
| Body | 1rem | 0.85rem | 300–400 | 1.6–1.8 |
| Caption | 0.7rem | 0.65rem | 400 | 1.5 |
| Price / Label | 1.0rem | 0.9rem | 400 | 1 |
| Button | 0.75–0.8rem | 0.7rem | 400 | 1 |

### Font Stack
- **Display**: Italiana (Google Fonts) — для H1, бренд, editorial
- **Body / UI**: Manrope (Google Fonts) — для всего остального
- **Mono**: Space Mono — для меток, timecode, кода
- **Fallback**: Georgia / San Francisco / Roboto

---

## Spacing (8px Grid)

| Token | Value |
|-------|-------|
| `xs` | 4 |
| `sm` | 8 |
| `md` | 16 |
| `lg` | 24 |
| `xl` | 32 |
| `xxl` | 48 |

### Screen Padding
- Horizontal: clamp(1.5rem, 4vw, 4rem)
- Top (under header): 80px (desktop), 52px (mobile)
- Bottom (above tab bar): 64px (mobile)

---

## Components

### Project Card
```
┌──────────────────────────┐
│  [Badge: Signature]      │
│                          │
│  TWIN MONOLITH           │
│  Paris · Obsidian Tower  │
│  Две башни, соединённые  │
│  мостом...               │
│                          │
│  €15–25M    [Request    │
│              Dossier]    │
└──────────────────────────┘

Specs:
- Width: auto-fill, minmax(300px, 1fr)
- Height: auto
- Border radius: 24px
- Background: rgba(10,10,10,0.6) + backdrop-filter: blur(20px)
- Border: 1px solid rgba(255,255,255,0.08)
- Shadow: 0 8px 32px rgba(0,0,0,0.4)
- Hover: box-shadow 0 12px 40px rgba(0,0,0,0.5)
- Tilt: perspective(1000px) rotateX(rx) rotateY(ry) on mousemove
```

### Outline Button (Primary)
```
┌──────────────────┐
│  REQUEST DOSSIER │
└──────────────────┘

Specs:
- Height: 56px
- Border radius: 0 (sharp, brutalist luxury)
- Background: transparent
- Border: 1px solid rgba(255,255,255,0.2)
- Color: ivory
- Hover: background gold, color void
- Transition: 0.4s cubic-bezier(.25,1,.5,1)
```

### Gold CTA (Solid)
```
┌──────────────────────────┐
│  INITIATE DIALOGUE       │
└──────────────────────────┘

Specs:
- Background: gold
- Color: void (#030303)
- Hover: brightness(1.1)
- Transition: 0.25s ease
```

---

## Elevation / Shadows

```css
--shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.3);
--shadow-md: 0 8px 24px rgba(0, 0, 0, 0.4);
--shadow-lg: 0 24px 48px rgba(0, 0, 0, 0.5);
--shadow-xl: 0 40px 80px rgba(0, 0, 0, 0.6);
--shadow-gold: 0 0 32px rgba(212, 175, 55, 0.15);
```

---

## Motion & Animation

### Principles
1. **Cinematic** — 60fps, power easing, deliberate pacing
2. **Dramatic** — spring damping: 20, stiffness: 100 (управляемый overshoot)
3. **Immediate** — hover-эффекты синхронно с движением мыши
4. **Depth** — elevation меняется при press / scroll

### Timing Tokens
| Token | Duration | Easing |
|-------|----------|--------|
| `instant` | 100ms | ease-out |
| `fast` | 200ms | cubic-bezier(.25,1,.5,1) |
| `normal` | 300ms | cubic-bezier(.25,1,.5,1) |
| `slow` | 500ms | cubic-bezier(.25,1,.5,1) |
| `dramatic` | 800ms | power4.inOut |

### Perpetual Animations (Landing Icons)
| Icon | Animation | Type |
|------|-----------|------|
| Brand | brandFloat + grain | infinite |
| WebGL | towerPulse + bloomShift | infinite |
| Inquiry | cardSlide + badgePulse | infinite |
| Projects | cellBreathe + parallax | infinite |

---

## Bottom Tab Bar (Mobile)

```
┌─────────────────────────────────────┐
│  [🏠]    [🏗]    [📜]    [✉️]       │
│  Home   Projects Manifesto Contact  │
└─────────────────────────────────────┘

Specs:
- Height: auto + safe area bottom
- Background: rgba(3, 3, 3, 0.92) + blur(20px)
- Active: gold color + background rgba(212,175,55,0.08)
- Inactive: ash color
```

---

## Accessibility

### Touch Targets
- Min size: 44×44 (desktop hover) / 48×48 (mobile touch)
- Spacing between: 8px

### Screen Reader
- `aria-label` на всех иконках
- `role` на кнопках и навигации

### Color Contrast
- Все текст/фон комбинации: WCAG AA (4.5:1)
- Error/success цвета: не только цвет, но и иконка
