# Live auction API

REST и WebSocket сервис живого аукциона: пользователи выставляют лоты и делают ставки, участники видят новые ставки в реальном времени.

## How to run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
fastapi dev app/main.py
pytest
```

<!-- lab 22 instructions below -->
