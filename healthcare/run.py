from autogen_ext.models.ollama import OllamaChatCompletionClient

from healthcare.agents import (
    create_medical_records_agent,
    create_clinical_analysis_agent,
    create_orchestrator,
)


def create_model_client():
    return OllamaChatCompletionClient(
        model="llama3.2:1b",
        host="http://localhost:11434",
    )


async def main():
    # Create the model client
    model_client = create_model_client()

    # Create specialized agents
    medical_records_agent = create_medical_records_agent(model_client)

    clinical_analysis_agent = create_clinical_analysis_agent(model_client)

    # Create orchestrator
    orchestrator = create_orchestrator(
        model_client,
        medical_records_agent,
        clinical_analysis_agent,
    )

    from autogen_agentchat.ui import Console
    result = await orchestrator.run(
        task="""
        Prepare a discharge assessment for patient P-1042.

        IMPORTANT: Follow this sequence:

        1. First, call the Medical Records Agent.
        2. Retrieve the patient record.
        3. Retrieve medication history.
        4. Retrieve laboratory results.
        5. Retrieve discharge guidelines.
        6. Collect all retrieved information.
        7. Only AFTER collecting the information, call
           the Clinical Analysis Agent.
        8. Provide the final assessment.

        Do not call the Clinical Analysis Agent before
        retrieving the patient information.
        """
    )

    for message in result.messages:
        print(f"\n[{message.source}]")
        print(message.content)


    # We'll connect clinical analysis in the next step.

    await model_client.close()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())