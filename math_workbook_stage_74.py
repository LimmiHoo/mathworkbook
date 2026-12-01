# === Stage 74: Система плагинов ===
# Project: MathWorkbook
PLUGIN_REGISTRY = {}


def register_plugin(name, func):
    PLUGIN_REGISTRY[name] = func


def solve_with(name, *args):
    try:
        return PLUGIN_REGISTRY[name](*args)
    except KeyError:
        raise ValueError(f"unknown plugin {name!r}")
