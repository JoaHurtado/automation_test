# Proyecto de Automatización - Front y Back

Este proyecto contiene **tests automatizados** para pruebas de automatización en las siguientes URLs:

1. **Automatización Front (UI)**  
   https://the-internet.herokuapp.com/

2. **Automatización API (Back)**  
   https://petstore.swagger.io/

---

## Estructura del proyecto

automation_test/
├── front/
│   ├── pages/
│   ├── utils/
│   └── tests/
├── back/
│   ├── utils/
│   └── tests/
├── requirements.txt
├── .gitignore
└── README.md

---

## Requisitos

- Python 3.13 o superior
- Librerías utilizadas:
  - selenium
  - pytest
  - requests

---

## Instalación de dependencias

Para instalar todas las dependencias del proyecto, ejecutar:

```bash
pip install -r requirements.txt

cd automation_test
python -m pytest front/tests/ -v

cd automation_test
python -m pytest back/tests/ -v



