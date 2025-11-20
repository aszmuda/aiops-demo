# Project Restructuring - Migration Guide

## What Changed

The project has been refactored to separate concerns into **Backend** and **Frontend** components.

## Old Structure

```
aiops-demo/
├── app/
├── README.md
├── run.py
├── pyproject.toml
└── ... (all files in root)
```

## New Structure

```
aiops-demo/
├── backend/              # All existing code moved here
│   ├── app/
│   ├── README.md
│   ├── run.py
│   └── ... (all backend files)
├── frontend/            # New component (planned)
├── README.md            # New: Project overview
└── ... (shared docs)
```

## Impact on Existing Workflows

### ✅ No Code Changes Required

The backend code itself has **not changed**. All functionality remains the same.

### 📁 Changed: Working Directory

**Before:**
```bash
# Commands run from project root
cd aiops-demo
uv sync
uv run python run.py
```

**After:**
```bash
# Commands run from backend directory
cd aiops-demo/backend
uv sync
uv run python run.py
```

### 📄 Changed: Documentation Location

**Before:**
- `README.md` - In root

**After:**
- `README.md` - Project overview (in root)
- `backend/README.md` - Backend-specific docs
- `frontend/README.md` - Frontend docs (planned)

### 🔧 Changed: Configuration Files

**Before:**
```bash
aiops-demo/.env
aiops-demo/pyproject.toml
```

**After:**
```bash
aiops-demo/backend/.env
aiops-demo/backend/pyproject.toml
```

## Migration Steps

### For Developers

1. **Update your working directory:**
   ```bash
   cd /path/to/aiops-demo/backend
   ```

2. **Move your .env file if it exists:**
   ```bash
   # If you had .env in the old root
   mv /path/to/aiops-demo/.env /path/to/aiops-demo/backend/.env
   ```

3. **Update any scripts or automation:**
   - Change paths to point to `backend/` subdirectory
   - Update CI/CD pipelines if applicable

4. **No code changes needed:**
   - All imports work the same
   - All functionality is identical

### For Deployment

1. **Update deployment scripts:**
   ```bash
   # Old
   cd /app
   uv run python run.py
   
   # New
   cd /app/backend
   uv run python run.py
   ```

2. **Update Docker files if using Docker:**
   ```dockerfile
   # Update WORKDIR
   WORKDIR /app/backend
   ```

3. **Update CI/CD:**
   - Change build context to `backend/`
   - Update test commands to run in `backend/`

## What Stayed the Same

### ✅ Backend Code

All Python code is unchanged:
- `app/main.py` - Same endpoints
- `app/llama_integration.py` - Same functionality
- `app/database.py` - Same models
- All other files - Unchanged

### ✅ API Endpoints

All API endpoints remain the same:
- `POST /events`
- `GET /events`
- `GET /events/{id}`
- `GET /conversations/{session_id}`
- `GET /health`

### ✅ Database

- Same SQLite database
- Same schema
- Same file location (relative to backend/)

### ✅ Configuration

- Same environment variables
- Same `.env` format
- Same configuration options

### ✅ Dependencies

- Same Python packages
- Same versions
- Same `pyproject.toml` content

## Benefits of New Structure

### 1. Clear Separation of Concerns

Backend and frontend are clearly separated, making it easier to:
- Work on each component independently
- Deploy components separately
- Scale components independently

### 2. Better Organization

Documentation and code are organized by component:
- Backend docs in `backend/`
- Frontend docs in `frontend/`
- Shared docs in root

### 3. Easier Collaboration

Teams can work on frontend and backend without conflicts:
- Frontend developers work in `frontend/`
- Backend developers work in `backend/`
- Clear ownership boundaries

### 4. Future-Ready

Structure supports future enhancements:
- Multiple frontend implementations
- Mobile apps
- Additional services

### 5. Standard Industry Practice

Follows common patterns for full-stack applications:
- Monorepo structure
- Component isolation
- Clear boundaries

## Quick Reference

### Common Commands

| Task | Old Command | New Command |
|------|-------------|-------------|
| Start server | `uv run python run.py` | `cd backend && uv run python run.py` |
| Install deps | `uv sync` | `cd backend && uv sync` |
| Create .env | `cp env.template .env` | `cd backend && cp env.template .env` |
| Run tests | `pytest` | `cd backend && pytest` |

### File Locations

| File Type | Old Location | New Location |
|-----------|-------------|--------------|
| Python code | `app/` | `backend/app/` |
| Config | `.env` | `backend/.env` |
| Docs | `README.md` | `backend/README.md` |
| Entry point | `run.py` | `backend/run.py` |

### Import Paths

**No changes needed!** All imports work the same:

```python
from app.config import settings
from app.database import EventStore
from app.llama_integration import initialize_agent
```

## Troubleshooting

### Issue: "Module not found" errors

**Solution:** Make sure you're in the `backend/` directory:
```bash
cd backend
uv sync
```

### Issue: "Can't find .env file"

**Solution:** The `.env` file should be in `backend/`, not root:
```bash
cd backend
cp env.template .env
```

### Issue: "Database not found"

**Solution:** Database path is relative to `backend/`:
```bash
# In backend/.env
DATABASE_PATH=./data/event_store.db  # Correct (relative to backend/)
```

### Issue: Old documentation

**Solution:** Backend docs are now in `backend/README.md`:
```bash
# View backend docs
cat backend/README.md
```

## Summary

| Aspect | Status |
|--------|--------|
| Code changes | ✅ None required |
| Functionality | ✅ Unchanged |
| API | ✅ Same endpoints |
| Database | ✅ Compatible |
| Configuration | ✅ Same variables |
| Working directory | ⚠️ Changed to `backend/` |
| Documentation | ⚠️ Moved to `backend/` |

**Bottom Line:** The refactoring is purely organizational. All functionality remains identical. Just remember to work in the `backend/` directory!

## Need Help?

- Check [QUICKSTART.md](./QUICKSTART.md) for setup instructions
- See [PROJECT_STRUCTURE.md](./PROJECT_STRUCTURE.md) for detailed structure
- Review [backend/README.md](./backend/README.md) for backend docs

