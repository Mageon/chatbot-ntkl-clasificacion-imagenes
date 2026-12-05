

# Estas son las intenciones que el chatbot puede reconocer y responder.
intenciones = {
    "saludo": {
        "ejemplos": [
            "hola",
            "buenos dias",
            "buenas tardes",
            "buenas noches",
            "que tal",
            "necesito ayuda",
            "hola necesito informacion",
            "alguien puede ayudarme",
            "quiero hacer una consulta",
            "me pueden atender",
            "hay alguien disponible",
            "quisiera recibir informacion",
            "hola tengo una duda",
            "necesito asistencia",
            "quiero consultar un producto",
            "saludos",
            "hola equipo",
            "como estan",
            "buen dia",
            "requiero apoyo",
            "quisiera ayuda",
            "pueden orientarme",
            "quiero informacion",
            "necesito hablar con alguien",
            "hola grundfos"
        ],
        "respuestas": [
            "Hola, soy tu asistente virtual de bombas de agua. Puedo ayudarte con horarios, devoluciones, catálogo y documentación técnica.",
            "¡Hola! Con gusto te apoyo. Puedes preguntarme por garantías, entregas o documentación técnica."
        ]
    },
    "consultar_horario": {
        "ejemplos": [
            "cual es su horario",
            "a que hora abren",
            "a que hora cierran",
            "horario de atencion",
            "trabajan los sabados",
            "cuando estan disponibles",
            "que dias laboran",
            "en que horario atienden",
            "cuando puedo llamar",
            "cuando puedo comunicarme",
            "horario de servicio",
            "atienden fines de semana",
            "que horario tienen",
            "abren los domingos",
            "hasta que hora trabajan",
            "cual es el horario de soporte",
            "cuando estan abiertos",
            "a que hora comienza la atencion",
            "en que dias dan servicio",
            "horario comercial",
            "horario de oficina",
            "cual es el horario laboral",
            "disponibilidad de atencion",
            "cuando responden consultas",
            "cuando puedo recibir soporte"
        ],
        "respuestas": [
            "Nuestro horario de atención es de lunes a viernes de 9:00 a 18:00 horas."
        ]
    },
    "consultar_devolucion": {
        "ejemplos": [
            "puedo devolver un producto",
            "quiero hacer una devolucion",
            "politicas de devolucion",
            "necesito regresar un producto",
            "como solicito una devolucion",
            "quiero devolver una bomba",
            "proceso de devolucion",
            "aceptan devoluciones",
            "condiciones de devolucion",
            "tengo que devolver un equipo",
            "quiero cancelar una compra",
            "puedo regresar el producto",
            "como regreso una bomba",
            "quiero reembolsar mi compra",
            "se puede devolver",
            "devolucion de garantia",
            "devolver articulo",
            "politica de reembolso",
            "proceso de reembolso",
            "cancelar pedido",
            "cancelacion de compra",
            "quiero un reembolso",
            "tramitar devolucion",
            "informacion de devoluciones",
            "devolucion de producto"
        ],
        "respuestas": [
            "Las devoluciones son posibles dentro de los primeros 30 días, siempre que el producto esté en buen estado y con su empaque original."
        ]
    },
    "consultar_catalogo": {
        "ejemplos": [
            "que productos manejan",
            "catalogo de bombas",
            "tipos de bombas",
            "donde puedo ver el catalogo",
            "deseo ver el catalogo",
            "me interesa el catalogo",
            "que productos tienen",
            "cuales son los productos de su catalogo",
            "quiero ver sus productos",
            "muestren el catalogo disponible",
            "que equipos ofrecen",
            "que modelos comercializan",
            "informacion sobre productos",
            "linea de productos",
            "portafolio de bombas",
            "bombas disponibles",
            "equipos de bombeo",
            "productos grundfos",
            "quiero conocer sus bombas",
            "catalogo completo",
            "familia de productos",
            "soluciones para bombeo",
            "bombas para agua",
            "que tipos de equipos venden",
            "que soluciones tienen disponibles"
        ],
        "respuestas": [
            "Contamos con bombas centrífugas, sumergibles y dosificadoras. Para más detalles visita nuestro catálogo en línea."
        ]
    },
    "consultar_garantia": {
        "ejemplos": [
            "mi bomba aun tiene garantia",
            "quiero saber si esta en garantia",
            "garantia de producto",
            "quiero verificar la garantia",
            "sigue vigente mi garantia",
            "consultar garantia",
            "validar garantia",
            "mi equipo tiene garantia",
            "cuanto dura la garantia",
            "verificar vigencia de garantia",
            "fecha de garantia",
            "garantia de la bomba",
            "garantia del equipo",
            "puedo reclamar garantia",
            "el producto sigue cubierto",
            "cobertura de garantia",
            "tiempo de garantia",
            "quiero revisar garantia",
            "validacion de garantia",
            "revision de garantia",
            "consulta de garantia",
            "mi garantia esta activa",
            "fecha de vencimiento de garantia",
            "garantia vigente",
            "aplica la garantia"
        ],
        "respuestas": [
            "Por favor, indícanos el datecode o fecha de manufactura de tu bomba (formato AAAA-MM-DD).",
            "Recuerda que el datecode es necesario para verificar la garantía de tu bomba (formato AAAA-MM-DD).",
            "Si no conoces el datecode, revisa la etiqueta de tu bomba donde se indica la fecha de manufactura (formato AAAA-MM-DD)."
        ]
    },    
    "consultar_contacto": {
        "ejemplos": [
            "quiero contactarlos",
            "como puedo comunicarme",
            "deseo comunicarme por telefono",
            "quiero hablar con soporte",
            "necesito asistencia",
            "dame un telefono",
            "cual es su correo",
            "como puedo llamar",
            "donde contacto a la empresa",
            "necesito comunicarme con grundfos",
            "tienen whatsapp",
            "como envio una consulta",
            "formas de contacto",
            "quiero hablar con un asesor",
            "correo de soporte",
            "telefono de asistencia",
            "donde pedir ayuda",
            "como levantar una consulta",
            "atencion a clientes",
            "quiero recibir asistencia",
            "datos de contacto",
            "numero telefonico",
            "correo electronico",
            "quiero contactar soporte",
            "canales de contacto"
        ],
        "respuestas": [
            "Puedes contactarnos a través de nuestro formulario en www.grundfos.com sección Contacto o llamando a nuestro número de soporte."
        ]
    },
    "consultar_entregas": {
        "ejemplos": [
            "cuanto tardan en entregar",
            "tiempo de entrega",
            "cuando llega mi pedido",
            "estado de mi pedido",
            "seguimiento de mi pedido",
            "fecha de entrega",
            "informacion de envio",
            "cuando recibire el producto",
            "pedido en camino",
            "estatus de entrega",
            "tiempo estimado de entrega",
            "demora del envio",
            "envio de producto",
            "rastreo de pedido",
            "entrega programada",
            "plazo de entrega",
            "cuando despachan el pedido",
            "cuanto tarda el envio",
            "pedido pendiente",
            "consulta de entrega",
            "informacion de despacho",
            "fecha estimada de llegada",
            "seguimiento de entrega",
            "estado del envio",
            "pedido entregado"
        ],
        "respuestas": [
            "El tiempo de entrega estándar es de 3 a 5 días hábiles. Para pedidos especiales, consulta con tu ejecutivo de cuenta."
        ]
    },
    "consultar_distribuidor": {
        "ejemplos": [
            "donde encuentro un distribuidor",
            "quiero saber mi distribuidor cercano",
            "distribuidor en mi ciudad",
            "donde puedo comprar una bomba",
            "deseo contactar a un distribuidor",
            "necesito un distribuidor",
            "distribuidor autorizado",
            "punto de venta",
            "distribuidor en monterrey",
            "distribuidor en guadalajara",
            "distribuidor en ciudad de mexico",
            "como encontrar un distribuidor",
            "red de distribuidores",
            "canal de distribucion",
            "sucursal cercana",
            "donde venden sus productos",
            "ubicacion de distribuidor",
            "compra de bombas",
            "proveedor autorizado",
            "distribuidor local",
            "representante comercial",
            "empresa distribuidora",
            "quien vende grundfos",
            "contacto de distribuidor",
            "ubicacion de venta"
        ],
        "respuestas": [
            "Por favor indícanos tu ciudad y te compartiremos el distribuidor más cercano."
        ]
    },
    "consultar_manual": {
        "ejemplos": [
            "donde descargo el manual",
            "manual de usuario",
            "documentacion tecnica",
            "donde puedo descargar el manual",
            "quiero el manual de la bomba",
            "descargar manual",
            "manual de instalacion",
            "instructivo de uso",
            "documentacion del producto",
            "especificaciones tecnicas",
            "manual pdf",
            "manual de la bomba",
            "guia de instalacion",
            "documento tecnico",
            "manual tecnico",
            "informacion tecnica",
            "manual del equipo",
            "manual de mantenimiento",
            "descarga de documentos",
            "hoja tecnica",
            "manual completo",
            "soporte documental",
            "especificaciones del producto",
            "descargar documentacion",
            "guia tecnica"         
        ],
        "respuestas": [
            "Puedes descargar el manual en nuestro sitio oficial, www.grundfos.com sección Soporte → Documentación."
        ]
    },
    "consultar_soporte": {
        "ejemplos": [
            "mi bomba hace ruido",
            "necesito soporte tecnico",
            "problema con mi bomba",
            "necesito soporte",
            "la bomba no funciona",
            "la bomba no arranca",
            "el equipo presenta fallas",
            "requiero soporte",
            "problemas tecnicos",
            "diagnostico de falla",
            "ayuda tecnica",
            "equipo dañado",
            "soporte de producto",
            "reporte de falla",
            "mantenimiento correctivo",
            "la bomba esta fallando",
            "el equipo no trabaja",
            "necesito revision tecnica",
            "soporte especializado",
            "asistencia tecnica",
            "problema operativo",
            "error en la bomba",
            "necesito un tecnico",
            "equipo averiado",
            "falla tecnica"
        ],
        "respuestas": [
            "Verifica que la bomba esté correctamente instalada y que no haya aire en el sistema. Si el problema persiste, contacta a soporte técnico."
        ]
    },
    "despedida": {
        "ejemplos": [
            "gracias",
            "muchas gracias",
            "hasta luego",
            "adios",
            "nos vemos",
            "eso es todo",
            "gracias por tu ayuda",
            "gracias por la informacion",
            "excelente gracias",
            "muy amable",
            "hasta pronto",
            "me ayudaste mucho",
            "que tengas buen dia",
            "nos vemos despues",
            "eso seria todo",
            "ya no tengo dudas",
            "listo gracias",
            "agradezco la ayuda",
            "quedo resuelta mi duda",
            "perfecto gracias",
            "terminamos",
            "eso era lo que necesitaba",
            "adios chatbot",
            "cierro la consulta",
            "finalizar conversacion"
        ],
        "respuestas": [
            "Gracias por comunicarte. ¡Que tengas un excelente día!",
            "Con gusto. Estoy disponible cuando necesites más apoyo."
        ]
    },
    "clasificar_imagen": {
        "ejemplos": [
            "clasificar imagen",
            "analizar foto de bomba",
            "es grundfos esta bomba",
            "identificar marca de bomba",
            "que marca es esta bomba",
            "revisar imagen de bomba",
            "detectar si es grundfos",
            "clasificar foto",
            "analizar placa de bomba",
            "es una bomba grundfos",
            "reconocer marca de bomba",
            "identificar foto de bomba"
        ],
        "respuestas": [
            "Por favor, proporciona la ruta de la imagen para clasificar si es una bomba Grundfos u otra marca.",
            "Necesito la ubicación del archivo de imagen para analizarla y determinar la marca de la bomba."
        ]
    }
}