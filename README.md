**INTRODUCCIÓN**


Este proyecto se desarrolló para el tercer parcial de nuestra de programación, en el cual, usaremos las herramientas aprendidas y usadas a lo largo del semestre.
Para este proyecto decidimos crear una calculadora de edad humana para nuestras mascotitas, (en este caso y para fines prácticos, solo gatitos y perritos). En donde podrán interactuar mediante la interfaz de Streamlit, poniendo la edad real de su mascota y les dará de resultado la edad humana aproximada que debería tener. Sin más contexto, comencemos con la explicación paso a paso del cómo se creo este proyecto.

**PROCESO**


Una vez decidido el proyecto y el tema que íbamos a trabajar, comenzamos a trabajar en el código. Para esto le solicitamos el apoyo a *Gemini]* 
le explicamos nuestra dinámica (también nuestra intención de usar Streamlit y Visual Studio Code) y le pedimos que nos fuera dando parte por parte el código, esto para poder comprobar su funcionamiento detalladamente, y en caso de algún error, poderlo encontrar más rápido ya que sería menor contenido.


<img width="482" height="425" alt="Captura de pantalla 2026-12-03 a la(s) 9 46 48 a m" src="https://github.com/user-attachments/assets/7967371b-46b0-46e2-839d-0c9872f4eff0" />

<img width="322" height="181" alt="Captura de pantalla 2026-12-03 a la(s) 9 47 28 a m" src="https://github.com/user-attachments/assets/4387c491-f7a6-4fc6-a210-d8dc8176c127" />





**Ejemplo de cómo Gemini nos fue dando el código**

<img width="594" height="705" alt="Captura de pantalla 2026-12-03 a la(s) 9 31 57 a m" src="https://github.com/user-attachments/assets/b0325875-058b-43a9-b145-3d836db238cc" />



Como se puede observar, el código lo divide en dos partes, una para pasarlo nuestra terminal y el otro para poder pasarlo a Visual Studio Code, y así mismo paso por paso, lo fuimos pasando, como se puede ver a continuación: 

<img width="716" height="442" alt="Captura de pantalla 2026-12-03 a la(s) 9 38 14 a m" src="https://github.com/user-attachments/assets/f7997b83-0cce-4b52-8b43-984657e1be4b" />


*aquí el código en terminal*



<img width="617" height="383" alt="Captura de pantalla 2026-12-03 a la(s) 9 38 56 a m" src="https://github.com/user-attachments/assets/3c76251c-ce0b-4ec2-8fa6-50ca02d93912" />



*aquí en Visual Studio Code* 



**AVANCES**

Ya con el código desglosado procedemos a comprobar cada parte

<img width="559" height="247" alt="Captura de pantalla 2026-12-03 a la(s) 9 44 05 a m" src="https://github.com/user-attachments/assets/d3e02920-4b75-45d2-8fdf-34fe54ba09e9" />


Aquí en la parte de la calculadora para los gatitos es más sencillo, ya que realmente para ellos, no importa la la raza ni tampoco el peso, ya que no hay mucha diferencia entre si realmente.

<img width="635" height="783" alt="Captura de pantalla 2026-12-03 a la(s) 8 39 22 p m" src="https://github.com/user-attachments/assets/e05d82e4-756f-4308-9dc2-1b08f9338f96" />



Por otra parte, y cómo se puede mostrar en el desarrollo del código, para los perritos es un poco más complejo ya que pare ellos si importa el tipo de raza (específicamente el tamaño en peso) ya que mientras mas grande sea, más rápido envejece. Por lo tanto esta parte del código es más larga. 


**A CONTINUACIÓN, EL CÓDIGO COMPLETO**



rom typing import Literal

TipoMascota = Literal["perro", "gato"]
TamanoPerro = Literal["pequeno", "mediano", "grande"]

FACTORES_PERRO_ADULTO: dict[TamanoPerro, float] = {
    "pequeno": 4.0,
    "mediano": 5.0,
    "grande": 6.5,
}


def edad_a_anios_totales(anios: int, meses: int) -> float:
    """Convierte años y meses en una edad decimal en años."""
    if anios < 0 or meses < 0:
        raise ValueError("La edad y los meses no pueden ser negativos.")
    if meses >= 12:
        raise ValueError("Los meses deben estar entre 0 y 11.")
    return float(anios) + (float(meses) / 12.0) 


def calcular_edad_humana_gato(edad_anios: float) -> float:
    """Estima la edad humana de un gato a partir de su edad en años."""
    if edad_anios < 0:
        raise ValueError("La edad no puede ser negativa.")
    if edad_anios == 0:
        return 0.0
    if edad_anios <= 1.0:
        return edad_anios * 15.0
    if edad_anios <= 2.0:
        return 15.0 + (edad_anios - 1.0) * 9.0
    return 24.0 + (edad_anios - 2.0) * 4.0


def calcular_edad_humana_perro(
    edad_anios: float,
    tamano: TamanoPerro = "mediano",
) -> float:
    """Estima la edad humana de un perro según su edad en años y tamaño."""
    if edad_anios < 0:
        raise ValueError("La edad no puede ser negativa.")
    if tamano not in FACTORES_PERRO_ADULTO:
        raise ValueError("Tamaño de perro no válido.")
    if edad_anios == 0:
        return 0.0
    if edad_anios <= 1.0:
        return edad_anios * 15.0
    if edad_anios <= 2.0:
        return 15.0 + (edad_anios - 1.0) * 9.0
    return 24.0 + (edad_anios - 2.0) * FACTORES_PERRO_ADULTO[tamano]

def calcular_edad_humana(
    mascota: TipoMascota,
    anios: int,
    meses: int = 0,
    tamano: TamanoPerro = "mediano",
) -> float:
    """Punto de entrada único para calcular la edad humana de perro o gato."""
    edad_total = edad_a_anios_totales(anios, meses)
    if mascota == "gato":
        return calcular_edad_humana_gato(edad_total)
    if mascota == "perro":
        return calcular_edad_humana_perro(edad_total, tamano)
    raise ValueError("Tipo de mascota no soportado.")

def obtener_etapa_vida(edad_humana: float) -> str:
    """Clasifica la etapa de vida aproximada según la edad humana estimada."""
    if edad_humana < 0:
        raise ValueError("La edad humana no puede ser negativa.")
    if edad_humana < 18.0:
        return "Joven / en crecimiento"
    if edad_humana < 45.0:
        return "Adulto joven"
    if edad_humana < 65.0:
        return "Adulto maduro"
    return "Senior / adulto mayor"  





    A continuación se muestran los controles y características gráficas que tendrá en la interfaz en Streamlit:

    

    <img width="568" height="287" alt="Captura de pantalla 2026-12-03 a la(s) 9 12 06 p m" src="https://github.com/user-attachments/assets/551d3ade-278b-4e22-8e88-d29ba5bf490b" />

Aquí se muestra el título y las opciones para poder escoger entre perrito y gatito


<img width="752" height="109" alt="Captura de pantalla 2026-12-03 a la(s) 9 14 28 p m" src="https://github.com/user-attachments/assets/1446af6b-cc35-4234-b7b6-fbfae9fa90c2" />



Aquí esta la barra inferior en dónde puedes poner los añitos y los meses que tu mascota tenga, teniendo un límite de 30 años y 11 meses


<img width="129" height="68" alt="Captura de pantalla 2026-12-03 a la(s) 9 16 05 p m" src="https://github.com/user-attachments/assets/cb24ae0a-dc6c-4e22-8f73-c2e1c2c57fb3" />


Y por último, el botón para finalizar la entrada de datos para que te de el resultado de la edad humana de tu mascota.



<img width="749" height="252" alt="Captura de pantalla 2026-12-03 a la(s) 9 25 03 p m" src="https://github.com/user-attachments/assets/50eb6e6c-8b65-49bd-a8be-7b6a762dd293" />


Aquí se muestra el cómo se ve el resultado, te da la edad con decimales si es que la cantidad que lo amerita.





**FINAL**

Esperamos que sea de su agrado este proyecto en donde pusimos nuestro empeño y también nuestro cariño por nuestras mascotas. Gracias por leer :)
