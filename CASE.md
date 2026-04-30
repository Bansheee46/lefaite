# КЕЙС: LE FAÎTE — CINEMATIC ARCHITECTURE

## 1. ЗАДАЧА (Problem)

### Контекст
**LE FAÎTE** — вымышленное архитектурное бюро, созданное для демонстрационного кейса студии **Bansheebbyy**. Этот проект показывает возможности мобильной и веб-разработки: от 3D WebGL-сцен до PWA с offline-портфолио и inquiry-системой.

В рамках кейса бюро специализируется на премиальной жилой и коммерческой архитектуре. Офисы в Париже, Дубае и Монако. Конкуренты — Zaha Hadid Architects, Bjarke Ingels Group, а также локальные бюро люкс-сегмента.

### Проблема
Традиционные архитектурные сайты — это галереи статичных рендеров в белом фоне:
- Нет эмоции, нет кинематографичности, нет погружения
- Клиент не чувствует масштаб и атмосферу до личной встречи
- Процесс inquiry (запроса на проект) — скрыт за формой обратной связи
- Нет мобильного опыта: архитекторы смотрят референсы на телефоне на площадках
- Нет storytelling: каждый проект — просто картинка с подписью

### Почему именно приложение / интерактивный опыт?
| Фактор | Сайт-визитка | Интерактивный SPA |
|--------|-------------|-------------------|
| Погружение | Плоские фото | 3D-сцена, scroll-driven narrative |
| Emotion | Нейтрально | Cinematic: grain, vignette, bloom |
| Inquiry → Meeting | Форма обратной связи | In-app inquiry с выбором проекта |
| Offline access | Нет | PWA с сохранённым портфолио |
| Share with client | Ссылка на сайт | Установка на экран, нативный feel |

### Цели
1. **Time to Wow**: первое впечатление < 3 секунды
2. **Inquiry conversion**: посетитель → запрос на встречу > 4%
3. **Mobile-first**: > 60% трафика с мобильных устройств
4. **Brand recall**: NPS > 50 после просмотра одного проекта

---

## 2. ИССЛЕДОВАНИЕ (Research)

### Целевая аудитория
- **35–55 лет**, UHNW individuals, инвесторы, девелоперы
- Ищут не «дом», а «декорацию для жизни» — statement piece
- Используют iPhone Pro / Samsung Ultra, ожидают 60fps
- Референсы: Wallpaper*, Dezeen, Architectural Digest

### Конкурентный анализ
| Бюро | Сильные стороны | Слабые стороны |
|------|----------------|----------------|
| Zaha Hadid Architects | Глобальный бренд, масштаб | Унифицированный UI, нет мобильной оптимизации |
| BIG (Bjarke Ingels) | Storytelling, концепции | Перегруженный сайт, медленный |
| Местные бюро Dubai/Monaco | Локальные связи | Устаревший дизайн, нет 3D |

### JTBD (Jobs To Be Done)
1. **Когда вижу проект на яхте** — хочу показать жене одной рукой, без зума
2. **Когда выбираю архитектора** — хочу почувствовать атмосферу, не только увидеть план
3. **Когда готов инвестировать** — хочу быстро отправить inquiry с контекстом (какой проект заинтересовал)
4. **Когда лечу в Дубай** — хочу просмотреть портфолио оффлайн

---

## 3. КОНЦЕПЦИЯ (Concept)

### Ключевая метафора
**«Форма следует из фикшн»** — архитектура как кино. Каждый проект — сцена. Каждый скролл — движение камеры. Каждый переход — монтажный склей.

### Пользовательский поток (Happy Path)
```
Push: "Новый проект Obsidian — Дубай, 2027"
      ↓
Открыть приложение → Экран с 3D-башнями в ночном свете
      ↓
Swipe up → Manifesto с параллаксом
      ↓
Tap Projects → Tilt-карточки с фасадами
      ↓
Tap карточки → Bottom Sheet с деталями + "Request Dossier"
      ↓
Tap "Inquiry" → Slide-in форма, проект уже выбран
      ↓
Submit → Push: "LE FAÎTE свяжутся с вами в течение 24 часов"
      ↓
QR на визитке → Открывает приложение на конкретном проекте
```

### Фичи, которые невозможны на обычном сайте
- **Haptic** при выборе проекта (лёгкий тик)
- **Parallax scroll** с 60fps через Lenis
- **Shared Element Transitions** при открытии проекта
- **Bottom Sheet** с жестами (открыть/закрыть свайпом)
- **Skeleton screens** при загрузке портфолио
- **Offline portfolio** — PWA кэширует проекты
- **Deep Link** — ссылка открывает конкретный проект

---

## 4. РЕШЕНИЕ (Solution)

### 4.1 Экраны приложения

| Экран | Назначение |
|-------|-----------|
| **Splash → Hero** | 3D-башни, шторы (shutters), плавный переход |
| **Home / Hero** | Заголовок, CTA, live 3D background |
| **Projects** | Сетка карточек, фильтры по локации, поиск |
| **Project Detail** | Bottom Sheet: фото, описание, specs, "Request Dossier" |
| **Inquiry** | Slide-in форма: имя, email, проект, сообщение |
| **Manifesto** | Философия бюро, scroll-driven reveal |
| **Contact** | Адреса (Paris, Dubai, Monaco), форма |

### 4.2 Архитектура навигации
```
Bottom Tabs:
  ├─ Home Stack
  │   ├─ HeroScreen
  │   └─ Manifesto
  ├─ Projects Stack
  │   ├─ ProjectsList
  │   ├─ ProjectDetail (Bottom Sheet)
  │   └─ SearchScreen
  ├─ Inquiry Stack
  │   ├─ InquiryList (сохранённые проекты)
  │   └─ InquiryForm
  └─ Contact Stack
      ├─ ContactScreen
      └─ LocationsScreen

Global Overlay:
  └─ Inquiry Panel (можно вызвать из любого таба)
```

### 4.3 Дизайн-принципы
1. **Палитра** — тёмная кинематографичная: `#030303`, золото `#d4af37`, монохромные нейтрали
2. **Типографика** — Italiana для заголовков (editorial, classic), Manrope для UI, Space Mono для меток
3. **Card-based UI** — проекты в карточках со скруглением 24px и glassmorphism на тёмном фоне
4. **Micro-interactions** — ripple на каждый tap, skew-эффект на hover заголовков
5. **Accessibility** — контраст WCAG AA

---

## 5. РЕЗУЛЬТАТ (Result)

### Что реализовано в MVP
- [x] Three.js WebGL-сцена (instanced towers, bloom, lens shader, 60fps)
- [x] SPA-роутер на 4 экрана (Home, Projects, Manifesto, Contact)
- [x] Inquiry с localStorage persistence (избранные проекты)
- [x] Tilt-карточки проектов (CSS 3D transform)
- [x] Glassmorphism UI на тёмном фоне (backdrop-filter)
- [x] Custom cursor с mix-blend-mode: difference (на desktop)
- [x] Preloader с shutter-эффектом
- [x] PWA (manifest + Service Worker)
- [x] Адаптив: desktop (`index.html`) + mobile (`app.html`)
- [x] Landing page с мокапами iOS / Android
- [x] Film grain overlay + viewfinder corners + timecode

### Что в Product Roadmap
- [ ] Backend API (проекты, inquiry, пользователи)
- [ ] Push-уведомления (Web Push API)
- [ ] Deep Links (открытие конкретного проекта по URL)
- [ ] 360° Panorama viewer (интеграция Three.js)
- [ ] iOS Widget / Android Widget (последний просмотренный проект)

### Целевые метрики
- Time to first impression: < 3 секунды
- Среднее время сессии: 4.5 минуты
- Conversion (просмотр → inquiry): > 4%
- Retention Day 7: > 20%
- App Store Rating: > 4.7

---

## 6. ТЕХНИЧЕСКИЕ ОСОБЕННОСТИ

### Почему Web, а не React Native?
- Одна кодовая база desktop + mobile
- Three.js с постобработкой (Bloom, Lens Shader) работает напрямую в браузере
- GSAP ScrollTrigger + Lenis для кинематографичного скролла
- Запуск за 10 секунд (`python3 -m http.server`)
- В будущем: обёртка в Capacitor для App Store / Google Play

### Performance Budget
- Bundle size: < 2 MB (zero npm, CDN только Three.js + GSAP)
- TTI (Time to Interactive): < 2.5s на iPhone 14 Pro
- FPS: 60 (GPU-accelerated CSS + requestAnimationFrame)
- Memory: < 180 MB (3D сцена + bloom + список проектов)

---

*Fin. Открой `index.html` в браузере.*
