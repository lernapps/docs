# Development Plan: docs (feat/practice-local-player branch)

*Generated on 2026-11-28 by Vibe Feature MCP*
*Workflow: [epcc](https://codemcp.github.io/workflows/workflows/epcc)*

## Goal
Plattformdesign (`pdt42`) und Plattformarchitektur (`arc42`) für den lokalen Practice-Weg ohne Entwicklungsumgebung und ohne GitHub-Pflicht ergänzen:
- Chat-Assistenten ohne `npx` können über ein statisches Agent-Bundle schemakompatible Explainer-Inhalte (`src/`) als ZIP erzeugen.
- Eine statische Seite unter `lernapps.net/practice/` prüft das ZIP im Browser über die Explainer-Browser-Engine von `app-templates`, speichert es lokal (IndexedDB), führt die App isoliert in einem Sandbox-Iframe aus und exportiert sie optional als einzelne Offline-HTML-Datei.
- Das Einreichen über GitHub (temporäre öffentliche Vorschau / Katalog-Vorschlag) bleibt als optionaler Weg erhalten.

## Key Decisions
- **KD-01 (Lokaler Sandbox-Player + Single-HTML):** Fremde Practice-Inhalte laufen im lokalen Browser-Player in einem `sandbox="allow-scripts"`-Iframe ohne `allow-same-origin` und mit `connect-src 'none'`. Dasselbe Single-HTML-Dokument dient als Offline-Export.
- **KD-02 (Lokale Bibliothek in IndexedDB):** Die Practice-Seite merkt sich geprüfte Original-ZIPs lokal in IndexedDB, getrennt vom begrenzten `localStorage` einzelner Katalog-Apps (`dec-small-storage`).
- **KD-03 (Optionales Teilen für den Katalog):** Der lokale Betrieb entfernt die GitHub-Pflicht und hält Arbeitsblatt-Inhalte privat; wer eine bewährte App teilen möchte, kann sie weiterhin über das GitHub-Formular einreichen.
- **KD-04 (Stufe 1 ohne Vue-SFC):** Der erste Ausbau unterstützt alle Standard-Blöcke, YAML und SVGs; browserseitige Vue-SFC-Komponenten folgen als Schritt 2 über dieselbe Sandbox.

## Notes
- Modelle (`pdt42`, `arc42`) beschreiben ausschließlich den Zielzustand im Präsens (keine Historie, kein Fortschritt).
- Bestehende Basis validiert strikt fehlerfrei (`arc42 validate --strict`, `pdt42 validate --strict`).

## Explore
### Entrance Criteria
- Klarer Auftrag für den lokalen Practice-Pfad ohne `npx` und ohne GitHub-Pflicht.

### Tasks
- [x] Bestehende `pdt42`-Elemente rund um `ch-temporary-preview`, `s-temporary-preview` und `x-tailor-made-app` prüfen
- [x] Bestehende `arc42`-Bausteine `bb-practice` und `bb-app-templates`, Kontext (`03`), Laufzeit (`06`) und Entscheidungen (`09`) prüfen

### Completed
- [x] Created development plan file
- [x] Relevante Stellen in `docs/pdt42/` (`d5`, `d6`, `d7`) und `docs/arc42/` (`03`, `05`, `06`, `09`) identifiziert

## Plan
### Entrance Criteria
- Explore abgeschlossen, betroffene Bausteine, Schnittstellen und PDT-Elemente identifiziert.

### Tasks
- [x] Schnittstellen in `docs/arc42/05-building-blocks.arc42.md` festlegen: `if-explainer-browser` an `bb-app-templates`, `if-practice-player` an `bb-practice`, `bb-practice` erfordert `if-explainer-browser`, `if-practice-guidance` beschreibt zusätzlich das statische Agent-Bundle
- [x] Akteure in `docs/arc42/03-system-context.arc42.md` aktualisieren (`actor-creator` und `actor-student` nutzen `if-practice-player`)
- [x] Laufzeitszenario `rs-tailor-made-app` in `docs/arc42/06-runtime-view.arc42.md` um den lokalen Player und Single-HTML-Export ergänzen
- [x] Entscheidung `dec-local-practice-player` in `docs/arc42/09-decisions.arc42.md` ergänzen
- [x] `docs/pdt42/2-design/d5-transactions.pdt42.md`, `d6-learning-engine.pdt42.md` und `d7-experiences.pdt42.md` um den lokalen Browser-Betrieb ohne GitHub-Pflicht ergänzen

### Completed
- [x] Plan für `docs` steht

## Code
### Entrance Criteria
- Plan steht und alle betroffenen Modell-Dateien sind bekannt.

### Tasks
- [x] `docs/arc42/05-building-blocks.arc42.md`, `03-system-context.arc42.md`, `06-runtime-view.arc42.md`, `09-decisions.arc42.md` aktualisieren
- [x] `docs/pdt42/2-design/d5-transactions.pdt42.md`, `d6-learning-engine.pdt42.md`, `d7-experiences.pdt42.md` aktualisieren
- [x] `npx arc42 --dir docs/arc42 validate --strict`, `npx pdt42 --dir docs/pdt42 validate --strict` und `npm run build` erfolgreich ausführen

### Completed
- [x] `arc42` (0 errors/warnings/hints), `pdt42` (0 errors/warnings/hints) und `npm run build` grün

## Commit
### Entrance Criteria
- Alle Validierungen und der Site-Build sind grün.

### Tasks
- [x] Änderungen zusammen mit `.vibe/` als Conventional Commit auf `feat/practice-local-player` committen

### Completed
- [x] Feature-Branch `feat/practice-local-player` vorbereitet und committet

---
*This plan is maintained by the LLM. Tool responses provide guidance on which section to focus on and what tasks to work on.*
