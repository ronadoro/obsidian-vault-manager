import re
from pathlib import Path
from datetime import datetime
import yaml


def _cargar_config() -> dict:
    config_path = Path(__file__).parent / "config.yaml"
    if not config_path.exists():
        raise FileNotFoundError(
            "config.yaml no encontrado. Copia config.example.yaml como config.yaml "
            "y ajusta la ruta del vault."
        )
    with open(config_path, encoding="utf-8") as f:
        return yaml.safe_load(f)


_cfg = _cargar_config()
ORIGEN = Path(_cfg["vault_path"])
MAPA_MODULOS = {k: tuple(v) for k, v in _cfg["modulos"].items()}


def extraer_metadatos_desde_ruta(ruta: Path) -> dict:
    """Infiere metadatos a partir de la ruta del archivo."""
    partes = ruta.relative_to(ORIGEN).parts
    modulo_carpeta = partes[0] if len(partes) > 0 else "desconocido"
    subseccion_carpeta = partes[1] if len(partes) > 1 else modulo_carpeta

    tag_modulo, tag_tema = MAPA_MODULOS.get(modulo_carpeta, ("sin-modulo", "sin-tema"))

    # Inferir tags adicionales desde el nombre del archivo
    nombre = ruta.stem.lower()
    tags_extra = []
    if "solid" in nombre:
        tags_extra.append("solid")
    if "clean" in nombre or "arquitectura" in nombre:
        tags_extra.append("clean-architecture")
    if "llm" in nombre or "ia-generativa" in nombre or "generativa" in nombre:
        tags_extra.append("llm")
    if "rag" in nombre:
        tags_extra.append("rag")
    if "test" in nombre or "testing" in nombre:
        tags_extra.append("testing")
    if "docker" in nombre:
        tags_extra.append("docker")
    if "prompting" in nombre:
        tags_extra.append("prompting")
    if "agentes" in nombre or "agent" in nombre:
        tags_extra.append("ai-agents")

    tags = ["bigschool", tag_modulo, tag_tema] + tags_extra

    return {
        "tags": tags,
        "modulo": modulo_carpeta,
        "subseccion": subseccion_carpeta,
        "leccion": ruta.stem,
        "tipo": "clase",
        "estado": "completo",
        "fecha": datetime.today().strftime("%Y-%m-%d"),
    }


def tiene_frontmatter(contenido: str) -> bool:
    """Comprueba si el archivo ya tiene bloque YAML al inicio."""
    return contenido.startswith("---")


def construir_frontmatter(meta: dict) -> str:
    """Construye el bloque YAML frontmatter."""
    tags_str = "\n".join(f"  - {t}" for t in meta["tags"])
    return f"""---
tags:
{tags_str}
modulo: "{meta['modulo']}"
subseccion: "{meta['subseccion']}"
leccion: "{meta['leccion']}"
tipo: {meta['tipo']}
estado: {meta['estado']}
fecha: {meta['fecha']}
---

"""


def limpiar_wikilinks_cabecera(contenido: str) -> str:
    """
    Elimina la línea de wikilinks al inicio (el patrón antiguo como
    [[BigSchool]],[[Seccion]],[[Subseccion]],[[Titulo]])
    ya que esa información pasa al frontmatter YAML.
    """
    lineas = contenido.split("\n")
    while lineas and re.match(r"^\[\[.*\]\]", lineas[0].strip()):
        lineas = lineas[1:]
    while lineas and lineas[0].strip() == "":
        lineas = lineas[1:]
    return "\n".join(lineas)


def inyectar_frontmatter(ruta: Path) -> bool:
    """Añade frontmatter YAML a una nota si no lo tiene ya."""
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            contenido = f.read()

        if tiene_frontmatter(contenido):
            return False  # Ya tiene frontmatter, no tocar

        meta = extraer_metadatos_desde_ruta(ruta)
        contenido_limpio = limpiar_wikilinks_cabecera(contenido)
        nuevo_contenido = construir_frontmatter(meta) + contenido_limpio

        with open(ruta, "w", encoding="utf-8") as f:
            f.write(nuevo_contenido)

        return True

    except Exception as e:
        print(f"Error procesando {ruta.name}: {e}")
        return False


def generar_moc_por_seccion():
    """
    Genera un archivo MOC (Map of Content) por cada carpeta de módulo.
    Este archivo es el índice navegable de la sección.
    """
    for carpeta_modulo in ORIGEN.iterdir():
        if not carpeta_modulo.is_dir():
            continue

        notas = sorted(carpeta_modulo.rglob("*.md"))
        if not notas:
            continue

        nombre_modulo = carpeta_modulo.name
        moc_path = carpeta_modulo / f"_MOC_{nombre_modulo}.md"

        with open(moc_path, "w", encoding="utf-8") as f:
            f.write(f"---\ntags:\n  - moc\n  - bigschool\ntipo: indice\n---\n\n")
            f.write(f"# Indice: {nombre_modulo}\n\n")

            # Agrupar por subcarpeta
            subcarpetas = {}
            for nota in notas:
                sub = nota.parent.name if nota.parent != carpeta_modulo else nombre_modulo
                subcarpetas.setdefault(sub, []).append(nota)

            for sub, archivos in subcarpetas.items():
                if sub != nombre_modulo:
                    f.write(f"\n## {sub}\n\n")
                for archivo in archivos:
                    if "_MOC_" not in archivo.name:
                        f.write(f"- [[{archivo.stem}]]\n")

        print(f"MOC generado: {moc_path.name}")


def generar_indice_global():
    """Genera el índice global del vault con estructura jerárquica."""
    indice_path = ORIGEN / "00_INDICE_GLOBAL.md"
    with open(indice_path, "w", encoding="utf-8") as f:
        f.write("---\ntags:\n  - moc\n  - indice-global\ntipo: indice\n---\n\n")
        f.write("# BigSchool - Red de Conocimiento\n\n")
        f.write("> Master en Desarrollo con IA - BigSchool\n\n")

        for carpeta in sorted(ORIGEN.iterdir()):
            if not carpeta.is_dir():
                continue
            f.write(f"\n## {carpeta.name}\n\n")
            moc_file = carpeta / f"_MOC_{carpeta.name}.md"
            if moc_file.exists():
                f.write(f"- [[_MOC_{carpeta.name}|Indice de {carpeta.name}]]\n")

            for nota in sorted(carpeta.rglob("*.md")):
                if "_MOC_" not in nota.name and "00_INDICE" not in nota.name:
                    nivel = len(nota.relative_to(carpeta).parts)
                    indent = "  " * (nivel - 1)
                    f.write(f"{indent}- [[{nota.stem}]]\n")

    print(f"Indice global generado: {indice_path.name}")


def ejecutar():
    if not ORIGEN.exists():
        print(f"ERROR: La ruta no existe: {ORIGEN}")
        return

    print(f"Escaneando vault en: {ORIGEN}")
    todas_las_notas = list(ORIGEN.rglob("*.md"))
    print(f"Notas encontradas: {len(todas_las_notas)}")

    # Paso 1: Inyectar frontmatter en notas sin él
    print("\n--- Paso 1: Inyectando frontmatter YAML ---")
    actualizadas = 0
    for nota in todas_las_notas:
        if "_MOC_" in nota.name or "00_INDICE" in nota.name:
            continue
        if inyectar_frontmatter(nota):
            actualizadas += 1
            print(f"  Frontmatter añadido: {nota.stem}")

    print(f"Notas actualizadas con frontmatter: {actualizadas}")

    # Paso 2: Generar MOCs por sección
    print("\n--- Paso 2: Generando MOCs por sección ---")
    generar_moc_por_seccion()

    # Paso 3: Generar índice global
    print("\n--- Paso 3: Generando índice global ---")
    generar_indice_global()

    print("\nProceso completado.")
    print("Siguiente paso recomendado: instala el plugin Dataview en Obsidian.")


if __name__ == "__main__":
    ejecutar()
