# Demonstration and evidence checklist

Record only after the Compose services run successfully. Do not fabricate screenshots or results. Hide `.env`, passwords and private GitHub account details.

| Screenshot | Actual evidence to capture |
|---|---|
| 01 | `docker --version` and `docker compose version` |
| 02 | Successful `docker build -t stocktrack-web:1.0 .` and `docker images` |
| 03 | `docker compose up --build -d` and `docker compose ps` showing 2 services |
| 04 | `docker port stocktrack-web` and browser showing app |
| 05 | Browser product created, edited to low stock, and searched |
| 06 | Repository interface and SQL implementation in `app/repository.py`; route calling repository in `app/main.py` |
| 07 | Database SELECT confirms matching browser record |
| 08 | Docker logs, formatted inspect and `docker volume ls` |
| 09 | `docker stop`, `docker start`, `docker rm`, Compose recreation |
| 10 | `docker compose down`, `docker compose up -d`, and same record after restart |
| 11 | GitHub repository including README and both Docker files; `.env` absent |

## Video walkthrough (about 7–10 minutes)

1. Introduce the group members and StockTrack. Explain its purpose and features.
2. Explain the Repository Pattern. In the architecture diagram: browser -> routes -> interface -> SQL implementation -> PostgreSQL. Show `ProductRepository`, `SQLProductRepository.add`, and the `add` route in `main.py`. Explain parameterized SQL and why this keeps database access out of API endpoints.
3. Demonstrate creating a product, searching, updating its stock, and deleting a separate product. Show the status and metrics. Explain that route methods call the repository to persist changes.
4. Explain containerization: containers share a host kernel while using isolated processes and packaged dependencies; VMs usually run a full guest OS. Docker's client sends requests to Docker Engine's daemon, which manages images and containers. Registries distribute images, such as the Python and PostgreSQL base images.
5. Open Dockerfile and explain base image, WORKDIR, dependency installation, source copy, non-root user, EXPOSE and CMD. Explain `EXPOSE` describes the container port; Compose `ports` publishes it to the host. Build the image and show `docker images`.
6. Open `compose.yaml`: web and database services, environment variables (do not reveal actual secret), host port, database health check, network service name `db` and named volume. Run Compose and show both running containers and mapped port; access the browser.
7. Run the database SELECT and compare the saved record to the browser. Show logs and formatted inspect. Stop, start, stop, remove and recreate web container, explaining what each does. Bring both services down and back up, then show the record persisted in the volume.
8. Explain advantages (repeatable environment, isolated dependencies, portable packaging, CI/CD automation and service separation) and limitations (initial setup, image size, resource usage, security updates and volume backups). Explain that the Repository Pattern makes changes easier but adds a layer and cannot remove database-specific concerns.
9. Conclude and show the repository README. Upload the video to YouTube with Public or Unlisted visibility. Verify the link in an incognito/private window.

## Results table to fill after testing

| Test | Expected | Actual | Screenshot |
|---|---|---|---|
| Build image | Successful build | Pending | |
| Compose start | 2 running services | Pending | |
| Port mapping | Web loads via localhost | Pending | |
| CRUD + validation | Correct product changes and validation | Pending | |
| PostgreSQL communication | SELECT returns UI record | Pending | |
| Stop/start/remove | Lifecycle operations successful | Pending | |
| Persistence | Product survives down/up | Pending | |
| Clean setup | README works in separate environment | Pending | |

Add group details, real results and this evidence to the PDF documentation before submission. Submit source code, both Docker configs, finalized PDF, screenshots, GitHub link and YouTube link; not the actual video file.
