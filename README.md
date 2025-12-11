# Python SEO Analyzer 🐍

A lightweight, powerful Python tool to analyze web pages for basic SEO best practices. Perfect for developers and SEO specialists who want a quick audit directly from the terminal.

*Un semplice ma potente tool in Python per analizzare le pagine web secondo le best practices SEO. Perfetto per sviluppatori e specialisti SEO che vogliono un audit veloce da terminale.*

## Features / Caratteristiche

- **Title Tag Analysis**: Checks for existence and optimal length. (*Controlla esistenza e lunghezza ottimale.*)
- **Meta Description**: Verifies presence and character count. (*Verifica presenza e conteggio caratteri.*)
- **H1 Header Check**: Ensures only one H1 tag exists per page. (*Assicura che ci sia un solo H1 per pagina.*)
- **Image ALT Attributes**: Scans for images missing accessibility tags. (*Scansiona immagini senza tag di accessibilità.*)
- **Colored Output**: Easy to read terminal feedback. (*Output colorato e facile da leggere.*)

## Installation / Installazione

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd python-seo-tool
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage / Utilizzo

Run the script providing a URL:

```bash
python seo_analyzer.py https://example.com
```

Or just run it and follow the prompt:

```bash
python seo_analyzer.py
```

## Example Output / Esempio Output

```text
--- Title Analysis ---
Title: Example Domain
Length: 14 characters
⚠ Length could be improved (optimal: 30-60 chars).

--- Heading Analysis ---
Found 1 H1 tag(s).
✔ Perfect! Only one H1 tag found.
```

## Code Structure / Struttura del Codice

The code is object-oriented and heavily commented to explain every step of the scraping and analysis process.
*Il codice è orientato agli oggetti e ampiamente commentato per spiegare ogni passo del processo di scraping e analisi.*
