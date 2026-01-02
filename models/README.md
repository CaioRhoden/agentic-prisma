# Models

This folder contais de models being used as the agents for the text generation tasks.

## OpenrouterNemotron

This model is a LangChain chat model wrapper for the [Nemotron 3 Nano 30B A3B model](https://openrouter.ai/nvidia/nemotron-3-nano-30b-a3b:free) hosted on OpenRouter. It allows users to interact with the Nemotron model through LangChain's chat interface. To be able to use it is required the the env variable `OPENROUTER_API_KEY` to be set with a valid OpenRouter API key for this model.