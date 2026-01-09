# 📇 Contact Analyzer – Python (Mini CRM)

A Python mini-project that analyzes a list of contacts (list of dictionaries) and generates useful summary statistics.

This project demonstrates problem-solving skills, data processing using dictionaries/lists, basic validation, and clean code structure.

---

## 🚀 Features

- Counts total contacts
- Counts contacts by country
- Validates emails (simple validation: contains `@` and `.`)
- Creates a list of unique names (order preserved)
- Detects the top country by number of contacts

---

## 🧠 Example

Input contacts (sample):

```python
contactos = [
  {"nombre": "Ana", "pais": "Chile", "email": "ana@gmail.com"},
  {"nombre": "Maxi", "pais": "Argentina", "email": "maxi@mail.com"},
  {"nombre": "Ana", "pais": "Chile", "email": "ana@gmail.com"},
  {"nombre": "Luis", "pais": "Chile", "email": "luisgmail.com"},
  {"nombre": "Sofi", "pais": "Peru", "email": "sofi@outlook.com"},
  {"nombre": "Juan", "pais": "Argentina", "email": "juan@empresa"},
]
