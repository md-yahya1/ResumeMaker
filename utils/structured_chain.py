from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.prompts import BasePromptTemplate
from langchain_core.runnables import RunnableSerializable
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel


def build_structured_chain(
    prompt: BasePromptTemplate,
    llm: BaseChatModel,
    output_model: type[BaseModel],
    parser: PydanticOutputParser | None = None,
) -> RunnableSerializable:
    """
    Build a reusable LCEL chain for structured outputs.

    This uses JSON mode rather than schema-based structured output because
    Hugging Face Inference Providers are more reliable with simple JSON mode.
    The dedicated Pydantic parser then provides strict validation and typing.
    """
    if parser is None:
        parser = PydanticOutputParser(pydantic_object=output_model)

    structured_llm = llm.with_structured_output(
        schema=output_model,
        method="json_mode",
    )

    def _coerce_to_model(value):
        if isinstance(value, output_model):
            return value
        if isinstance(value, dict):
            return output_model.model_validate(value)
        if isinstance(value, list):
            # Handle case where LLM returns list directly instead of wrapped model
            # Try to wrap it as the first field of the output model
            fields = output_model.model_fields
            first_field_name = next(iter(fields.keys()))
            return output_model.model_validate({first_field_name: value})
        return parser.parse(value)

    return prompt | structured_llm | _coerce_to_model
