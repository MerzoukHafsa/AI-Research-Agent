
from typing import Literal
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate


class ClaimCheck(BaseModel):
    claim: str
    status: Literal[
        "supported",
        "contradicted",
        "insufficient_evidence"
    ]
    explanation: str
    source_ids: list[str] = Field(default_factory=list)


class FactCheckResult(BaseModel):
    checks: list[ClaimCheck]


def verify_claims(llm, topic: str, analysis: str, sources: list[dict]):
    prompt = ChatPromptTemplate.from_messages([
        ("system", """
        Tu es un analyste chargé de vérifier des affirmations.

        Pour chaque affirmation importante :
        - Cherche les éléments qui la soutiennent.
        - Cherche les éléments qui la contredisent.
        - Utilise uniquement les sources fournies.
        - Référence les sources avec leurs identifiants S1, S2...
        - Ne fabrique jamais de référence.
        - Si les preuves sont insuffisantes, indique-le.
        - Ne considère pas deux pages reprenant la même source
          comme deux preuves indépendantes.
        """),
        ("human", """
        Sujet : {topic}

        Analyse : {analysis}

        Sources : {sources}

        Vérifie les principales affirmations.
        """)
    ])

    chain = prompt | llm.with_structured_output(FactCheckResult)

    result = chain.invoke({
        "topic": topic,
        "analysis": analysis,
        "sources": str(sources)
    })

    return [check.model_dump() for check in result.checks]
