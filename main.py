from fastapi import FastAPI
from core.database import get_connection

app = FastAPI()


@app.get("/")
async def root():
    return{"message" : "Hola mundo"}

@app.get("/usuarios/{id}",
        tags=["usuarios"] ,
        description="Metodo Get para obtener un usuario por su id",
        response_description=f"Usuario encontrado correctamente con el id proporcionado",
        responses={
        200: {
            "description": "Búsqueda exitosa",
            "content": {
                "application/json": {
                    "example": {"id": "1", "nombre": "user_name"}
                }
            }
        },
        404: {
            "description": "No se encontraron resultados",
            "content": {
                "application/json": {
                    "example": {"detail": "No se encontraron usuarios"}
                }
            }
        }
    })
def get_usuario(id:int) -> dict:
    """_summary_

    Args:
        id (int): id del usuario

    Returns:
        _type_: informacion en json con los atributos del usuario
    
    Example:
        GET /usuarios/1
        Respuesta: {"id":1, "nombre":"Julian}
    """
    conexion = get_connection()
    cur = conexion.cursor()
    try:
        cur.execute(f"SELECT * FROM usuarios WHERE id = {id};")
        usuario = cur.fetchone()
        return usuario
    except Exception as e:
        raise ValueError(e)
    finally:
        cur.close()
        conexion.close()
    

@app.get("/usuarios",
        description="Metodo GET para obtener todos los usuarios de la base de datos",
        tags=["usuarios"],
        response_description="Usuarios encontrados y listados correctamente",
        responses=
            {
            200: 
                {
                    "description": "Búsqueda exitosa",
                    "content": {
                        "application/json": {
                            "example": 
                                [
                                    {
                                    "id": 1,
                                    "correo": "juan.perez@example.com",
                                    "nombre": "Juan",
                                    "apellido": "Pérez",
                                    "cedula": "1029384756"
                                    }
                                ]
                        }
                    }
                }
            }
        )
def get_usuarios() -> list:
    """_summary_
    Metodo que sirve para consultar en la base de datos los usuarios para luego retornarlos
    """
    conexion = get_connection()
    cur = conexion.cursor()
    cur.execute("SELECT * FROM usuarios ")
    usuarios = cur.fetchall()
    cur.close()
    conexion.close()
    print(type(usuarios))
    return usuarios

@app.post("/usuarios",
        response_description="Usuario creado correctamente",
        tags=["usuarios"],
        responses=
            {
            200: 
                {
                    "description": "Creacion de usuario exitosa",
                    "content": {
                        "application/json": {
                            "example": 
                                [
                                    {
                                    "correo": "juan.perez@example.com",
                                    "nombre": "Juan",
                                    "apellido": "Pérez",
                                    "cedula": "1029384756"
                                    }
                                ]
                        }
                    }
                }
            }
        )
def post_usuarios(correo: str, nombre: str, apellido: str, cedula:str) -> dict:
    """_summary_

    Args:
        correo (str): Correo del usuario
        nombre (str): Nombre del usuario
        apellido (str): Apellido del usuario
        cedula (str): Numero de identificacion, no permite caracteres no numericos
    """
    conexion = get_connection()
    cur = conexion.cursor()
    try:
        cur.execute(f"INSERT INTO usuarios (correo, nombre, apellido, cedula) VALUES ('{correo}', '{nombre}', '{apellido}', '{cedula}') RETURNING id;")
        conexion.commit()
        usuario_id = cur.fetchone()["id"]
        usuario = {
            "id": usuario_id,
            "correo": correo,
            "nombre": nombre,
            "apellido": apellido,
            "cedula": cedula
        }
        return usuario
    except Exception as e:
        conexion.rollback()
        raise ValueError(e)
    finally:
        cur.close()
        conexion.close()
