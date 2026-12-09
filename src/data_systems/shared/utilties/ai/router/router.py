from data_systems.shared.contracts.ai.llm.capabilities import Modality, DocumentFormat
from data_systems.shared.contracts.ai.llm.registry import MODEL_REGISTRY

def find_compatible_models(
    required_modalities: set[Modality],
    required_formats: set[DocumentFormat] = set()
):
    return [
        model
        for model in MODEL_REGISTRY.values()
        if required_modalities.issubset(model.modalities)
        and required_formats.issubset(model.document_formats)
    ]