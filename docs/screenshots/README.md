# API Documentation Screenshots

This directory contains Swagger UI screenshots of all API endpoints.

## Screenshot Files

- `auth-register.png` - POST /auth/register endpoint showing user registration
- `auth-login.png` - POST /auth/login endpoint showing JWT token response
- `products-list.png` - GET /products/ endpoint showing list of products with authentication
- `products-create.png` - POST /products/ endpoint showing product creation
- `orders-create.png` - POST /orders/ endpoint showing order creation with items
- `orders-me.png` - GET /orders/me endpoint showing user's order history

## How to Take Screenshots

1. Start all services: `docker compose up -d`
2. Access Swagger UI at:
   - Auth Service: http://localhost:8001/docs
   - Product Service: http://localhost:8002/docs
   - Order Service: http://localhost:8003/docs
3. Execute each endpoint with example data
4. Take screenshots showing:
   - Request body
   - Execute button
   - Response (200 status)
   - Response body with data

## Screenshot Requirements

- Include the full Swagger UI interface
- Show request body/parameters
- Show successful response (200 status code)
- Include response body with actual data
- For authenticated endpoints, show the Authorization header in curl command

