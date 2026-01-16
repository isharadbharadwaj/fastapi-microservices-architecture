# FastAPI Microservices Architecture

A production-ready e-commerce microservices system built with FastAPI, featuring user authentication, product management, and order processing. This project demonstrates a modern microservices architecture with an API Gateway, JWT authentication, and service-to-service communication.

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture Overview](#architecture-overview)
3. [Services and Endpoints](#services-and-endpoints)
4. [Setup Instructions](#setup-instructions)
5. [Docker Files Explained](#docker-files-explained)
6. [Service Flow and Communication](#service-flow-and-communication)
7. [Usage Examples](#usage-examples)

---

## 🎯 Project Overview

This is an **e-commerce microservices system** that allows users to:
- **Register and login** to get authentication tokens
- **Browse and manage products** (view, create products)
- **Place orders** for products
- **View their order history**

The system is built using a **microservices architecture**, meaning instead of one big application, we have multiple small, independent services that work together. Think of it like a restaurant: instead of one chef doing everything, you have a specialist for appetizers, main courses, desserts, etc. Each service has its own job and can work independently.

---

## 🏗️ Architecture Overview

### What is a Microservices Architecture?

Imagine a large company with different departments:
- **HR Department** (Auth Service) - Handles employee registration and login
- **Inventory Department** (Product Service) - Manages products and stock
- **Sales Department** (Order Service) - Processes customer orders
- **Reception Desk** (API Gateway) - Routes visitors to the right department

Each department is independent but works together to serve customers.

### Our System Components

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT (Your Browser/App)                  │
└───────────────────────────┬───────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   API GATEWAY (Port 8000)                    │
│              Entry Point - Routes All Requests               │
└─────┬──────────────┬──────────────┬──────────────┬───────────┘
      │              │              │              │
      ▼              ▼              ▼              ▼
┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
│  AUTH    │  │ PRODUCT  │  │  ORDER   │  │ DATABASE │
│ Service  │  │ Service  │  │ Service  │  │ (PostgreSQL)
│ Port 8001│  │ Port 8002│  │ Port 8003│  │ Port 5433│
└──────────┘  └──────────┘  └──────────┘  └──────────┘
```

### Services Breakdown

1. **API Gateway** (Port 8000)
   - Single entry point for all client requests
   - Routes requests to appropriate services
   - Acts like a receptionist directing visitors

2. **Auth Service** (Port 8001)
   - Handles user registration and login
   - Generates JWT (JSON Web Tokens) for authentication
   - Like a security guard checking IDs

3. **Product Service** (Port 8002)
   - Manages product catalog
   - Tracks product inventory/stock
   - Like a warehouse manager

4. **Order Service** (Port 8003)
   - Processes customer orders
   - Validates products and calculates totals
   - Updates product stock when orders are placed
   - Like a cashier at checkout

5. **Database** (PostgreSQL, Port 5433)
   - Stores all data (users, products, orders)
   - Each service has its own database schema
   - Like filing cabinets for each department

---

## 📡 Services and Endpoints

### Total Endpoints: **9 API Endpoints**

> **📸 API Documentation Screenshots**: This README includes Swagger UI screenshots for all endpoints. These screenshots show real request/response examples from the API documentation interface. Place the screenshot images in the `docs/screenshots/` directory with the following names:
> - `auth-register.png` - User registration endpoint
> - `auth-login.png` - User login endpoint with JWT token
> - `products-list.png` - List all products endpoint
> - `products-create.png` - Create product endpoint
> - `orders-create.png` - Create order endpoint
> - `orders-me.png` - List my orders endpoint

### 1. Auth Service (`/auth/*`)

**Purpose**: User authentication and registration

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| POST | `/auth/register` | Register a new user | ❌ No |
| POST | `/auth/login` | Login and get JWT token | ❌ No |

**Example Request - Register:**
```json
POST /auth/register
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

![Register Endpoint](docs/screenshots/auth-register.png)

*Swagger UI screenshot showing the POST /auth/register endpoint with request body and successful 200 response*

**Example Request - Login:**
```json
POST /auth/login
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Example Response - Login:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

![Login Endpoint](docs/screenshots/auth-login.png)

*Swagger UI screenshot showing the POST /auth/login endpoint with JWT token response. Notice the access_token in the response body.*

---

### 2. Product Service (`/products/*`)

**Purpose**: Product management and inventory

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| GET | `/products/` | List all products | ✅ Yes |
| GET | `/products/{product_id}` | Get single product details | ✅ Yes |
| POST | `/products/` | Create a new product | ✅ Yes |
| POST | `/products/{product_id}/decrement` | Decrease product stock (internal use) | ✅ Yes |

**Example Request - List Products:**
```bash
GET /products/
Headers: Authorization: Bearer <your-token>
```

![List Products Endpoint](docs/screenshots/products-list.png)

*Swagger UI screenshot showing the GET /products/ endpoint with authentication (lock icon visible). Response shows array of products with their details.*

**Example Request - Create Product:**
```json
POST /products/
Headers: Authorization: Bearer <your-token>
{
  "name": "Laptop",
  "description": "High-performance laptop",
  "price": 999.99,
  "stock": 50
}
```

![Create Product Endpoint](docs/screenshots/products-create.png)

*Swagger UI screenshot showing the POST /products/ endpoint with request body and successful creation response. Notice the Authorization header with Bearer token.*

---

### 3. Order Service (`/orders/*`)

**Purpose**: Order processing and management

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| POST | `/orders/` | Create a new order | ✅ Yes |
| GET | `/orders/me` | Get my orders (current user) | ✅ Yes |

**Example Request - Create Order:**
```json
POST /orders/
Headers: Authorization: Bearer <your-token>
{
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    },
    {
      "product_id": 2,
      "quantity": 1
    }
  ]
}
```

![Create Order Endpoint](docs/screenshots/orders-create.png)

*Swagger UI screenshot showing the POST /orders/ endpoint with order items in request body and successful order creation response. The Authorization header with Bearer token is included in the curl command.*

**Example Response:**
```json
{
  "id": 1,
  "user_id": 1,
  "total": 29.98,
  "status": "created",
  "created_at": "2024-01-15T10:30:00Z",
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    }
  ]
}
```

**Example Request - List My Orders:**
```bash
GET /orders/me
Headers: Authorization: Bearer <your-token>
```

![List My Orders Endpoint](docs/screenshots/orders-me.png)

*Swagger UI screenshot showing the GET /orders/me endpoint with successful response containing user's orders. The response shows an array with order details including id, user_id, total, and status.*

---

## 🚀 Setup Instructions

### Prerequisites

Before starting, ensure you have installed:
- **Docker** (version 20.10 or higher)
- **Docker Compose** (version 2.0 or higher)
- **Git** (to clone the repository)

### Step-by-Step Setup

#### 1. Clone the Repository

```bash
git clone <repository-url>
cd fastapi-microservices-architecture
```

#### 2. Create Environment File

Create a `.env` file in the root directory with the following variables:

```env
# Database Configuration
POSTGRES_USER=postgres
POSTGRES_PASSWORD=Test105*

# JWT Configuration
JWT_SECRET=your-super-secret-key-change-in-production
JWT_ALGORITHM=HS256

# Service Ports
AUTH_PORT=8001
PRODUCT_PORT=8002
ORDER_PORT=8003
GATEWAY_PORT=8000

# Database URLs (for each service)
AUTH_DATABASE_URL=postgresql+psycopg2://postgres:Test105*@db:5432/auth_db
PRODUCT_DATABASE_URL=postgresql+psycopg2://postgres:Test105*@db:5432/product_db
ORDER_DATABASE_URL=postgresql+psycopg2://postgres:Test105*@db:5432/order_db
```

#### 3. Build and Start All Services

**Build all Docker images:**
```bash
docker compose build
```

This command:
- Reads `docker-compose.yml`
- Builds Docker images for each service
- Installs all dependencies
- Prepares containers for running

**Start all services:**
```bash
docker compose up -d
```

The `-d` flag runs services in the background (detached mode).

**What happens:**
1. PostgreSQL database starts first
2. Auth, Product, and Order services start (they wait for database)
3. API Gateway starts last (it waits for all services)

#### 4. Verify Services are Running

```bash
docker compose ps
```

You should see all 5 services running:
- `db` (database)
- `auth` (auth service)
- `product` (product service)
- `order` (order service)
- `gateway` (API gateway)

#### 5. Check Service Health

```bash
# Check API Gateway
curl http://localhost:8000/

# Check Auth Service (directly)
curl http://localhost:8001/

# Check Product Service (directly)
curl http://localhost:8002/

# Check Order Service (directly)
curl http://localhost:8003/
```

### Common Docker Commands

| Command | Purpose | When to Use |
|---------|---------|-------------|
| `docker compose build` | Build Docker images | After changing code or dependencies |
| `docker compose up -d` | Start all services | To start the entire system |
| `docker compose down` | Stop all services | To shut down everything |
| `docker compose restart <service>` | Restart a specific service | After code changes to one service |
| `docker compose logs <service>` | View service logs | To debug issues |
| `docker compose ps` | List running services | To check service status |
| `docker compose exec <service> bash` | Access service container | To debug inside container |

### Rebuilding After Code Changes

If you modify code or dependencies:

```bash
# Rebuild specific service
docker compose build product

# Rebuild and restart
docker compose up -d --build product
```

---

## 🐳 Docker Files Explained

### What is Docker?

Think of Docker like shipping containers:
- **Docker Image** = A blueprint/template (like a cookie cutter)
- **Docker Container** = The actual running instance (like a cookie made from the cutter)
- **Dockerfile** = Instructions to build the image (like a recipe)

### 1. Auth Service Dockerfile

**Location**: `auth-service/Dockerfile`

```dockerfile
FROM python:3.11-slim          # Start with Python 3.11 base image (lightweight)
WORKDIR /app                   # Set working directory inside container
COPY requirements.txt .        # Copy dependency list
RUN pip install --no-cache-dir -r requirements.txt  # Install Python packages
COPY ./app /app/app            # Copy application code
ENV PYTHONUNBUFFERED=1         # Ensure Python output is shown immediately
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001", "--reload"]
                              # Start the FastAPI server on port 8001
```

**What it does:**
- Creates a container with Python 3.11
- Installs all required packages (FastAPI, SQLAlchemy, etc.)
- Copies the application code
- Starts the FastAPI server on port 8001
- `--reload` enables auto-reload during development

**Role**: Handles user authentication and JWT token generation

---

### 2. Product Service Dockerfile

**Location**: `product-service/Dockerfile`

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY ./app /app/app
ENV PYTHONUNBUFFERED=1
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002", "--reload"]
```

**What it does:**
- Same structure as Auth Service
- Runs on port 8002
- Includes JWT authentication libraries

**Role**: Manages product catalog and inventory

---

### 3. Order Service Dockerfile

**Location**: `order-service/Dockerfile`

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY ./app /app/app
ENV PYTHONUNBUFFERED=1
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8003", "--reload"]
```

**What it does:**
- Same structure as other services
- Runs on port 8003
- Includes HTTP client library (httpx) for calling Product Service

**Role**: Processes orders and coordinates with Product Service

---

### 4. API Gateway Dockerfile

**Location**: `api-gateway/Dockerfile`

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY ./app /app/app              # Note: No requirements.txt, installs directly
RUN pip install --no-cache-dir fastapi uvicorn httpx
ENV PYTHONUNBUFFERED=1
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

**What it does:**
- Minimal setup (only needs FastAPI and HTTP client)
- Runs on port 8000 (the main entry point)
- Acts as a proxy/router

**Role**: Routes all incoming requests to appropriate services

---

### 5. Docker Compose File

**Location**: `docker-compose.yml`

**What it does:**
- Defines all services in one file
- Sets up networking between services
- Configures environment variables
- Manages service dependencies (startup order)
- Sets up database volumes (persistent storage)

**Key Sections:**

```yaml
services:
  db:                    # PostgreSQL database
    image: postgres:15   # Use official PostgreSQL image
    # ... database config ...
  
  auth:                  # Auth Service
    build: ./auth-service  # Build from auth-service directory
    depends_on:          # Wait for database before starting
      - db
    # ... service config ...
```

**Service Dependencies:**
- `auth`, `product`, `order` → depend on `db` (database)
- `gateway` → depends on `auth`, `product`, `order` (all services)

This ensures proper startup order!

---

## 🔄 Service Flow and Communication

### Request Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER MAKES REQUEST                            │
│              (Browser/Postman/Mobile App)                        │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ HTTP Request
                            │ (e.g., POST /orders/)
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                    API GATEWAY (Port 8000)                       │
│  • Receives all requests                                        │
│  • Routes based on URL path                                      │
│  • Forwards headers (including Authorization)                   │
│  • Returns response to client                                   │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ Routes to appropriate service
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│ AUTH SERVICE │   │ PRODUCT      │   │ ORDER        │
│              │   │ SERVICE      │   │ SERVICE      │
│ • Register   │   │ • List       │   │ • Create     │
│ • Login      │   │ • Get        │   │ • View My    │
│              │   │ • Create     │   │   Orders     │
└──────┬───────┘   └──────┬───────┘   └──────┬───────┘
       │                  │                  │
       │                  │                  │
       ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────────┐
│              POSTGRESQL DATABASE (Port 5433)                     │
│  • auth_db    - Stores users                                    │
│  • product_db - Stores products                                 │
│  • order_db   - Stores orders                                   │
└─────────────────────────────────────────────────────────────────┘
```

### Detailed Request Examples

#### Example 1: User Registration Flow

```
1. Client → POST /auth/register
   └─> API Gateway receives request
       └─> Routes to Auth Service
           └─> Auth Service:
               • Validates email doesn't exist
               • Hashes password
               • Saves user to auth_db
               • Returns user data
           └─> Response flows back through Gateway
               └─> Client receives user info
```

#### Example 2: User Login Flow

```
1. Client → POST /auth/login
   └─> API Gateway → Auth Service
       └─> Auth Service:
           • Validates credentials
           • Generates JWT token
           • Returns token
       └─> Client receives: { "access_token": "..." }
```

#### Example 3: Creating an Order (Complex Flow)

```
1. Client → POST /orders/ (with Authorization header)
   └─> API Gateway → Order Service
       └─> Order Service:
           ├─> Validates JWT token
           ├─> For each product in order:
           │   ├─> Calls Product Service: GET /products/{id}
           │   │   └─> Product Service validates token
           │   │   └─> Returns product details
           │   └─> Checks stock availability
           │
           ├─> Calculates total price
           ├─> Creates order in order_db
           │
           ├─> For each product:
           │   ├─> Calls Product Service: POST /products/{id}/decrement
           │   │   └─> Product Service reduces stock
           │   └─> Creates order items
           │
           └─> Returns order confirmation
```

**Visual Flow:**
```
Client
  │
  ├─> Gateway
      │
      └─> Order Service
          │
          ├─> Product Service (GET product details)
          │   └─> Database (read product)
          │
          ├─> Database (create order)
          │
          └─> Product Service (decrement stock)
              └─> Database (update stock)
```

### Service-to-Service Communication

**How Order Service calls Product Service:**

```python
# Order Service code
headers = {"Authorization": f"Bearer {token}"}
response = httpx.get(
    f"{PRODUCT_SERVICE_URL}/products/{product_id}",
    headers=headers
)
```

**Key Points:**
- Order Service uses the **same JWT token** from the client
- Passes it in the `Authorization` header
- Product Service validates the token before responding
- This is called **token propagation**

### Authentication Flow

```
┌─────────┐
│ Client  │
└────┬────┘
     │ 1. POST /auth/login
     ▼
┌─────────┐
│ Gateway │
└────┬────┘
     │
     ▼
┌─────────┐     2. Validate credentials
│  Auth   │ ──────────────────┐
│ Service │                   │
└────┬────┘                   │
     │ 3. Generate JWT        │
     │    {                   │
     │      "id": 1,          │
     │      "email": "..."    │
     │    }                   │
     ▼                        │
┌─────────┐                   │
│ Client  │ ◄─────────────────┘
└────┬────┘
     │ 4. Use token in subsequent requests
     │    Authorization: Bearer <token>
     ▼
┌─────────┐
│ Gateway │
└────┬────┘
     │
     ▼
┌─────────┐     5. Validate token
│ Product │ ──────────────────┐
│ Service │                   │
└────┬────┘                   │
     │ 6. Process request     │
     │                        │
     ▼                        │
┌─────────┐                   │
│ Client   │ ◄────────────────┘
└──────────┘
```

---

## 💡 Usage Examples

> **💡 Tip**: For visual reference, see the Swagger UI screenshots in the endpoint sections above. You can also access the interactive API documentation at:
> - Auth Service: http://localhost:8001/docs
> - Product Service: http://localhost:8002/docs  
> - Order Service: http://localhost:8003/docs
> - API Gateway: http://localhost:8000/docs (if enabled)

### Complete Workflow Example

#### Step 1: Register a User

```bash
curl -X POST 'http://localhost:8000/auth/register' \
  -H 'Content-Type: application/json' \
  -d '{
    "email": "john@example.com",
    "password": "securepass123"
  }'
```

**Response:**
```json
{
  "id": 1,
  "email": "john@example.com",
  "created_at": "2024-01-15T10:00:00Z"
}
```

#### Step 2: Login to Get Token

```bash
curl -X POST 'http://localhost:8000/auth/login' \
  -H 'Content-Type: application/json' \
  -d '{
    "email": "john@example.com",
    "password": "securepass123"
  }'
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Save the token:**
```bash
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

#### Step 3: List Products

```bash
curl -X GET 'http://localhost:8000/products/' \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Widget",
    "description": "A useful widget",
    "price": 9.99,
    "stock": 100
  },
  {
    "id": 2,
    "name": "Gadget",
    "description": "A fancy gadget",
    "price": 19.99,
    "stock": 50
  }
]
```

#### Step 4: Create an Order

```bash
curl -X POST 'http://localhost:8000/orders/' \
  -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{
    "items": [
      {
        "product_id": 1,
        "quantity": 2
      }
    ]
  }'
```

**Response:**
```json
{
  "id": 1,
  "user_id": 1,
  "total": 19.98,
  "status": "created",
  "created_at": "2024-01-15T10:30:00Z"
}
```

#### Step 5: View My Orders

```bash
curl -X GET 'http://localhost:8000/orders/me' \
  -H "Authorization: Bearer $TOKEN"
```

---

## 🔧 Troubleshooting

### Services Won't Start

```bash
# Check logs
docker compose logs

# Check specific service
docker compose logs product

# Restart a service
docker compose restart product
```

### Database Connection Issues

```bash
# Check if database is running
docker compose ps db

# View database logs
docker compose logs db
```

### Port Already in Use

If you get "port already in use" error:

1. Change ports in `.env` file
2. Or stop the service using the port:
   ```bash
   # Find what's using port 8000
   sudo lsof -i :8000
   
   # Kill the process
   kill -9 <PID>
   ```

---

## 📊 Architecture Benefits

### Why Microservices?

1. **Scalability**: Scale each service independently
   - If orders spike, only scale Order Service
   - Don't need to scale everything

2. **Technology Flexibility**: Each service can use different tech
   - Auth Service: Python/FastAPI
   - Product Service: Could be Node.js
   - Order Service: Could be Go

3. **Fault Isolation**: If one service fails, others keep working
   - Product Service down? Auth still works
   - Can't place orders, but can still login

4. **Team Independence**: Different teams can work on different services
   - Auth team works on Auth Service
   - Product team works on Product Service
   - No conflicts!

5. **Easier Deployment**: Deploy services independently
   - Fix a bug in Product Service? Only redeploy that one

---

## 🔐 Security Features

1. **JWT Authentication**: Secure token-based authentication
2. **Password Hashing**: Passwords are never stored in plain text
3. **Service-to-Service Auth**: Services validate tokens when communicating
4. **API Gateway**: Single entry point for security policies

---

## 📝 Summary

This microservices architecture demonstrates:

- ✅ **4 Independent Services** (Auth, Product, Order, Gateway)
- ✅ **9 API Endpoints** total
- ✅ **JWT Authentication** across all protected endpoints
- ✅ **Service-to-Service Communication** with token propagation
- ✅ **Docker Containerization** for easy deployment
- ✅ **PostgreSQL Database** for data persistence
- ✅ **API Gateway Pattern** for unified access

**Perfect for learning microservices architecture, FastAPI, Docker, and modern API design!**

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Docker Documentation](https://docs.docker.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [JWT.io](https://jwt.io/) - JWT token decoder

---

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

---

## 👨‍💻 About the Author

This project was created with ❤️ to help developers learn and implement microservices architecture using FastAPI.

**Connect with me:**
- 📝 [Medium](https://medium.com/@isharadbharadwaj) - Read my articles on software development and architecture
- 💼 [LinkedIn](https://linkedin.com/in/isharadbharadwaj) - Let's connect and share ideas

**⭐ Star this repository if you found it helpful!**

If this project helped you learn microservices, FastAPI, or Docker, please consider giving it a star ⭐. Your support motivates me to create more educational content and open-source projects. Thank you! 🙏

---

## 📄 License

See LICENSE file for details.
