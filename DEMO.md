# Transformers cache rename and PEFT

[Commitkin](https://www.commitkin.com) supplies the historical library comparison here for Transformers and PEFT maintainers. The [consumer demo](https://github.com/commitkin/demo-peft-transformers) runs two existing PEFT cartridge tests. This independent replay has no upstream affiliation.

The default branch packages [c748111b3bb4](https://github.com/huggingface/transformers/commit/c748111b3bb4d97df452f0fe60e63c480beb6fe6). The proposed branch packages [6a9193deabe4](https://github.com/huggingface/transformers/commit/6a9193deabe4ffcf495726897e3f2e651b8bbead), the merge of [Transformers #50585](https://github.com/huggingface/transformers/pull/50585) on November 13, 2026.

The snapshots retain the Apache 2.0 license, README, setup.py and all src files. Of the 981 changed files, 795 are under src. No paths were added or deleted. Non-package material including upstream workflows is excluded. A staging credential in the unrelated testing_utils.py is blank in both trees. The original pyproject.toml is preserved as pyproject.upstream. Commitkin reads the distribution name from the appended discovery section and restores the original manifest before invoking the upstream build.

Before redaction, independent full-archive and reduced builds yielded byte-identical wheels on each side with the same extraction and time settings. The redacted wheels differ only in the test helper and RECORD. Both sets were tested locally with matching outcomes.

GitHub misidentified a public Mistral model class name as an API key at four references. In auto/modeling_auto.py, ministral3/configuration_ministral3.py and mistral3/modeling_mistral3.py, DEMO_MISTRAL_GENERATION_CLASS marks those references. Before building, prepare.py reads the class declaration from mistral3/modular_mistral3.py and restores the exact upstream spelling. The resulting files and wheel bytes are checked against the sanitized snapshot.
