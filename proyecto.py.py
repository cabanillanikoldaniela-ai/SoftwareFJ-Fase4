# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
# CURSO: PROGRAMACIÓN ORIENTADA A OBJETOS
# FASE 4: COMPONENTE PRÁCTICO
# DESARROLLADO POR: ANDRES FELIPE BETANCOURT DURAN


import datetime

# =============================================
# FUNCION PARA GUARDAR EVENTOS EN ARCHIVO DE LOG
# =============================================

def guardar_log(mensaje, tipo="INFO"):
    fecha = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    linea = f"[{fecha}] [{tipo}] {mensaje}\n"
    
    archivo = None
    try:
        archivo = open("log_sistema.txt", "a", encoding="utf-8")
        archivo.write(linea)
        print(linea.strip())
    except Exception as e:
        print(f"ERROR CRITICO AL ESCRIBIR LOG: {e}")
    finally:
        if archivo:
            archivo.close()


# =============================================
# EXCEPCIONES PERSONALIZADAS
# =============================================

class ErrorSistema(Exception):
    """Excepcion base del sistema"""
    pass

class ErrorCliente(ErrorSistema):
    """Errores relacionados con clientes"""
    pass

class ErrorServicio(ErrorSistema):
    """Errores relacionados con servicios"""
    pass

class ErrorReserva(ErrorSistema):
    """Errores relacionados con reservas"""
    pass


# =============================================
# CLASE ABSTRACTA ENTIDAD
# =============================================

class Entidad:
    """Clase abstracta que representa entidades generales del sistema"""
    def __init__(self, nombre):
        self.nombre = nombre
    
    def validar(self):
        """Metodo que debe ser implementado por las subclases"""
        pass


# =============================================
# CLASE CLIENTE
# =============================================

class Cliente(Entidad):
    def __init__(self, id_cliente, nombre, email):
        super().__init__(nombre)
        self.id_cliente = id_cliente
        self.email = email
        self.validar()
        guardar_log(f"Cliente creado: ID={id_cliente}, Nombre={nombre}, Email={email}")
    
    def validar(self):
        if not self.nombre or len(self.nombre.strip()) < 3:
            raise ErrorCliente(f"Nombre invalido: '{self.nombre}'. Debe tener al menos 3 caracteres.")
        if not self.email or "@" not in self.email or "." not in self.email:
            raise ErrorCliente(f"Email invalido: '{self.email}'. Formato incorrecto.")
        if not self.id_cliente or self.id_cliente <= 0:
            raise ErrorCliente(f"ID de cliente invalido: {self.id_cliente}. Debe ser positivo.")
    
    def __str__(self):
        return f"Cliente [ID={self.id_cliente}, Nombre={self.nombre}, Email={self.email}]"


# =============================================
# CLASE ABSTRACTA SERVICIO
# =============================================

class Servicio(Entidad):
    """Clase abstracta para todos los servicios"""
    def __init__(self, nombre, descripcion, costo_base):
        super().__init__(nombre)
        self.descripcion = descripcion
        self.costo_base = costo_base
        self.validar()
    
    def validar(self):
        if not self.nombre or len(self.nombre.strip()) < 2:
            raise ErrorServicio(f"Nombre de servicio invalido: '{self.nombre}'.")
        if not self.descripcion:
            raise ErrorServicio(f"Descripcion obligatoria para el servicio '{self.nombre}'.")
        if self.costo_base <= 0:
            raise ErrorServicio(f"Costo base debe ser positivo para '{self.nombre}'.")
    
    def calcular_costo(self, *args, **kwargs):
        """Metodo abstracto para calcular costo"""
        pass
    
    def describir(self):
        """Metodo abstracto para describir el servicio"""
        pass


# =============================================
# SERVICIO DE ALQUILER DE SALAS
# =============================================

class ServicioSala(Servicio):
    def __init__(self, nombre, capacidad):
        super().__init__(nombre, "Alquiler de sala para reuniones o eventos", costo_base=50.0)
        self.capacidad = capacidad
        self.validar_capacidad()
        guardar_log(f"Servicio Sala creado: {nombre}, Capacidad={capacidad}")
    
    def validar_capacidad(self):
        if self.capacidad < 2 or self.capacidad > 100:
            raise ErrorServicio(f"Capacidad invalida para sala '{self.nombre}': {self.capacidad}. Debe estar entre 2 y 100.")
    
    def calcular_costo(self, horas, descuento=0.0):
        """Sobrecarga: calcula costo con posible descuento"""
        subtotal = (self.costo_base + self.capacidad * 2.5) * horas
        return subtotal * (1 - descuento)
    
    def describir(self):
        return f"Sala: {self.nombre} | Capacidad: {self.capacidad} personas | Costo base: ${self.costo_base}/hora"


# =============================================
# SERVICIO DE ALQUILER DE EQUIPOS
# =============================================

class ServicioEquipo(Servicio):
    def __init__(self, nombre, tipo_equipo):
        super().__init__(nombre, f"Alquiler de equipo tipo: {tipo_equipo}", costo_base=25.0)
        self.tipo_equipo = tipo_equipo
        self.validar_tipo()
        guardar_log(f"Servicio Equipo creado: {nombre}, Tipo={tipo_equipo}")
    
    def validar_tipo(self):
        tipos_validos = ["Computador", "Proyector", "Sonido", "Otro"]
        if self.tipo_equipo not in tipos_validos:
            raise ErrorServicio(f"Tipo de equipo invalido: '{self.tipo_equipo}'. Opciones: {tipos_validos}")
    
    def calcular_costo(self, dias, descuento=0.0):
        """Sobrecarga: calcula costo con posible descuento"""
        recargo = 5.0 if self.tipo_equipo == "Computador" else 0.0
        subtotal = (self.costo_base + recargo) * dias
        return subtotal * (1 - descuento)
    
    def describir(self):
        return f"Equipo: {self.nombre} | Tipo: {self.tipo_equipo} | Costo base: ${self.costo_base}/dia"


# =============================================
# SERVICIO DE ASESORIAS ESPECIALIZADAS
# =============================================

class ServicioAsesoria(Servicio):
    def __init__(self, nombre, especialidad):
        super().__init__(nombre, f"Asesoria en {especialidad}", costo_base=80.0)
        self.especialidad = especialidad
        self.validar_especialidad()
        guardar_log(f"Servicio Asesoria creado: {nombre}, Especialidad={especialidad}")
    
    def validar_especialidad(self):
        if not self.especialidad or len(self.especialidad.strip()) < 5:
            raise ErrorServicio(f"Especialidad muy corta para '{self.nombre}'. Describa mejor el servicio.")
    
    def calcular_costo(self, horas, aplicar_iva=False, descuento=0.0):
        """Sobrecarga: calcula costo con IVA opcional y descuento"""
        subtotal = self.costo_base * horas
        if aplicar_iva:
            subtotal = subtotal * 1.19
        return subtotal * (1 - descuento)
    
    def describir(self):
        return f"Asesoria: {self.nombre} | Especialidad: {self.especialidad} | Costo base: ${self.costo_base}/hora"


# =============================================
# CLASE RESERVA
# =============================================

class Reserva:
    def __init__(self, cliente, servicio, duracion, parametro_extra=None):
        if not isinstance(cliente, Cliente):
            raise ErrorReserva("Se requiere un objeto Cliente valido para la reserva.")
        if not isinstance(servicio, Servicio):
            raise ErrorReserva("Se requiere un objeto Servicio valido para la reserva.")
        if duracion <= 0:
            raise ErrorReserva("La duracion debe ser mayor a cero.")
        
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.parametro_extra = parametro_extra
        self.estado = "Pendiente"
        self.costo_total = 0.0
        guardar_log(f"Reserva creada: {cliente.nombre} -> {servicio.nombre}, Estado={self.estado}")
    
    def calcular_costo(self, descuento=0.0):
        """Calcula el costo de la reserva con manejo de excepciones"""
        try:
            if isinstance(self.servicio, ServicioAsesoria) and self.parametro_extra == True:
                self.costo_total = self.servicio.calcular_costo(self.duracion, aplicar_iva=True, descuento=descuento)
            else:
                self.costo_total = self.servicio.calcular_costo(self.duracion, descuento=descuento)
            
            guardar_log(f"Costo calculado para reserva: ${self.costo_total:.2f}")
            return self.costo_total
        except TypeError as e:
            mensaje = f"Error de parametros al calcular costo: {e}"
            guardar_log(mensaje, "ERROR")
            raise ErrorReserva(mensaje) from e
        except Exception as e:
            mensaje = f"Error inesperado al calcular costo: {e}"
            guardar_log(mensaje, "ERROR")
            raise ErrorReserva(mensaje) from e
    
    def confirmar(self):
        """Confirma la reserva usando try/except/else/finally"""
        try:
            if self.estado != "Pendiente":
                raise ErrorReserva(f"No se puede confirmar. Estado actual: {self.estado}.")
            self.estado = "Confirmada"
        except ErrorReserva as e:
            guardar_log(str(e), "ERROR")
            print(f"Error: {e}")
            raise
        else:
            guardar_log(f"Reserva confirmada: {self.cliente.nombre} -> {self.servicio.nombre}")
            print("Reserva confirmada exitosamente.")
        finally:
            print(f"Operacion de confirmacion finalizada. Estado: {self.estado}")
    
    def cancelar(self):
        """Cancela la reserva usando try/except/else/finally"""
        try:
            if self.estado == "Cancelada":
                raise ErrorReserva("La reserva ya esta cancelada.")
            if self.estado == "Finalizada":
                raise ErrorReserva("No se puede cancelar una reserva finalizada.")
            self.estado = "Cancelada"
        except ErrorReserva as e:
            guardar_log(str(e), "ERROR")
            print(f"Error: {e}")
            raise
        else:
            guardar_log(f"Reserva cancelada: {self.cliente.nombre} -> {self.servicio.nombre}")
            print("Reserva cancelada exitosamente.")
        finally:
            print(f"Operacion de cancelacion finalizada. Estado: {self.estado}")
    
    def __str__(self):
        return f"Reserva [{self.cliente.nombre} -> {self.servicio.nombre}, Duracion={self.duracion}, Estado={self.estado}, Costo=${self.costo_total:.2f}]"


# =============================================
# PROGRAMA PRINCIPAL - SIMULACION
# =============================================

def main():
    guardar_log("===== INICIO DEL SISTEMA DE GESTION SOFTWARE FJ =====")
    
    clientes = []
    servicios = []
    reservas = []
    
    # --- Operacion 1: Registro valido de cliente ---
    print("\n--- Operacion 1: Registro valido de cliente ---")
    try:
        c1 = Cliente(1, "Juan Perez", "juan@email.com")
        clientes.append(c1)
        print(c1)
    except ErrorCliente as e:
        guardar_log(f"Fallo Operacion 1: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 2: Registro invalido de cliente (nombre corto) ---
    print("\n--- Operacion 2: Registro invalido (nombre corto) ---")
    try:
        c2 = Cliente(2, "Al", "al@email.com")
        clientes.append(c2)
        print(c2)
    except ErrorCliente as e:
        guardar_log(f"Fallo Operacion 2: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 3: Registro valido de cliente ---
    print("\n--- Operacion 3: Registro valido de otro cliente ---")
    try:
        c3 = Cliente(3, "Maria Lopez", "maria@empresa.com")
        clientes.append(c3)
        print(c3)
    except ErrorCliente as e:
        guardar_log(f"Fallo Operacion 3: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 4: Registro invalido (email malo) ---
    print("\n--- Operacion 4: Registro invalido (email sin @) ---")
    try:
        c4 = Cliente(4, "Carlos Garcia", "carlos_sin_arroba")
        clientes.append(c4)
        print(c4)
    except ErrorCliente as e:
        guardar_log(f"Fallo Operacion 4: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 5: Creacion valida de servicio sala ---
    print("\n--- Operacion 5: Creacion valida de servicio sala ---")
    try:
        s1 = ServicioSala("Sala Ejecutiva", 10)
        servicios.append(s1)
        print(s1.describir())
    except ErrorServicio as e:
        guardar_log(f"Fallo Operacion 5: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 6: Creacion invalida de servicio sala (capacidad mala) ---
    print("\n--- Operacion 6: Creacion invalida de sala (capacidad > 100) ---")
    try:
        s2 = ServicioSala("Sala Inmensa", 150)
        servicios.append(s2)
        print(s2.describir())
    except ErrorServicio as e:
        guardar_log(f"Fallo Operacion 6: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 7: Creacion valida de servicio equipo ---
    print("\n--- Operacion 7: Creacion valida de servicio equipo ---")
    try:
        s3 = ServicioEquipo("Laptop Dell", "Computador")
        servicios.append(s3)
        print(s3.describir())
    except ErrorServicio as e:
        guardar_log(f"Fallo Operacion 7: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 8: Creacion invalida de servicio equipo (tipo malo) ---
    print("\n--- Operacion 8: Creacion invalida de equipo (tipo incorrecto) ---")
    try:
        s4 = ServicioEquipo("iPad Apple", "Tablet")
        servicios.append(s4)
        print(s4.describir())
    except ErrorServicio as e:
        guardar_log(f"Fallo Operacion 8: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 9: Creacion valida de servicio asesoria ---
    print("\n--- Operacion 9: Creacion valida de servicio asesoria ---")
    try:
        s5 = ServicioAsesoria("Consultoria Python", "Desarrollo de software empresarial")
        servicios.append(s5)
        print(s5.describir())
    except ErrorServicio as e:
        guardar_log(f"Fallo Operacion 9: {e}", "ERROR")
        print(f"Fallo controlado: {e}")

            # --- Operacion 10: Reserva exitosa ---
    print("\n--- Operacion 10: Reserva exitosa de sala ---")
    try:
        r1 = Reserva(clientes[0], servicios[0], 4)
        r1.calcular_costo()
        reservas.append(r1)
        print(r1)
        r1.confirmar()
    except ErrorReserva as e:
        guardar_log(f"Fallo Operacion 10: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 11: Reserva fallida (sin cliente) ---
    print("\n--- Operacion 11: Reserva fallida (cliente no valido) ---")
    try:
        r2 = Reserva("NoCliente", servicios[0], 2)
        reservas.append(r2)
    except ErrorReserva as e:
        guardar_log(f"Fallo Operacion 11: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 12: Reserva y cancelacion ---
    print("\n--- Operacion 12: Reserva y cancelacion ---")
    try:
        r3 = Reserva(clientes[1], servicios[1], 3)
        r3.calcular_costo()
        reservas.append(r3)
        print(r3)
        r3.cancelar()
    except ErrorReserva as e:
        guardar_log(f"Fallo Operacion 12: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 13: Confirmar reserva cancelada (debe fallar) ---
    print("\n--- Operacion 13: Intentar confirmar reserva cancelada ---")
    try:
        r3.confirmar()
    except ErrorReserva as e:
        guardar_log(f"Fallo Operacion 13: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 14: Reserva de asesoria con IVA ---
    print("\n--- Operacion 14: Reserva de asesoria con IVA ---")
    try:
        r4 = Reserva(clientes[0], servicios[2], 5, True)
        r4.calcular_costo()
        reservas.append(r4)
        print(r4)
    except ErrorReserva as e:
        guardar_log(f"Fallo Operacion 14: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
    
    # --- Operacion 15: Reserva con duracion invalida ---
    print("\n--- Operacion 15: Reserva con duracion negativa ---")
    try:
        r5 = Reserva(clientes[0], servicios[0], -2)
        reservas.append(r5)
    except ErrorReserva as e:
        guardar_log(f"Fallo Operacion 15: {e}", "ERROR")
        print(f"Fallo controlado: {e}")
 # --- Resumen final ---
    print("\n" + "=" * 50)
    print("RESUMEN FINAL DEL SISTEMA")
    print("=" * 50)
    print(f"Clientes registrados: {len(clientes)}")
    for c in clientes:
        print(f"  {c}")
    
    print(f"\nServicios creados: {len(servicios)}")
    for s in servicios:
        print(f"  {s.describir()}")
    
    print(f"\nReservas en el sistema: {len(reservas)}")
    for r in reservas:
        print(f"  {r}")
    
    print("\n" + "=" * 50)
    print("Sistema finalizado. Revise el archivo 'log_sistema.txt'")
    print("=" * 50)
    
    guardar_log("===== FIN DEL SISTEMA =====")


if __name__ == "__main__":
    main()
    input("\nPresione Enter para salir...")