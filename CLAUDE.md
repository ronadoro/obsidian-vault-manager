# Proyecto: Enlazador de Vault Obsidian

## Proposito
Script Python que procesa un vault de Obsidian para el curso BigSchool (Master en Desarrollo con IA).
Inyecta frontmatter YAML en notas sin metadatos, genera MOCs por modulo e indice global.

## Contexto obligatorio — leer al inicio de cada sesion

- [context/proyecto.md](context/proyecto.md) — descripcion completa del proyecto y sus objetivos
- [context/vault_estructura.md](context/vault_estructura.md) — snapshot del vault: modulos, subcarpetas, conteo de notas
- [context/reglas_enlazador.md](context/reglas_enlazador.md) — logica de negocio del enlazador

## Archivos clave

- [enlazador.py](enlazador.py) — logica principal (frontmatter, MOCs, indice global)
- [config.yaml](config.yaml) — ruta del vault y mapa de modulos a tags (NO commitear)
- [config.example.yaml](config.example.yaml) — plantilla publica de config.yaml
- [generar_contexto.py](generar_contexto.py) — regenera context/vault_estructura.md desde el vault real

## Comandos habituales

```powershell
# Ejecutar el enlazador sobre el vault
python enlazador.py

# Regenerar el snapshot de contexto (despues de agregar notas al vault)
python generar_contexto.py
```

## Restricciones importantes

- `config.yaml` esta en `.gitignore` — contiene ruta local absoluta, nunca va al repo
- El enlazador NO modifica notas que ya tienen frontmatter (`---` al inicio)
- Los archivos `_MOC_*` y `00_INDICE_GLOBAL.md` son generados — no editarlos a mano
- El vault esta en OneDrive: `C:/Users/ronal/OneDrive/Documentos/Obsidian Vault/BigSchool`
