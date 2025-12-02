# Bloom Email Checker

### Short description

This is a pet-project to understand how works the bloom filter, on email addresses example. This project has two
endpoints:

1. To check an email
2. To add an email
   <br>
   Also I implement filling with random emails, using Faker library and python threads, using no-gil python.

**Key features:**

- Python3.13 no-gil - just to fill default values parallel
- Bloom filter for email address checking

**Install**
Install dependencies and python using packet manager uv(to install uv, use pip install uv):

```shell
uv sync
```

**Starting**

```shell
uv run main.py
```

**Different code usage:**
You can import BloomFilter class to use it anywhere, be noticed that BloomFilter is a singleton object.

