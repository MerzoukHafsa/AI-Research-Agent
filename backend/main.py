
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel, Field

import logging

from agent import research_agent

from services.pdf_generator import generate_pdf
from services.report_store import (
    save_report,
    get_report,
    get_all_reports
)

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI Research Agent",
    description="Agent intelligent de recherche et de génération de rapports",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class ResearchRequest(BaseModel):

    topic: str = Field(
        min_length=5,
        max_length=500,
        description="Sujet à rechercher"
    )


@app.get("/")
def home():

    return {
        "message": "AI Research Agent is running!",
        "status": "online",
        "version": "1.0.0"
    }


@app.post("/research")
def create_research(request: ResearchRequest):

    try:

        logger.info("Starting research on: %s", request.topic)

        initial_state = {
            "topic": request.topic,
            "search_queries": [],
            "search_results": [],
            "analysis": "",
            "missing_info": [],
            "report": "",
            "iteration": 0,
            "fact_checks": []
        }
        
        result = research_agent.invoke(initial_state)

        raw_sources = result.get("search_results", [])

        sources = [
            {
                "id": source.get("id", ""),
                "title": source.get("title", "Source sans titre"),
                "url": source.get("url", ""),
                "domain": source.get("domain", ""),
                "category": source.get("category", "Unknown"),
                "credibility_score": source.get(
                    "credibility_score",
                    None
                )
            }
            for source in raw_sources
        ]

        report_data = {
            "topic": request.topic,
            "report": result.get("report", ""),
            "analysis": result.get("analysis", ""),
            "missing_information": result.get(
                "missing_info",
                []
            ),
            "research_rounds": result.get(
                "iteration",
                0
            ),
            "sources": sources,
            "fact_checks": result.get(
                "fact_checks",
                []
            )
        }

        report_id = save_report(report_data)

        logger.info(
            "Research completed successfully. Report ID: %s",
            report_id
        )

        return {
            "report_id": report_id,
            **report_data
        }

    except Exception:

        logger.exception("Research agent failed")

        raise HTTPException(
            status_code=500,
            detail="Une erreur est survenue pendant la recherche."
        )


@app.get("/reports")
def list_reports():

    try:

        reports = get_all_reports()

        return {
            "total": len(reports),
            "reports": reports
        }

    except Exception:

        logger.exception("Failed to retrieve reports")

        raise HTTPException(
            status_code=500,
            detail="Impossible de récupérer les rapports."
        )


@app.get("/reports/{report_id}")
def read_report(report_id: str):

    try:

        report = get_report(report_id)

        if report is None:

            raise HTTPException(
                status_code=404,
                detail="Rapport introuvable."
            )

        return report

    except HTTPException:

        raise

    except Exception:

        logger.exception(
            "Failed to retrieve report: %s",
            report_id
        )

        raise HTTPException(
            status_code=500,
            detail="Impossible de récupérer ce rapport."
        )


@app.get("/reports/{report_id}/pdf")
def download_report_pdf(report_id: str):

    try:

        report = get_report(report_id)

        if report is None:

            raise HTTPException(
                status_code=404,
                detail="Rapport introuvable."
            )

        pdf_file = generate_pdf(
            report=report.get("report", ""),
            sources=report.get("sources", [])
        )

        logger.info(
            "PDF generated for report: %s",
            report_id
        )

        return StreamingResponse(
            pdf_file,
            media_type="application/pdf",
            headers={
                "Content-Disposition": (
                    f'attachment; filename="research-{report_id}.pdf"'
                )
            }
        )

    except HTTPException:

        raise

    except Exception:

        logger.exception(
            "PDF generation failed for report: %s",
            report_id
        )

        raise HTTPException(
            status_code=500,
            detail="Impossible de générer le fichier PDF."
        )
