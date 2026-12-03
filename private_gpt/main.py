"""FastAPI app creation, logger configuration and main API routes."""

from llama_index.core import set_global_handler

from private_gpt.di import global_injector
from private_gpt.launcher import create_app

# Add LlamaIndex simple observability
set_global_handler("simple")

app = create_app(global_injector)
