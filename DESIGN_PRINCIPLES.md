# Дизайн-принципы: от "ИИ-шного" к человеческому

> **Источники:** Anthony Hobday — [Visual design rules you can safely follow every time](https://anthonyhobday.com/sideprojects/saferules/); Cinematic UI philosophy; Apple HIG; Material Design 3; Brutalist Web Design.

---

## 1. Почему современные сайты выглядят "ИИ-шно"

Генеративный ИИ тренирован на среднее. Он выдаёт:
- Идеально симметричные grid'ы
- Pure black (`#000000`) на pure white (`#FFFFFF`)
- Generic Sans-Serif + иконки из одного набора
- Одинаковые border-radius (4px, 8px, 12px)
- Linear easing на всех анимациях
- Feature-listing вместо storytelling
- No texture, no imperfection, no soul

**Cinematic UI** отвечает на это: *«Интерфейс — это не панель управления, это декорация. Декорация имеет характер.»*

---

## 2. Правила, которые делают дизайн человечным

### 2.1. Цвет: saturate your neutrals

**Правило:** никогда не используй pure black (`#000`) и pure white (`#fff`).

- Pure black слишком резкий — высокий контраст вызывает усталость.
- Pure white слишком яркий на экранах.
- **Нейтральные цвета должны быть "насыщены"**: добавь 2–4% основного цвета.

**Пример для LE FAÎTE:**
- Вместо `#000` → `#030303` (void, тёплый чёрный с 1% золота)
- Вместо `#fff` → `#e0e0e0` (ivory, не чистый белый)
- Вместо `#808080` → `#666666` (ash, приглушённый серый)

### 2.2. Контраст: deliberate hierarchy

**Правило:** высокий контраст — только для важного. Всё остальное — низкий контраст.

- CTA, основной текст — high contrast
- Разделители, фоны, тени — low contrast (едва заметны)
- **Не делай всё "средне-контрастным"** — это признак ИИ-генерации

**Anti-pattern:** divider line `#333` на фоне `#222`. Это невидимо и бессмысленно.

### 2.3. Типографика: letter-spacing и line-height инвертированы

**Правило:**
- **Большой текст** → меньше `letter-spacing`, меньше `line-height`
- **Маленький текст** → больше `letter-spacing`, больше `line-height`

| Размер | Letter-spacing | Line-height |
|--------|---------------|-------------|
| 42px (H1) | `-0.02em` | `0.95` |
| 16px (body) | `0` | `1.6` |
| 11px (caption) | `0.08em` | `1.5` |

**Почему:** большой текст визуально "расползается", его нужно "сжимать". Мелкий — наоборот, нужен воздух.

### 2.4. Alignment: optical > mathematical

**Правило:** не доверяй математическому выравниванию. Доверяй глазам.

- Некоторые формы (круг, треугольник) имеют визуальный центр выше математического.
- **Пример:** иконка в кнопке кажется смещённой вниз, если выровнена математически. Оптически — поднимите на 1–2px.
- **Asymmetry** — размещайте элементы не идеально по центру, а с off-set. Это создаёт движение.

### 2.5. Shadows: blur = 2× distance

**Правило:** если тень отбрасывается на 4px по Y, blur должен быть 8px.

- Чем ближе элемент к источнику света, тем мягче тень.
- **Не используй тени в тёмных интерфейсах** — они нечитаемы. Используй glow и elevation через brightness.
- **Не смешивай техники глубины**: либо soft shadows везде, либо hard borders, либо elevation. Не всё сразу.

### 2.6. Borders: контраст с обеих сторон

**Правило:** граница контейнера должна контрастировать И с фоном И с контейнером.

- Card на тёмном фоне → border **светлее** обоих
- Card на светлом фоне → border **темнее** обоих
- **Anti-pattern:** border `#222` между `#000` и `#111` — он "растворяется", граница нечитаема.

### 2.7. Corners: nest properly

**Правило:** вложенные скругления: `inner_radius = outer_radius - gap`.

- Внешний border-radius: 28px
- Padding: 20px  
- Внутренний border-radius: 8px (`28 - 20`)

Это сохраняет **параллельность кривых** — ключевой признак внимательного дизайна.

### 2.8. Spacing: 8px grid, but be deliberate

**Правило:** размеры и отступы должны быть математически связаны.

- Scale: 4, 8, 12, 16, 24, 32, 48, 64, 96
- **Outer padding ≥ inner padding** — элементы внутри контейнера "ближе друг к другу", чем к его стенкам.

### 2.9. Two typefaces max

**Правило:** второй шрифт — возможность усилить концепцию.

- **Display** (заголовки, бренд): Italiana — кинематографичность, классика, editorial
- **Body** (всё остальное): Manrope — нейтральность, читаемость
- Больше двух шрифтов = визуальный хаос.

### 2.10. Imperfections = character

**Правило:** дизайн должен иметь "случайность".

- **Texture:** film grain, subtle noise (opacity 0.02–0.05)
- **Asymmetry:** hero-image смещён вправо, текст влево
- **Human touches:** viewfinder corners, timecode — элементы «камеры»
- **Deliberate "errors":** элемент, который не выравнивается идеально — создаёт напряжение

---

## 3. Anti-AI Checklist для LE FAÎTE

| Признак ИИ-шного | Человечная альтернатива | Где применено |
|------------------|------------------------|---------------|
| Pure black `#000` | `#030303` void | Весь проект |
| Pure white `#fff` | `#e0e0e0` ivory | Текст |
| Generic grey `#999` | `#666666` ash | Метки |
| Perfect symmetry | Hero: 3D left, text right, off-center | Landing |
| Linear animations | Power4.inOut, spring | GSAP, CSS |
| No texture | Film grain overlay (0.05 opacity) | index.html |
| Perfect borders | Glassmorphism — blur, not solid | Cards |
| Flat colors | Bloom, depth, light simulation | WebGL towers |
| Icons from one set | Custom SVG + emoji contextually | App |
| Feature listing | Storytelling: "каждый проект — сцена" | Copywriting |

---

## 4. Микро-принципы из Material 3 / iOS HIG

### iOS (Human Interface)
- **Dynamic Type** — текст масштабируется под пользователя
- **Safe Area** — контент не лезет под notch / home indicator
- **SF Symbols** — иконки весом (fill/outline) меняются по контексту
- **Swipe-back** — жесты первичны

### Material 3
- **Elevation = shadows + tone** — не просто тень, а изменение brightness
- **Color roles**: Primary, On Primary, Primary Container, On Primary Container
- **Shape tokens**: extra-small (4px), small (8px), medium (12px), large (16px), extra-large (28px)
- **Motion**: emphasize (scale 1.1 → 1), fade through, shared axis

---

## 5. Чек-лист "не выглядит ИИ-шно"

- [ ] Нет pure black / pure white
- [ ] Есть хотя бы одна текстура или шум
- [ ] Есть асимметрия в композиции
- [ ] Анимации не linear
- [ ] Есть один "нарочитый" editorial или кинематографичный элемент
- [ ] Тени имеют blur = 2× distance (или использован glow)
- [ ] Border-radius вложенных элементов параллелен внешним
- [ ] Контраст — не средний везде, а deliberate hierarchy
- [ ] Copywriting — storytelling, не feature listing
- [ ] Есть "живая" деталь: WebGL, interactive cursor, parallax

---

## 6. Референсы

| Ресурс | Что взять |
|--------|-----------|
| [Anthony Hobday — Safe Rules](https://anthonyhobday.com/sideprojects/saferules/) | Все 20 правил визуального дизайна |
| [Brutalist Websites](https://brutalistwebsites.com) | Реакция на frivolity, imperfection |
| [GOV.UK Design System](https://design-system.service.gov.uk) | Accessibility, deliberate simplicity |
| [Refactoring UI](https://refactoringui.com) | Utility-first, spacing, hierarchy |
| [Linear.app Design](https://linear.app) | Motion, minimalism, depth |
| [Vercel / Geist](https://vercel.com/design) | Typography, glassmorphism |
| [Dezeen](https://dezeen.com) | Editorial layout, architectural storytelling |
| [Wallpaper*](https://wallpaper.com) | Premium visual language, pacing |

---

*Применяй эти принципы при любом изменении проекта. Если сомневаешься — спроси: "Это deliberate или default?"*
