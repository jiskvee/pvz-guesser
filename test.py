type Rule = tuple[set[str], str]


los_hechos: set[str] = {"color azul", "pico negro", "panza blanca"}

las_reglas: list[Rule] = [
    ({"color rojo", "pico amarillo"}, "gorrion"),
    ({"color azul", "pico negro"}, "arrendajo azul"),
    ({"color amarillo", "pico gris"}, "cardenal amarillo"),
]


def inferir(hechos: set[str], reglas: list[Rule]):
	nuevos_hechos = True
	log = []
	while nuevos_hechos:
		nuevos_hechos = False
		for condiciones, conclusion in reglas:
			if condiciones.issubset(hechos) and conclusion not in hechos:
				hechos.add(conclusion)
				log.append(f"porque {condiciones} => {conclusion}")
				nuevos_hechos = True
	return hechos, log


resultado, explicacion = inferir(los_hechos, las_reglas)
print("Resultado: ", resultado)
print("Explicacion: ", explicacion)