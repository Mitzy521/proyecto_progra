from app.services.usuario_service import UsuarioService
 
service = UsuarioService()
 
usuario = service.crear_usuario("Usuario")
#print(usuario)
 
print(service.obtener_usuarios())

print("Hola mundo xd")