# Playwright Automation Test - Odoo Maggio

Automation test suite untuk sistem Odoo Maggio menggunakan Playwright Python + pytest.

## Tech Stack
- Python 3.11
- Playwright
- pytest
- Page Object Model (POM)

## Struktur Project
pages/          → Page Object Model classes
tests/          → Test files
conftest.py     → pytest configuration

## Test Cases
| No | Test | Status |
|----|------|--------|
| TC01 | Export Stock On Hand per creator (Septa) | ✅ |
| TC02 | Export Specific Inventory Report per toko (PKYN) | ✅ |

## Cara Jalanin
```bash
pip install pytest-playwright
playwright install chromium
pytest tests/ -v --headed --slowmo 1000
```

## Catatan
Test ini dijalankan dengan `--slowmo 1000` karena server Odoo Msaggio memerlukan waktu loading yang lebih lama untuk query data inventory.