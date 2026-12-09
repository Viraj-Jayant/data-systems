from data_systems.shared.contracts.ai.llm.capabilities import (
    Modality, 
    Capability, 
    ModelCapability, 
    DocumentFormat
)

MODEL_REGISTRY = {
    "gemini-flash": ModelCapability(
        provider="google",
        model_id="gemini-3.8-flash",
        modalities={
            Modality.TEXT,
            Modality.IMAGE,
            Modality.PDF,
        },
        document_formats={
            DocumentFormat.PDF,
            DocumentFormat.TXT,
            DocumentFormat.MD,
        },
        capabilities={
            Capability.STRUCTURED_OUTPUT,
            Capability.FUNCTION_CALLING,
            Capability.JSON_MODE,
        },
        supports_native_document_input=True,
    )
}