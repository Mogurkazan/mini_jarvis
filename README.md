# 🧠 mini_jarvis

**Asistente personal en Python con FastAPI**, diseñado para ayudarte a gestionar tu vida diaria: nutrición, entrenamiento, calendario y más.

---

## ✅ Funcionalidades actuales (MVP)

- 📅 **Gestión de calendario** (pendiente de implementar)
- 🍽️ **Registro de comidas** con cálculo automático de:
  - Calorías
  - Proteínas
  - Carbohidratos
  - Grasas
- 🏋️ **Registro de entrenamientos** con seguimiento por fecha
- 📊 **Consulta diaria** de macros consumidos
- 🔄 API REST lista para escalar a web, móvil o asistentes por voz

---

## 🔧 Tecnologías usadas

- [FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic](https://docs.pydantic.dev/)
- Python 3.11
- Docker (opcional)
- Git

---

## 🗂️ Estructura del proyecto

```
mini_jarvis/
├── app/
│   ├── api/           # Endpoints de FastAPI
│   ├── core/          # Lógica principal
│   ├── models/        # Esquemas Pydantic
│   └── main.py        # Entry point de la API
├── data/              # Logs JSON de comidas y entrenos
├── .env               # Variables de entorno
├── .gitignore
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## 🚀 Cómo iniciar el proyecto

### 1. Clonar el repositorio

```bash
git clone https://github.com/Mogurkazan/mini_jarvis.git
cd mini_jarvis
```

### 2. Crear entorno virtual

```bash
python -m venv venv
.
env\Scripts ctivate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar FastAPI

```bash
uvicorn app.main:app --reload
```

Ir a: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🛠️ Pendiente por implementar

- 🔐 Gestión de usuario y objetivos personales
- 🧮 Lógica de sugerencias nutricionales y ajustes de macros
- 📅 Integración con Google Calendar
- 📱 App frontend o asistente por voz (futuro)

---

## ✍️ Autor

Desarrollado por [@Mogurkazan](https://github.com/Mogurkazan)

---

## 🧩 Licencia

Este proyecto se distribuye bajo la licencia MIT.
