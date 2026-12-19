
# StockTrack – Inventory Management System

**Name:** Ocana, Kristel Mae M.  
**Subject:** IT 120 – Integrative Programming and Technologies 2  
**Final Project**

## Project Overview

StockTrack is a simple web-based inventory management system that helps users manage products, monitor stock quantities, and identify items that need restocking. The system can be used to manage everyday products commonly found in small grocery stores or households.

For this project, I used Docker to run the web application and its database in separate containers. I also implemented the Repository Pattern to organize the source code and separate database operations from application logic.

## System Features

- Add new products.
- View and search product records.
- Update product information and stock quantities.
- Delete existing products.
- Identify low-stock items.
- Display the total number of products, units in stock, and inventory value.
- Store product records in a PostgreSQL database.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | Web application framework |
| HTML, CSS, JavaScript | User interface |
| PostgreSQL | Database management |
| Docker | Application containerization |
| Docker Compose | Management of multiple containers |
| Git and GitHub | Source code management |

## Prerequisites

Before running the application, make sure the following are available:

- Docker Desktop or Docker Engine
- Docker Compose
- Git
- Web browser
- Internet connection for downloading Docker images and dependencies

## Installation and Setup

### 1. Clone the repository

```cmd
git clone https://github.com/ocanakristel/--IT120-StockTrack.git
cd --IT120-StockTrack
```

### 2. Verify Docker installation

Make sure Docker Desktop is running before executing these commands.

```cmd
docker --version
docker compose version
docker info
```

### 3. Configure environment variables

Create a copy of the provided environment configuration file.

```cmd
copy .env.example .env
notepad .env
```

Replace the example database password with your own alphanumeric password and save the file.

The `.env` file contains private database credentials, which is why it is excluded from the GitHub repository.

### 4. Build the Docker image

```cmd
docker build -t stocktrack-web:1.0 .
```

Check the successfully built image:

```cmd
docker images
```

### 5. Start the application

```cmd
docker compose up --build -d
```

Verify that both containers are running:

```cmd
docker compose ps
```

The application uses two containers:

- `stocktrack-web` – runs the FastAPI web application.
- `stocktrack-db` – runs the PostgreSQL database.

### 6. Access the application

Open the following URL in a web browser:

http://localhost:8000

If port 8000 is unavailable, change `WEB_PORT` in the `.env` file to 8080 and restart the Compose services.

The application and database connection can also be checked through:

http://localhost:8000/health

## System Architecture

```text
Web Browser
     |
     | Port 8000
     |
Web Application Container
     |
     | Docker Network
     |
PostgreSQL Database Container
     |
     |
Persistent Docker Volume
```

The browser accesses the web application through port 8000. The application communicates with PostgreSQL through the Docker network. Product records are stored in the database, and a Docker volume is used to retain the data even when the containers are removed and recreated.

## Software Design Pattern

### Repository Pattern

I used the Repository Pattern because the system mainly performs database operations such as adding, viewing, updating, and deleting product records.

Instead of placing database queries directly inside the application routes, I separated them into a repository file.

The design pattern is implemented in the following files:

- `app/repository.py` – contains the repository interface and database operations.
- `app/main.py` – contains the application routes that call the repository methods.

```text
User Interface
      |
FastAPI Routes
      |
ProductRepository
      |
SQLProductRepository
      |
PostgreSQL Database
```

This approach makes the source code more organized and easier to understand. It also makes database-related changes easier to manage because the SQL operations are separated from the application routes.

However, the pattern introduces an additional layer of code, which may not always be necessary for very small applications.

## Docker Container Management

The following commands are used to manage and monitor the containers.

| Command | Purpose |
|---|---|
| `docker images` | Displays available Docker images |
| `docker ps` | Displays running containers |
| `docker ps -a` | Displays all containers |
| `docker logs stocktrack-web` | Displays application logs |
| `docker stop stocktrack-web` | Stops the web container |
| `docker start stocktrack-web` | Starts the web container |
| `docker rm stocktrack-web` | Removes the stopped web container |
| `docker volume ls` | Displays available Docker volumes |
| `docker compose up -d` | Starts or recreates the services |
| `docker compose down` | Stops and removes the service containers |

To inspect the web container:

```cmd
docker inspect --format "{{.Config.Image}} {{.State.Status}}" stocktrack-web
```

To check the port mapping:

```cmd
docker port stocktrack-web
```

To view the product records directly from PostgreSQL:

```cmd
docker exec stocktrack-db psql -U stocktrack -d stocktrack -c "SELECT * FROM products;"
```

## Data Persistence

The system uses a named Docker volume to store PostgreSQL data.

To test data persistence, I removed the containers using:

```cmd
docker compose down
```

I checked whether the database volume was still available:

```cmd
docker volume ls
```

Afterward, I recreated the containers:

```cmd
docker compose up -d
docker compose ps
```

When I opened the application again, the four remaining product records were still available. This confirmed that the database volume successfully preserved the data even after the containers were removed and recreated.

Avoid using `docker compose down -v` unless the database records are intentionally meant to be deleted.

## System Testing Results

I tested the system using common household products such as rice, bath soap, toothpaste, laundry detergent, and dishwashing liquid.

| Test | Result |
|---|---|
| Adding products | Passed |
| Viewing product records | Passed |
| Searching products by category | Passed |
| Updating product quantities | Passed |
| Deleting products | Passed |
| Low-stock monitoring | Passed |
| Inventory value calculation | Passed |
| Docker image building | Passed |
| Multi-container deployment | Passed |
| Database connectivity | Passed |
| Data persistence | Passed |

After testing, the system retained four product records with a total of 125 units and an inventory value of PHP 10,225.00.

An optional automated testing file is also included in the `tests/` directory. These local tests use SQLite and are separate from the actual PostgreSQL and Docker deployment tests.

To run the optional tests on Windows with Python 3.12 installed:

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```

## Project Structure

```text
StockTrack/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── repository.py
│   └── static/
│       └── index.html
├── docs/
├── tests/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── requirements-test.txt
├── .env.example
├── .gitignore
├── .dockerignore
└── README.md
```

## Advantages and Limitations

Using Docker makes the application easier to set up because the required environment and dependencies are already defined in the Dockerfile and Compose configuration. It also allows the application and database to run separately.

However, Docker requires sufficient computer resources and proper configuration. An internet connection is also needed when downloading images and dependencies for the first time.

StockTrack is intended for classroom demonstration and basic inventory management. It does not currently include user authentication, transaction history, or advanced reporting.

## Learning Experience

Through this project, I gained practical experience in using Docker, building images, managing containers, and connecting a web application to a database.

One of the important things I learned was that removing a container does not necessarily mean losing the stored data, as long as a persistent volume is properly configured.

I also learned how the Repository Pattern helps organize database operations and makes application code easier to maintain.

## GitHub Repository

https://github.com/ocanakristel/--IT120-StockTrack

