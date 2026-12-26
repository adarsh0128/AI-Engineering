uv init backend --no-package --python 3.14.5

uv run main.py

uv add "fastapi[standard]"

[tool.fastapi]
entry-point = "backend.main:app"

uv run fastapi dev

uv add "sqlalchemy[asynio]" asyncpg

uv add alembic

uv run alembic init -t async alembic

uv run alembic revision --autogenerate -m "create user table"
uv run alembic upgrade head

uv add "pwdlib[argon2]"

uv add pyjwt

## DOCKER

docker compose up -d
docker compose ps
docker compose stop
docker compose start

### **Docker + PostgreSQL – All Steps (Short)**

1. Create `compose.yaml`.
2. Configure PostgreSQL image, username, password, database, port (`5434:5432`) and volume.
3. Start container:
   ```bash
   docker compose up -d
   ```
4. Check container:
   ```bash
   docker compose ps
   ```
5. Check logs:
   ```bash
   docker compose logs db
   ```
6. Enter PostgreSQL:
   ```bash
   docker compose exec db psql -U jobtracker -d jobtracker
   ```
7. Check databases and tables:
   ```sql
   \l
   \dt
   ```
8. Create table, insert and fetch data.
9. Exit PostgreSQL:
   ```sql
   \q
   ```
10. Connect FastAPI using SQLAlchemy and database URL.
11. Stop containers:

```bash
docker compose down
```

**Remember the flow:**

`Configure → Start → Check → Logs → Connect → Create Tables → FastAPI Integration → Stop`

### Docker starting issue

Since you're usin'g a Windows laptop with an Intel Core Ultra processor, and you previously faced WSL/Docker issues, let's troubleshoot Docker Desktop step by step.

If you click Docker Desktop and nothing happens, it could be due to a stuck Docker process, WSL2, or a Docker service issue.

## **Step 1: Kill existing Docker processes**

1. Press `Ctrl + Shift + Esc` to open Task Manager.
2. Go to **Processes**.
3. Find and end these processes if running:
   - Docker Desktop
   - Docker Desktop Backend
   - Docker Desktop Service
4. Try opening Docker Desktop again.

## **Step 2: Check WSL status**

Open PowerShell as Administrator and execute:

```powershell
wsl --status
```

Then:

```powershell
wsl -l -v
```

Check whether you see distributions such as:

- Ubuntu
- docker-desktop

## **Step 3: Restart WSL**

Execute these commands one by one:

```powershell
wsl --shutdown
```

Then:

```powershell
net stop com.docker.service
```

If the service is already stopped, that's okay.

Now start it:

```powershell
net start com.docker.service
```

Try opening Docker Desktop again.

## **Step 4: Check Docker service**

1. Press `Win + R`.
2. Type `services.msc`.
3. Find **Docker Desktop Service**.
4. Check its status.
5. If stopped, right-click and select Start.

I checked both screenshots. I found something important.

Docker service is Running

Your Docker installation is not necessarily corrupted. The issue appears to be with launching Docker Desktop or its backend.

### **What I found**

1. `wsl --status` – WSL 2 is configured correctly.
2. `docker-desktop` – Currently stopped. This can be normal when Docker is not running.
3. `net start com.docker.service` – Access denied because your PowerShell wasn't running as Administrator.
4. Your Services screenshot shows **Docker Desktop Service = Running**.

Let's try the following.

## **Step 1: Open PowerShell as Administrator**

1. Press Windows key.
2. Search for PowerShell.
3. Right-click Windows PowerShell.
4. Select **Run as administrator**.

Now execute:

```powershell
wsl --shutdown
```

Then:

```powershell
Restart-Service com.docker.service
```

Wait 10 seconds.

## **Step 2: Launch Docker manually**

In the same PowerShell window, execute:

```powershell
Start-Process "C:\Program Files\Docker\Docker\Docker Desktop.exe"
```

Wait approximately 30–60 seconds.

## **Step 3: Check whether Docker is running**

Execute:

```powershell
Get-Process "*docker*" -ErrorAction SilentlyContinue
```

Then:

```powershell
docker version
```

## **If it still doesn't open**

Run this command and share the output:

```powershell
Get-Service com.docker.service
```

Also check whether the Docker Desktop executable exists:

```powershell
Test-Path "C:\Program Files\Docker\Docker\Docker Desktop.exe"
```

**Important**

Don't reinstall Docker, reset to factory defaults, or delete your WSL distributions yet. Your existing containers, images and database data may be stored there.

**First try Steps 1 and 2.** I want to get your existing Docker installation working without losing any data.

postgress password :- adarsh123
