"""
Load IPL 2024-2025 CSK dataset from PDF and export to JSON for the chatbot.
Run: py -m data.load_ipl_data
"""
import json
import os
import re

# PDF path: same folder as project or from env
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
DEFAULT_PDF_PATH = os.path.join(os.path.expanduser("~"), "Downloads", "IPL_2024_2025_CSK_Complete_Dataset.pdf")
OUTPUT_JSON = os.path.join(SCRIPT_DIR, "ipl_csk_data.json")


def extract_pdf_content(pdf_path: str) -> dict:
    """Extract text and tables from PDF using pdfplumber."""
    try:
        import pdfplumber
    except ImportError:
        raise ImportError("Install pdfplumber: py -m pip install pdfplumber")

    if not os.path.isfile(pdf_path):
        return {"error": f"PDF not found: {pdf_path}", "raw_text": "", "tables": [], "pages": 0}

    all_text = []
    all_tables = []
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                all_text.append(text)
            tables = page.extract_tables()
            for t in tables:
                if t and any(cell for row in t for cell in row):
                    all_tables.append({"page": i + 1, "rows": t})
    full_text = "\n\n".join(all_text) if all_text else ""
    return {
        "raw_text": full_text,
        "tables": all_tables,
        "pages": len(all_text) if all_text else 0,
        "source": pdf_path,
    }


def structure_csk_data(raw_data: dict) -> dict:
    """
    Convert raw PDF extractions into a structured format for the chatbot.
    Handles common IPL/CSK dataset layouts (matches, players, stats).
    """
    if "error" in raw_data:
        return raw_data

    structured = {
        "matches": [],
        "players": [],
        "stats": [],
        "raw_text": raw_data.get("raw_text", "")[:50000],  # limit size for responses
        "tables": raw_data.get("tables", []),
        "summary": f"IPL 2024-2025 CSK dataset: {raw_data.get('pages', 0)} pages, {len(raw_data.get('tables', []))} tables.",
    }

    # Try to parse tables into matches/players if they have recognizable headers
    for tbl in raw_data.get("tables", []):
        rows = tbl.get("rows", [])
        if not rows:
            continue
        header = [str(c).strip().lower() if c else "" for c in rows[0]]
        # Match table type by header keywords
        if any("match" in h or "venue" in h or "date" in h or "vs" in h for h in header):
            for row in rows[1:]:
                if any(c for c in row):
                    structured["matches"].append(dict(zip(header, [str(c).strip() if c else "" for c in row])))
        elif any("player" in h or "name" in h or "runs" in h or "wicket" in h for h in header):
            for row in rows[1:]:
                if any(c for c in row):
                    structured["players"].append(dict(zip(header, [str(c).strip() if c else "" for c in row])))
        else:
            structured["stats"].append({"page": tbl.get("page"), "rows": rows})

    return structured


def main():
    pdf_path = os.environ.get("IPL_PDF_PATH", DEFAULT_PDF_PATH)
    print(f"Reading PDF: {pdf_path}")
    raw = extract_pdf_content(pdf_path)
    if "error" in raw:
        print(raw["error"])
        # Write placeholder so app doesn't fail
        with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
            json.dump({"error": raw["error"], "matches": [], "players": [], "stats": [], "raw_text": "", "tables": []}, f, indent=2)
        return
    data = structure_csk_data(raw)
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Saved to {OUTPUT_JSON}")
    print(f"  Matches: {len(data.get('matches', []))}, Players: {len(data.get('players', []))}, Tables: {len(data.get('tables', []))}")


if __name__ == "__main__":
    main()
