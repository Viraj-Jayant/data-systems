
from enum import Enum
from dataclasses import dataclass, field

class Modality(str, Enum):
    TEXT = "text"
    IMAGE = "image"
    PDF = "pdf"
    AUDIO = "audio"
    VIDEO = "video"


class DocumentFormat(str, Enum):
    PDF = "pdf"
    DOCX = "docx"
    MD = "md"
    TXT = "txt"
    CSV = "csv"
    XLSX = "xlsx"


class Capability(str, Enum):
    STRUCTURED_OUTPUT = "structured_output"
    FUNCTION_CALLING = "function_calling"
    JSON_MODE = "json_mode"
    LONG_CONTEXT = "long_context"
    REASONING = "reasoning"

@dataclass
class ModelCapability:

    provider: str
    model_id: str

    modalities: set[Modality] = field(default_factory=set)

    document_formats: set[DocumentFormat] = field(
        default_factory=set
    )

    capabilities: set[Capability] = field(
        default_factory=set
    )

    max_context_tokens: int | None = None

    max_output_tokens: int | None = None

    supports_native_document_input: bool = False
