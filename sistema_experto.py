from modelos import cargar_datos

EXCLUYENTES = [
	{"coste_alto", "coste_medio", "coste_bajo"},
	{"acuatica", "catapulta"},
	{"nocturna", "catapulta"},
	{"atacante", "muralla", "productor"}
]


def ejecutar_sistema_experto():
	candidatas, preguntas = cargar_datos()
	hechos_confirmados = {}
	atributos_omitidos = []
	preguntas_realizadas = set()

	print("=== Sistema experto identificador de plantas PvZ ===\n")

	while len(candidatas) > 1:
		# buscar un atributo del que aun no se haya preguntado para dividir a las candidatas
		atributo_a_preguntar = None
		for atributo in preguntas:
			if atributo in preguntas_realizadas:
				continue # ya se pregunto, omitimos
			# valores posibles para los atributos, asi por ejemplo sabemos que para "acuatica" solo puede ser false
			# eso no es > 1, entonces no hace falta preguntar por ese atributo
			valores_posibles = {reglas[atributo] for reglas in candidatas.values()}
			if len(valores_posibles) > 1:
				atributo_a_preguntar = atributo
				break

		# no quedan preguntas para diferenciar candidatas
		if not atributo_a_preguntar:
			break

		respuesta = leer_respuesta(preguntas[atributo_a_preguntar])
		preguntas_realizadas.add(atributo_a_preguntar)

		# un "no lo se" realmente no hace nada mas que descartar la pregunta
		# guardamos el atributo solo para la explicacion final
		if respuesta is None:
			atributos_omitidos.append(atributo_a_preguntar)
			continue

		# esto en cuestiones practicas solo guarda respuestas definitivas por la forma
		# en la que funcionan los diccionarios (si un index es None, entonces no existe)
		hechos_confirmados[atributo_a_preguntar] = respuesta

		# si se contesto sobre un grupo excluyente (como el coste), entonces
		# resolvemos los demas porque no hace falta preguntar
		if respuesta is True:
			for grupo in EXCLUYENTES:
				if atributo_a_preguntar in grupo:
					preguntas_realizadas.update(grupo)

		# guardamos solo las candidatas cuyo atributo sea igual a la respuesta
		# y pues obviamente asi eliminamos las que no coinciden
		candidatas = {
			nombre: reglas
			for nombre, reglas in candidatas.items()
			if reglas[atributo_a_preguntar] == respuesta
		}

	# --- mostrar resultados y explicacion ---
	print("\n--- Resultados ---")
	if len(candidatas) == 1:
		planta = next(iter(candidatas))
		print(f"Planta identificada: {planta}")
		mostrar_explicacion(hechos_confirmados, atributos_omitidos)

	elif len(candidatas) > 1:
		print("No hay suficiente informacion para aislar una sola planta.")
		print("Candidatas posibles:", ", ".join(candidatas.keys()))
		mostrar_explicacion(hechos_confirmados, atributos_omitidos)

	else:
		print("Ninguna planta en la base de conocimiento cumple con todas las condiciones.")
		mostrar_explicacion(hechos_confirmados, atributos_omitidos)


def mostrar_explicacion(confirmados: dict, omitidos: list):
	if confirmados:
		print("\nValores confirmados:")
		for attr, val in confirmados.items():
			etiqueta = "Si" if val else "No"
			print(f"  - {attr}: {etiqueta}")
	if omitidos:
		print("\nValores omitidos:")
		for attr in omitidos:
			print(f"  - {attr}")


def leer_respuesta(pregunta: str) -> bool | None:
	opciones_si = {"si", "s"}
	opciones_no = {"no", "n"}
	opciones_ns = {"no se", "no lo se", "ns", "?"}

	while True:
		entrada = input(f"{pregunta} (si / no / no se): ").strip().lower()
		if entrada in opciones_si:
			return True
		if entrada in opciones_no:
			return False
		if entrada in opciones_ns:
			return None
		print("  !> Respuesta no válida. Escribe 'si', 'no' o 'no se'.")


if __name__ == "__main__":
	ejecutar_sistema_experto()
