import json
from pathlib import Path

from pydantic import BaseModel, ConfigDict, model_validator


class PlantModel(BaseModel):
	# evita claves desconocidas
	model_config = ConfigDict(extra="forbid")

	# costo
	coste_alto: bool = False
	coste_medio: bool = False
	coste_bajo: bool = False

	# rol principal
	atacante: bool = False
	muralla: bool = False
	productor: bool = False

	# mecanicas
	nocturna: bool = False
	corto_rango: bool = False
	instantanea: bool = False
	uso_unico: bool = False
	acuatica: bool = False
	multilinea: bool = False
	dañoarea: bool = False
	catapulta: bool = False
	deja_efecto: bool = False
	ataca_atras: bool = False
	algo_dinero: bool = False
	ayudaplanta: bool = False
	antiniebla: bool = False
	antiglobos: bool = False
	va_encima: bool = False
	cometumbas: bool = False

	@model_validator(mode="after")
	def validar_coste_unico(self) -> PlantModel:
		costos_activos = sum([self.coste_alto, self.coste_medio, self.coste_bajo])
		if costos_activos > 1:
			raise ValueError("Una planta no debe tener mas de una categoria de costo activa")
		return self


def cargar_datos(ruta_plantas: str = "data/plantas.json", ruta_preguntas: str = "data/preguntas.json") -> tuple[dict[str, dict[str, bool]], dict[str, str]]:

	raw_preguntas: dict[str, str] = json.loads(Path(ruta_preguntas).read_text(encoding="utf-8"))
	raw_plantas: dict[str, dict] = json.loads(Path(ruta_plantas).read_text(encoding="utf-8"))

	campos_modelo = set(PlantModel.model_fields.keys())
	claves_preguntas = set(raw_preguntas.keys())

	# verificar que preguntas.json y el modelo esten sincronizados
	if campos_modelo != claves_preguntas:
		faltan_en_preguntas = campos_modelo - claves_preguntas
		sobran_en_preguntas = claves_preguntas - campos_modelo
		raise ValueError(
			f"Desfase entre modelo y preguntas.json! "
			f"Faltan: {faltan_en_preguntas} | Sobran: {sobran_en_preguntas}"
		)

	plantas_validadas: dict[str, dict[str, bool]] = {}
	for nombre, atributos in raw_plantas.items():
		planta = PlantModel.model_validate(atributos)
		# model_dump() pone los campos faltantes en false
		plantas_validadas[nombre] = planta.model_dump()

	return plantas_validadas, raw_preguntas