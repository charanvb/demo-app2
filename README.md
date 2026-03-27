# Charan-Ekart - Professional E-Commerce Platform

A modern, lightweight e-commerce application built with Flask, featuring a clean Flipkart/Amazon-inspired design.

## Features

- 📦 **10+ Products** - Pre-loaded product catalog with real images
- 🛒 **Shopping Cart** - Add/remove products, real-time cart updates
- 👤 **User Authentication** - Registration and login system
- 💳 **Payment Processing** - Mock payment gateway integration
- 💰 **INR Pricing** - Indian Rupee currency support
- 📱 **Responsive Design** - Mobile-friendly interface
- ⚡ **Lightweight** - Minimal dependencies, fast loading
- 🐳 **Docker Ready** - Easy deployment with Docker

## Project Structure

```
charan-ekart/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose setup
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── shop.html
│   ├── cart.html
│   ├── login.html
│   └── register.html
└── static/               # CSS and assets
    └── style.css
```

## Installation

### Local Development

1. **Clone or download the project**

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

4. **Access the application**
- Open http://localhost:5000 in your browser

### Demo Credentials

- **Username**: user1
- **Password**: pass123

## Docker Deployment

### Using Docker Compose (Recommended)

1. **Build and run**
```bash
docker-compose up -d
```

2. **Access the application**
- Open http://localhost:5000 in your browser

3. **Stop the application**
```bash
docker-compose down
```

### Using Docker CLI

1. **Build Docker image**
```bash
docker build -t charan-ekart .
```

2. **Run the container**
```bash
docker run -p 5000:5000 -d --name charan-ekart charan-ekart
```

3. **Access the application**
- Open http://localhost:5000 in your browser

4. **Stop the container**
```bash
docker stop charan-ekart
docker rm charan-ekart
```

## Technology Stack

- **Backend**: Python Flask 3.0.0
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Database**: In-Memory (Python Dictionaries)
- **Deployment**: Docker & Docker Compose
- **Currency**: Indian Rupees (₹)

## Features Overview

### User Management
- Register new accounts
- Secure login system
- Session-based authentication

### Product Catalog
- Browse 10+ products
- Product details with pricing
- Real product images via Unsplash CDN

### Shopping Cart
- Add/remove products
- Real-time cart updates
- Tax calculation (10%)
- Order summary

### Payment
- Mock payment processing
- Payment confirmation
- Error handling

## API Endpoints

- `GET /` - Home page
- `GET/POST /register` - User registration
- `GET/POST /login` - User login
- `GET /logout` - User logout
- `GET /shop` - Product listing
- `GET /products` - Products JSON API
- `POST /api/cart/add` - Add to cart
- `GET /cart` - View cart
- `POST /api/payment` - Process payment

## Performance Optimizations

✅ Minimal CSS (no heavy frameworks)
✅ Lightweight JavaScript (no jQuery/React)
✅ Optimized images from CDN
✅ Fast Docker image (python:3.9-slim)
✅ Responsive grid layouts
✅ Efficient caching strategies

## Browser Support

- Chrome/Chromium (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please refer to the code comments or contact the developer.
