# ⚡ Gestor Contraseñas - Gestor de Credenciales Seguro

**Thor Contraseñas** es una aplicación de escritorio desarrollada en Python para la gestión segura de cuentas y contraseñas. [cite_start]Utiliza cifrado simétrico de grado militar para garantizar que solo el usuario con la clave correcta pueda acceder a la información.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Seguridad](https://img.shields.io/badge/Cifrado-Fernet--AES-green.svg)
![UI](https://img.shields.io/badge/Interfaz-Tkinter-orange.svg)

## 🔐 Seguridad y Cifrado

[cite_start]El sistema se basa en la librería `cryptography`:
* [cite_start]**Cifrado Fernet:** Las contraseñas se almacenan cifradas mediante el estándar AES en modo CBC con una clave de 128 bits.
* [cite_start]**Almacenamiento Local:** Los datos se guardan en una base de datos SQLite local (`base_datos.db`), lo que garantiza que tus credenciales nunca salgan de tu equipo.
* **Persistencia de Clave:** El sistema genera una clave única (`clave.key`) la primera vez que se ejecuta. **Si pierdes este archivo, no podrás recuperar tus contraseñas cifradas.**

## ✨ Funcionalidades

* [cite_start]**Registro de Cuentas:** Guarda nombre de usuario, contraseña y sitio web asociado[cite: 4].
* [cite_start]**Visualización Segura:** Tabla interactiva para gestionar tus credenciales[cite: 4].
* [cite_start]**Buscador Integrado:** Encuentra rápidamente cualquier cuenta por nombre de usuario o sitio web[cite: 4].
* **Copiado Rápido:** Copia tus credenciales con un solo clic para mayor comodidad.

## 🛠️ Instalación

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/TU_USUARIO/thor-contrasenas.git](https://github.com/TU_USUARIO/thor-contrasenas.git)
    cd thor-contrasenas
    ```

2.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Ejecutar la aplicación:**
    ```bash
    python THOR_CONTRASEÑAS.py
    ```

## 📂 Estructura del Proyecto

* [cite_start]`THOR_CONTRASEÑAS.py`: Código fuente con la lógica de cifrado e interfaz gráfica.
* `clave.key`: Archivo generado automáticamente que contiene la clave maestra de cifrado. **¡No lo borres!**
* [cite_start]`base_datos.db`: Base de datos SQLite donde se guardan los registros cifrados[cite: 4].

---
**Desarrollado por Pablo Galván García**
