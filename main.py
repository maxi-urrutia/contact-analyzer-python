def analizar_contactos(contactos):
    """
    Analyzes a list of contact dictionaries and returns a report:
    - total contacts
    - count by country
    - number of valid emails
    - unique names (order preserved)
    - top country by contact count
    """

    reporte = {
        "total_contactos": 0,
        "por_pais": {},
        "emails_validos": 0,
        "nombres_unicos": [],
        "pais_top": None
    }

    # Process contacts
    for contacto in contactos:
        # total contacts
        reporte["total_contactos"] += 1

        # count by country
        pais = contacto.get("pais", "Desconocido")
        if pais in reporte["por_pais"]:
            reporte["por_pais"][pais] += 1
        else:
            reporte["por_pais"][pais] = 1

        # validate email (simple validation)
        email = contacto.get("email", "")
        if "@" in email and "." in email:
            reporte["emails_validos"] += 1

        # unique names (preserve order)
        nombre = contacto.get("nombre", "").strip()
        if nombre and nombre not in reporte["nombres_unicos"]:
            reporte["nombres_unicos"].append(nombre)

    # find top country
    pais_top = None
    mayor = None
    for pais, cantidad in reporte["por_pais"].items():
        if mayor is None or cantidad > mayor:
            mayor = cantidad
            pais_top = pais

    reporte["pais_top"] = pais_top
    return reporte


if __name__ == "__main__":
    contactos = [
        {"nombre": "Ana", "pais": "Chile", "email": "ana@gmail.com"},
        {"nombre": "Maxi", "pais": "Argentina", "email": "maxi@mail.com"},
        {"nombre": "Ana", "pais": "Chile", "email": "ana@gmail.com"},
        {"nombre": "Luis", "pais": "Chile", "email": "luisgmail.com"},
        {"nombre": "Sofi", "pais": "Peru", "email": "sofi@outlook.com"},
        {"nombre": "Juan", "pais": "Argentina", "email": "juan@empresa"},
    ]

    resultado = analizar_contactos(contactos)
    print("📊 Reporte final:")
    print(resultado)
