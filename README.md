# 🚀 Django In-Memory Cache (LocMemCache)

![Django](https://img.shields.io/badge/Django-Framework-green)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Cache](https://img.shields.io/badge/Cache-LocMemCache-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

A simple Django project demonstrating **In-Memory Caching using LocMemCache**, designed for learning performance optimization and caching concepts in Django.

---

## 📌 Project Overview

This project demonstrates how Django’s **LocMemCache** works by storing frequently used data in **RAM (memory)** instead of repeatedly querying the database.

It helps to:
- Reduce database load
- Improve response time
- Understand Django caching system
- Practice backend optimization techniques

---

## ⚡ What is LocMemCache?

**LocMemCache** is Django’s built-in in-memory caching system.

### Key Characteristics:
- Stored in RAM (memory)
- Extremely fast ⚡
- Not shared between processes
- Data is lost when server restarts

---

🎯 Features
⚡ High-speed in-memory caching
🧠 Reduces database queries
⚙️ Easy Django configuration
🧪 Ideal for testing caching logic
🔄 Auto-clears on server restart
📊 Improves API performance

🧪 How It Works
1.User requests data
2.Django checks cache
3.If found → returns from memory (fast ⚡)
4.If not found → fetch from DB and store in cache
5.Next request → served from cache

📦 Use Cases
🚀 Performance Optimization

Cache heavy database queries or API responses.

🧪 Development Testing

Test caching behavior without Redis or Memcached.

📊 Reduce Database Load

Avoid repeated ORM queries.

⚡ Temporary Data Storage

Store short-lived computed results.

## ⚙️ Cache Configuration

Add this in your `settings.py`:

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "django-cache",
    }
}
