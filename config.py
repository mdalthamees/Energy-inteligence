from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
class Config:
    SECRET_KEY = 'change-this-local-development-key'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    UPLOAD_FOLDER = BASE_DIR / 'data' / 'uploads'
    PROCESSED_FOLDER = BASE_DIR / 'data' / 'processed'
    SAMPLE_FILE = BASE_DIR / 'data' / 'sample' / 'synthetic_energy_demo.csv'
    ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}
