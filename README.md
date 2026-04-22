# 🎬 Buscador de Películas en Python

El objetivo de esta mini kata es programar un buscador de películas inteligente para ayudar a los compañeros de SyP y COM a balancear el ranking de [HB Gradflix prime +](https://teams.cloud.microsoft/l/channel/19%3A2iQyxKJPhFCAJwYYhX5xOyixaXuyW1_uP-o_fIDl8Mk1%40thread.tacv2/General?groupId=3b3f3394-5ef2-4c99-827a-4729f0faa990&tenantId=66102552-ecf2-44f2-aeee-14fa85460e0f).

El cliente indica que el sistema debe utilizar un Keycloak alimentado por el LDAP de Gradiant para el control del acceso de los usuarios, debe utilizar IA para obtener unos criterios de busqueda de la película, obtener el listado de películas de IMDb y Filmaffinity según el criterio establecido y devolver al usuario la mejor coincidencia. El cliente aun no tiene claro como quiere que se consuma, si a través de una API REST o si como un script de Python en local. Como es de esperar, se prevee que aparezcan más requitiso a medida que el cliente tenga tiempo para pensar en esto o vaya cambiando de opinión:)

Para que sea realista, el cliente quiere que el buscador devuelva:

- 2 siguientes mejores películas a mayores si el usuario es de SI, es la habilidad pasiva del área.
- 1 siguientes mejores película a mayores si te llamas Pablo, por estadística o algo así.
- 9 siguientes mejores películas a mayores si te sientas a menos de dos sitios de distancia de la persona que postea el frame, por lo que sea.

El cliente ha estado leyendo sobre calidad de software y quiere que se programe aplicando Clean Code, Arquitectura Hexagonal y TDD.

Finalmente, el cliente quiere que en 30 minutos le hagamos la primera entrega para comprobar el avance del proyecto. Como aun no tiene claro como se va a interactuar con el sistema, validará el avance con tests de componente/aceptación.

---

## 🚀 Instalación

### 1. Instalar `uv`

`uv` es un gestor moderno y rápido de entornos virtuales y dependencias para Python.

#### Linux / macOS

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
````

#### Windows (PowerShell)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verifica la instalación:

```bash
uv --version
```

---

### 2. Clonar el repositorio

```bash
git clone https://github.com/IagoA/clean-architecture.git
cd clean-architecture
```

---

### 3. Instalar las dependencias del proyecto

Desde la raíz del proyecto:

```bash
uv sync
```

Este comando:

- Crea automáticamente un entorno virtual
- Instala las dependencias definidas en `pyproject.toml`

---

## 🧪 Ejecutar los tests

Las pruebas están ubicadas en la carpeta `test`.

Para ejecutar todos los tests usando **pytest**:

```bash
uv run pytest test
```

Para ver un output más detallado:

```bash
uv run pytest test -v
```

---

## 📁 Estructura del proyecto (ejemplo)

```text
.
├── src/
│   ├── users/
│   └── movies/
├── test/
│   ├── users/
│   └── movies/
├── pyproject.toml
├── README.md
└── uv.lock
```
