# Design System: Sawit Lestari Edu

## 1. Visual Theme & Atmosphere
A clear, grounded, high-legibility mobile learning interface built for Indonesian smallholder oil palm farmers (ages 35–60) working outdoors under bright sunlight. Daily App Balanced density (4/10), structured predictable hierarchy (variance 3/10) for low digital literacy comfort, and calm tactile transitions. Every screen has one clear primary job, generous whitespace, and unmistakable labels.

## 2. Color Palette & Roles
- **Deep Palm Canopy** (`#1A4D2E`) — Primary brand color for app headers, active navigation states, primary structural buttons, and icon strokes (paired with `#FFFFFF` text, 9.9:1 AAA contrast).
- **Harvest Gold** (`#D4A030`) — Single high-visibility accent for primary call-to-action buttons such as "Mulai Sekarang", "Tandai Selesai", and "Kirim Jawaban". Always paired with **Charcoal Ink** (`#1F2937`) text (6.2:1 WCAG AA contrast) — never white text.
- **Morning Leaf Tint** (`#F0F7F1`) — Primary mobile canvas background that reduces glare under outdoor sunlight.
- **Pure Card White** (`#FFFFFF`) — Elevated surface for module cards, menu tiles, form inputs, and confirmation dialogs, framed with a crisp 1px **Soft Sage Border** (`#D1E0D5`).
- **Charcoal Ink** (`#1F2937`) — Primary readable body text and headings (13.5:1 AAA contrast on Morning Leaf Tint).
- **Muted Slate** (`#4B5563`) — Secondary metadata such as reading duration, step indicators, and helper hints.
- **Completed Leaf** (`#DCFCE7` background / `#166534` text) — Status badge for completed modules.
- **Pending Amber** (`#FEF3C7` background / `#92400E` text) — Status badge for unread modules and monthly reminders.

## 3. Typography Rules
- **Font Family:** `Roboto Flex` across headlines, body, and labels (explicitly matching the Modul 9 Roboto specification for maximum Android/iOS legibility).
- **Headlines:** `24px` Bold (H1) and `20px` Bold (H2), tight readable tracking, high contrast.
- **Body Text:** Strictly minimum `16px` Regular (`line-height: 1.5`), max ~55–65 characters per line on mobile so farmers never squint outdoors.
- **Button & Icon Labels:** `16px` SemiBold for primary buttons; `14px`–`15px` Medium for icon labels and status badges (never smaller than `14px`).

## 4. Component Stylings
- **Buttons:** Minimum `52px` height (exceeding 48×48px WCAG touch target), `12px` rounded corners, flat solid fills with subtle pressed darken state. Zero neon glows, zero gradients.
- **Back Navigation:** Every sub-screen features a clear top-left `← Kembali` pill/button (`48px` minimum touch height) in the header — zero dead-ends.
- **Icon + Label Rule:** Every icon MUST be paired with a visible Indonesian text label directly underneath or beside it (never icon-only navigation). Clean outline vector icons (`2px` stroke) inside `56×56px` `#E6F2E9` rounded containers.
- **Cards:** `16px` rounded corners, `#FFFFFF` fill, `1px solid #D1E0D5`, `16px` internal padding, subtle natural shadow only when needed for hierarchy.
- **Inputs:** Clear label above input, `52px` input height, `#FFFFFF` fill, clear example placeholder, `1px` border that highlights `#1A4D2E` on focus.
- **Confirmation Overlays:** Centered `#FFFFFF` dialog (`16px` radius) with dimmed backdrop, clear question in plain Indonesian, and two full-height (`48px`) buttons: outlined `Batal` and solid `#1A4D2E` `Ya, Selesai`.

## 5. Layout Principles
- **Target Viewport:** Mobile iPhone 15 (`393×852px`) with safe-area padding top (`59px`) and bottom (`34px`).
- **Spacing Scale:** Strict 4px/8px grid (`8px`, `12px`, `16px`, `20px`, `24px`), `20px` horizontal screen margins.
- **Menu Grid:** 2×2 large touch tiles on Home Dashboard (minimum `168×144px` each) for the 4 core features: Modul Pelatihan, Jadwal Pemupukan, Kuis Budidaya, and Catatan Kebun.
- **No Overlapping Elements:** Clean vertical flow, no text over busy photos, no horizontal scrolling.

## 6. Motion & Interaction
- Smooth `300ms` Ease-In-Out transitions between screens (matching Figma Smart Animate spec), tactile button state feedback on press/hover, and clear visual confirmation on task completion.

## 7. Anti-Patterns (Banned)
- No emojis anywhere in UI text or icons.
- No pure black (`#000000`), no purple/blue AI gradients, no glassmorphism, no neon glows.
- No icon-only buttons without text labels.
- No body text smaller than `16px` and no touch targets smaller than `48×48px`.
- No English jargon or robotic copy — use warm, plain Bahasa Indonesia ("Anda" register) tailored to oil palm farmers.
