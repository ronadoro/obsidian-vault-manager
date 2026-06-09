"""
Regenera context/vault_estructura.md leyendo el vault real.
Ejecutar despues de agregar notas nuevas al vault:
    python generar_contexto.py
"""
from pathlib import Path
from datetime import datetime
import yaml


def _cargar_config() -> dict:
    config_path = Path(__file__).parent / "config.yaml"
    if not config_path.exists():
        raise FileNotFoundError("config.yaml no encontrado.")
    with open(config_path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def generar_snapshot():
    cfg = _cargar_config()
    vault = Path(cfg["vault_path"])

    if not vault.exists():
        print(f"ERROR: El vault no existe en {vault}")
        return

    modulos = sorted(d for d in vault.iterdir() if d.is_dir())
    total_notas = len(list(vault.rglob("*.md")))
    fecha = datetime.today().strftime("%Y-%m-%d")

    lineas = [
        "# Snapshot del Vault BigSchool",
        f"<!-- Generado: {fecha} | Total notas: {total_notas} | Regenerar con: python generar_contexto.py -->",
        "",
        f"Vault en: `{vault.as_posix()}`",
        "",
    ]

    modulos_en_config = set(cfg.get("modulos", {}).keys())
    modulos_fuera = [m.name for m in modulos if m.name not in modulos_en_config]
    if modulos_fuera:
        lineas += [
            "## Advertencia: modulos fuera de config.yaml",
            "",
            "Los siguientes modulos existen en el vault pero NO estan en config.yaml.",
            "El enlazador les asignara tag `sin-modulo`:",
            "",
        ]
        for m in modulos_fuera:
            lineas.append(f"- `{m}`")
        lineas += ["", "---", ""]

    for modulo in modulos:
        notas_modulo = [
            n for n in modulo.rglob("*.md")
            if "_MOC_" not in n.name and "00_INDICE" not in n.name
        ]
        subcarpetas = sorted(d for d in modulo.iterdir() if d.is_dir())

        lineas.append(f"## {modulo.name} — {len(notas_modulo)} notas")
        lineas.append("")

        if subcarpetas:
            for sub in subcarpetas:
                notas_sub = sorted(
                    n for n in sub.rglob("*.md")
                    if "_MOC_" not in n.name
                )
                lineas.append(f"### {sub.name} — {len(notas_sub)} notas")
                for nota in notas_sub:
                    lineas.append(f"- {nota.stem}")
                lineas.append("")
        else:
            directas = sorted(
                n for n in modulo.iterdir()
                if n.is_file() and n.suffix == ".md"
                and "_MOC_" not in n.name and "00_INDICE" not in n.name
            )
            for nota in directas:
                lineas.append(f"- {nota.stem}")
            lineas.append("")

        lineas += ["---", ""]

    destino = Path(__file__).parent / "context" / "vault_estructura.md"
    destino.write_text("\n".join(lineas), encoding="utf-8")
    print(f"Snapshot generado: {destino}")
    print(f"  Modulos: {len(modulos)} | Notas totales: {total_notas}")


if __name__ == "__main__":
    generar_snapshot()
