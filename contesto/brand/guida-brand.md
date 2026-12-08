# ekkecars – guida brand

> Ricavata l'8 dicembre 2026 dai due siti: quello attuale (https://ekkecars.ch/) e il nuovo che sta facendo Dafne (https://ekkecars.nouvest.com/sito).
> Non è una guida ufficiale dell'azienda: è quello che i siti usano davvero. Se Dafne ne ha una, vale la sua.

## Logo

| File | Uso |
|-|-|
| `logo-ekkecars-scuro.png` | Su fondo chiaro. Grigio antracite #373736. 1134×209 px, fondo trasparente |
| `logo-ekkecars-bianco.png` | Su fondo scuro o su foto. Bianco. 1134×209 px, fondo trasparente |
| `icona-ekkecars.svg` | Icona e favicon del nuovo sito: quadrato arancio arrotondato con tre linee (una "E"). Vettoriale |

- Il logo è un **wordmark minuscolo, "ekkecars", in un solo colore**: niente versioni colorate, niente arancio sul logo.
- Il nome si scrive **ekkecars**, tutto minuscolo e attaccato. Nei titoli dei documenti c'è anche EKKECARS.
- Non esiste un logo vettoriale (SVG) del wordmark: c'è solo il PNG ad alta risoluzione. Se serve, va chiesto a Dafne.

## Colori

### Principali

| Nome | Hex | Uso |
|-|-|-|
| **Arancio ekkecars** | `#ED7132` | Il colore del brand: bottoni, CTA, accenti, icona. È lo stesso sul sito vecchio (#ED7133) e su quello nuovo |
| **Notte** | `#0B0E14` | Fondo delle sezioni scure (hero, footer). Quasi nero, con una punta di blu |
| **Bianco** | `#FFFFFF` | Fondo delle schede e testo su scuro |
| **Antracite logo** | `#373736` | Solo per il logo su chiaro |

### Varianti dell'arancio

| Nome | Hex | Uso |
|-|-|-|
| Arancio hover | `#D9621F` | Bottone al passaggio del mouse |
| Arancio scuro | `#AD4310` | Testo arancio su fondo chiaro (più leggibile) |
| Arancio chiaro | `#F28A52` | Arancio su fondo scuro |
| Arancio tenue | `#FDEEE5` | Fondo di riquadri ed evidenziazioni |

### Neutri

| Nome | Hex | Uso |
|-|-|-|
| Inchiostro | `#0E1320` | Testo principale su chiaro |
| Testo secondario | `#525D70` | Sottotitoli, descrizioni |
| Testo tenue | `#8A93A5` | Note, didascalie |
| Linee | `#DDE2EA` | Bordi e separatori su chiaro |
| Fondo chiaro | `#EEF1F5` | Fondo pagina delle sezioni chiare |
| Pannello | `#F7F8FA` | Fondo di riquadri su chiaro |
| Notte morbida | `#161B24` | Riquadri dentro le sezioni scure |
| Linee su scuro | `#262D39` | Bordi e separatori su scuro |

### Stati (solo interfaccia, per esempio i form)

Verde `#0F7A3D` · Giallo `#8A5A00` · Rosso `#B4231F`

> Nota: i Google Doc della riattivazione usavano un arancio un po' diverso (#EE7A3C) e testo #1A1A1A. Il colore corretto è `#ED7132`.

## Font

| Ruolo | Font | Dove trovarlo |
|-|-|-|
| Titoli | **Space Grotesk** | Google Fonts, gratuito |
| Testo | **Inter** | Google Fonts, gratuito |

## Stile del nuovo sito
- Alternanza di sezioni **scure** (#0B0E14) e **chiare** (#EEF1F5 / bianco), con l'arancio solo sulle azioni.
- Angoli arrotondati: 6-8 px su bottoni e campi, 14-18 px su schede e riquadri.
- Titoli grandi e corti su due righe ("La tua prossima auto. / Esattamente come la vuoi."), con un'etichetta piccola in maiuscolo sopra ("AUTOMOBILI SU MISURA · SVIZZERA").
- Bottoni con freccia ↗ ("Trova la mia auto ↗").

## Per sviluppatori (CSS)

```css
:root {
  --ekk-orange: #ED7132;
  --ekk-orange-hover: #D9621F;
  --ekk-orange-dark: #AD4310;
  --ekk-orange-light: #F28A52;
  --ekk-orange-soft: #FDEEE5;
  --ekk-night: #0B0E14;
  --ekk-night-soft: #161B24;
  --ekk-night-line: #262D39;
  --ekk-ink: #0E1320;
  --ekk-ink-muted: #525D70;
  --ekk-ink-faint: #8A93A5;
  --ekk-line: #DDE2EA;
  --ekk-canvas: #EEF1F5;
  --ekk-panel: #F7F8FA;
  --ekk-white: #FFFFFF;
  --ekk-font-display: "Space Grotesk", "Inter", system-ui, sans-serif;
  --ekk-font-sans: "Inter", system-ui, sans-serif;
}
```
