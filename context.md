# Task: Build a Reusable Frontend UI/UX Engineering Skill System — `feuix`

Saya ingin kamu membangun sebuah **reusable Claude Skill System** bernama `feuix`, yang dirancang untuk membantu menghasilkan frontend UI/UX berkualitas tinggi, konsisten, modern, dan production-ready.

Skill ini harus bersifat **project-agnostic**, artinya dapat digunakan kembali di berbagai project, tanpa bergantung pada framework, bahasa pemrograman, design system, atau tech stack tertentu.

## 1. Core Objective

Bangun sistem skill modular bernama `feuix` yang berfungsi sebagai panduan dan toolkit untuk proses frontend UI/UX engineering.

Tujuan utamanya bukan sekadar menghasilkan tampilan yang bagus, tetapi mampu membantu developer:

- Menerjemahkan kebutuhan produk menjadi UI yang intuitif.
- Membuat layout dan visual hierarchy yang baik.
- Menerapkan prinsip desain UI/UX secara konsisten.
- Menghasilkan komponen yang reusable dan maintainable.
- Memperhatikan accessibility, usability, dan responsiveness.
- Menghasilkan frontend dengan kualitas visual setara produk digital profesional.
- Menghindari tampilan generik, monoton, dan terkesan seperti hasil AI generator.

## 2. Primary Design Reference

Gunakan file berikut sebagai referensi utama dalam membangun sistem skill:

`Refactoring UI v1.0.2.pdf`

File tersebut tersedia di folder project saat ini.

**PENTING:**
- Baca dan analisis isi PDF secara menyeluruh sebelum membuat skill.
- Identifikasi prinsip-prinsip fundamental UI design yang relevan.
- Ekstrak konsep penting seperti spacing, typography, color, hierarchy, layout, depth, component design, dan visual consistency.
- Terjemahkan prinsip-prinsip tersebut menjadi instruksi praktis yang dapat dieksekusi oleh AI.
- Jangan hanya menyalin isi buku. Bangun sistem instruksi yang aplikatif, terstruktur, dan mudah digunakan dalam pekerjaan frontend sehari-hari.
- Pertahankan prinsip fundamental dari referensi tersebut, tetapi kembangkan dengan praktik frontend engineering modern.

Gunakan referensi tambahan atau pengetahuan modern tentang accessibility, responsive design, interaction design, dan frontend architecture jika diperlukan.

## 3. Modular Skill Architecture

Jangan membuat seluruh instruksi dalam satu file besar.

Buat beberapa sub-skill berdasarkan tanggung jawab dan kebutuhan spesifik agar lebih modular, mudah dipelihara, dan hanya digunakan ketika relevan.

Rancang arsitektur skill berdasarkan analisis kamu. Berikut adalah kemampuan yang perlu dipertimbangkan:

### A. Main Orchestrator — `feuix`
Skill utama yang menjadi entry point seluruh sistem.

Tanggung jawab:
- Memahami kebutuhan user dan konteks project.
- Mengidentifikasi jenis pekerjaan frontend yang sedang dilakukan.
- Menentukan sub-skill yang relevan untuk digunakan.
- Mengorkestrasi beberapa sub-skill jika diperlukan.
- Memberikan arahan dan memastikan hasil akhir konsisten.
- Menjaga agar instruksi tidak berlebihan untuk task sederhana.

Skill ini harus menjadi satu-satunya skill yang perlu di-mention secara langsung oleh developer atau user di Claude.

### B. Potential Sub-skills

Evaluasi dan buat sub-skill yang relevan dari kategori berikut:

1. **UI Design Fundamentals**
   - Visual hierarchy
   - Layout composition
   - Spacing system
   - Typography
   - Color theory
   - Contrast
   - Borders, shadows, dan depth

2. **Design System**
   - Design tokens
   - Color palettes
   - Typography scales
   - Spacing scales
   - Component consistency
   - Theme management

3. **Layout & Responsive Design**
   - Grid systems
   - Flexbox
   - Responsive breakpoints
   - Mobile-first approach
   - Adaptive layouts

4. **Component Engineering**
   - Component architecture
   - Reusability
   - Composition patterns
   - Props design
   - State management
   - Maintainability

5. **Interaction & UX Patterns**
   - Navigation
   - Forms
   - Dialogs
   - Drawers
   - Dropdowns
   - Feedback states
   - Loading, empty, error, dan success states

6. **Accessibility**
   - Semantic HTML
   - Keyboard navigation
   - ARIA
   - Focus management
   - Color contrast

7. **Dashboard & Data Visualization**
   - Information density
   - Data tables
   - Charts
   - KPI cards
   - Filtering and searching
   - Complex information architecture

8. **UI Quality Review**
   - Visual consistency
   - UX evaluation
   - Responsive validation
   - Accessibility checks
   - Anti-pattern detection
   - Final UI polish

Kamu tidak harus membuat semua kategori di atas menjadi skill terpisah. Analisis dan tentukan pembagian terbaik agar tidak terjadi overlap atau terlalu banyak file kecil yang justru menyulitkan maintenance.

## 4. Skill Design Principles

Setiap skill harus memiliki karakteristik berikut:

- **Self-contained:** Dapat digunakan secara mandiri ketika dibutuhkan.
- **Composable:** Dapat dikombinasikan dengan sub-skill lainnya.
- **Context-aware:** Tidak memaksakan pendekatan yang sama untuk semua project.
- **Framework-agnostic:** Tidak mengunci penggunaan React, Vue, Next.js, Nuxt, Tailwind, atau framework tertentu.
- **Practical:** Berisi panduan dan langkah implementasi, bukan sekadar teori.
- **Production-oriented:** Memperhatikan kualitas kode dan hasil akhir.
- **Non-destructive:** Tidak sembarangan mengubah struktur project, dependency, atau konfigurasi yang sudah ada.

Jika project sudah memiliki design system, component library, atau coding convention, `feuix` harus mengikuti sistem yang tersedia terlebih dahulu daripada membuat sistem baru.

## 5. Workflow yang Harus Dimiliki

Rancang workflow agar `feuix` dapat mengikuti tahapan berikut sesuai kompleksitas pekerjaan:

1. **Understand Context**
   - Pelajari struktur project.
   - Identifikasi framework dan tech stack.
   - Periksa komponen yang sudah tersedia.
   - Identifikasi design system dan styling convention.
   - Pahami kebutuhan dan tujuan halaman.

2. **Analyze Requirements**
   - Identifikasi user dan kebutuhan utamanya.
   - Tentukan informasi yang perlu ditampilkan.
   - Tentukan struktur halaman dan interaksi.
   - Identifikasi state dan edge cases.

3. **Design Strategy**
   - Tentukan layout.
   - Susun visual hierarchy.
   - Tentukan spacing dan typography.
   - Tentukan warna dan visual treatment.
   - Pertimbangkan responsiveness.

4. **Implementation**
   - Gunakan komponen existing jika tersedia.
   - Implementasikan struktur UI yang modular.
   - Terapkan prinsip accessibility.
   - Pastikan seluruh interaksi berfungsi.
   - Hindari overengineering.

5. **Quality Review**
   - Evaluasi tampilan secara visual.
   - Periksa konsistensi spacing dan alignment.
   - Periksa responsive behavior.
   - Periksa accessibility.
   - Periksa interaction states.
   - Lakukan refinement jika diperlukan.

Jangan memaksakan seluruh tahapan untuk perubahan kecil. Sesuaikan workflow dengan skala dan kompleksitas task.

## 6. Claude Skill Technical Requirements

Pastikan semua skill mengikuti spesifikasi resmi Claude Skills.

Ketentuan:
- Gunakan struktur direktori yang valid.
- Setiap skill memiliki `SKILL.md`.
- Gunakan YAML frontmatter yang valid.
- Isi `name` dan `description` dengan jelas dan sesuai spesifikasi.
- Gunakan progressive disclosure agar Claude tidak perlu membaca seluruh dokumentasi sekaligus.
- Pisahkan referensi, checklist, examples, dan panduan implementasi ke file terpisah jika memang diperlukan.
- Gunakan relative path yang valid untuk seluruh referensi antarfile.
- Hindari duplikasi instruksi antar-skill.
- Pastikan skill utama dapat mengarahkan Claude untuk membaca sub-skill yang tepat.

Pelajari spesifikasi resmi Claude Skills terlebih dahulu jika diperlukan, agar hasil akhirnya kompatibel dengan mekanisme skill Claude yang berlaku.

## 7. Expected Directory Structure

Buat struktur yang modular dan mudah dikembangkan.

Sebagai gambaran awal:

```text
feuix/
├── SKILL.md
├── README.md
├── skills/
│   ├── ui-fundamentals/
│   │   └── SKILL.md
│   ├── design-system/
│   │   └── SKILL.md
│   ├── layout-responsive/
│   │   └── SKILL.md
│   ├── component-engineering/
│   │   └── SKILL.md
│   ├── interaction-ux/
│   │   └── SKILL.md
│   ├── accessibility/
│   │   └── SKILL.md
│   ├── dashboard-visualization/
│   │   └── SKILL.md
│   └── ui-review/
│       └── SKILL.md
├── references/
│   ├── design-principles.md
│   ├── typography.md
│   ├── color-system.md
│   ├── spacing-layout.md
│   └── ux-patterns.md
└── examples/
    └── ...
```

Struktur di atas hanya referensi. Silakan modifikasi berdasarkan arsitektur terbaik yang kamu rancang.

## 8. Main Skill Usage Experience

Saya ingin pengalaman penggunaannya sesederhana mungkin.

Contoh:

```text
Use feuix to build a modern SaaS dashboard.
```

```text
Use feuix to improve the visual hierarchy of this page.
```

```text
Use feuix to review the UI/UX quality of this component.
```

```text
Use feuix to build a responsive form with proper UX patterns.
```

Dari satu instruksi tersebut, `feuix` harus mampu menentukan sub-skill yang perlu digunakan secara otomatis.

User tidak perlu mengetahui atau menghafal nama-nama sub-skill.

## 9. Quality Standards

Saya tidak menginginkan skill yang hanya berisi instruksi generik seperti "make it beautiful", "create a modern UI", atau "follow best practices".

Setiap instruksi harus memiliki prinsip yang jelas, alasan penggunaannya, dan panduan implementasi yang konkret.

Pastikan sistem mampu menghindari:

- Generic AI-generated UI.
- Penggunaan gradient secara berlebihan.
- Random spacing dan inconsistent sizing.
- Typography yang tidak memiliki hierarchy.
- Card overuse.
- Border dan shadow yang tidak diperlukan.
- Layout yang terlalu padat atau terlalu kosong.
- Penggunaan warna tanpa semantic purpose.
- Komponen yang terlalu kompleks.
- UI yang hanya terlihat bagus di desktop.
- Tombol dan elemen interaktif yang tidak memiliki fungsi.

Utamakan clarity, usability, consistency, visual hierarchy, dan intentional design decisions.

## 10. Deliverables

Setelah seluruh proses selesai, saya mengharapkan:

1. Folder `feuix/` dengan seluruh skill dan dokumentasi.
2. Satu `SKILL.md` utama sebagai entry point yang akan di-mention di Claude.
3. Seluruh sub-skill yang diperlukan.
4. Dokumentasi prinsip desain hasil analisis Refactoring UI.
5. README yang menjelaskan arsitektur dan cara penggunaan.
6. Contoh penggunaan `feuix` untuk beberapa skenario frontend.
7. Panduan instalasi dan penggunaan di project Claude lainnya.
8. Validasi struktur, YAML frontmatter, dan seluruh relative references.

## 11. Execution Strategy

Kerjakan secara bertahap:

**Phase 1 — Research & Analysis**
- Baca PDF Refactoring UI.
- Analisis dokumentasi Claude Skills.
- Tentukan prinsip dan arsitektur skill.

**Phase 2 — Architecture Design**
- Rancang pembagian main skill, sub-skills, dan reference files.
- Pastikan tidak ada redundansi.
- Tentukan mekanisme orchestrasi.

**Phase 3 — Implementation**
- Buat seluruh direktori dan file.
- Isi instruksi setiap skill dengan detail dan contoh praktis.
- Pastikan main skill menjadi entry point utama.

**Phase 4 — Validation**
- Periksa validitas setiap SKILL.md.
- Periksa YAML frontmatter.
- Periksa semua referensi file.
- Periksa konsistensi antar-skill.
- Simulasikan beberapa skenario penggunaan.

**Phase 5 — Documentation**
- Buat README lengkap.
- Berikan panduan instalasi dan penggunaan lintas project.

Jangan berhenti setelah memberikan rancangan atau proposal. Saya ingin kamu benar-benar membuat seluruh file dan direktori yang dibutuhkan di workspace saat ini.

Jika menemukan keputusan arsitektur yang belum ditentukan, gunakan engineering judgment terbaik dan prioritaskan kesederhanaan, modularitas, maintainability, serta kualitas hasil akhir.

**Final Goal:**

Membangun `feuix` sebagai reusable AI Frontend UI/UX Engineering Skill System yang dapat digunakan di berbagai project melalui satu entry point, tetapi memiliki pengetahuan dan kemampuan modular yang cukup mendalam untuk menghasilkan UI/UX berkualitas profesional.