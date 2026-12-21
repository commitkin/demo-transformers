"""Restore the original manifest and four class references for the offline build."""
import ast
from pathlib import Path

models = Path("src/transformers/models")
module = models / "mistral3/modular_mistral3.py"
generation_class, = [
    node.name for node in ast.parse(module.read_text()).body
    if isinstance(node, ast.ClassDef) and node.name.endswith("ForConditionalGeneration")
]
for relative, count in [
    ("auto/modeling_auto.py", 2),
    ("ministral3/configuration_ministral3.py", 1),
    ("mistral3/modeling_mistral3.py", 1),
]:
    path = models / relative
    source = path.read_text()
    assert source.count("DEMO_MISTRAL_GENERATION_CLASS") == count
    path.write_text(source.replace("DEMO_MISTRAL_GENERATION_CLASS", generation_class))

Path("pyproject.upstream").replace("pyproject.toml")
