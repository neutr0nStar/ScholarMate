import os
from fastapi import APIRouter, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from sqlmodel import select

from backend.core.db import SessionDep
from backend.core.settings import settings
from backend.schemas.paper import PaperModel
from backend.services.paper_parser import hash_pdf_file, pdf_to_md

router = APIRouter(prefix="/papers", tags=["papers"])


@router.get("/")
async def get_all_papers(session: SessionDep, skip: int = 0, limit: int = 10):
    stmt = select(PaperModel).offset(skip).limit(limit)
    result = session.exec(stmt).all()
    return {"papers": result}


@router.get("/{paper_id}")
async def get_paper(session: SessionDep, paper_id: str):
    paper = session.get(PaperModel, paper_id)
    if not paper:
        return HTTPException(status_code=404, detail="Paper not found")
    return paper


@router.get("/md/{paper_id}")
async def get_paper_markdown(paper_id: str):
    file_path = os.path.join(settings.UPLOAD_DIR, f"{paper_id}.md")
    if not os.path.exists(file_path):
        return HTTPException(status_code=404, detail="Paper not found")
    with open(file_path, "r", encoding="utf-8") as f:
        return {"markdown": f.read()}


@router.get("/pdf/{paper_id}")
async def get_paper_pdf(paper_id: str):
    file_path = os.path.join(settings.UPLOAD_DIR, f"{paper_id}.pdf")
    if not os.path.exists(file_path):
        return HTTPException(status_code=404, detail="Paper not found")
    return FileResponse(file_path, media_type="application/pdf")


@router.post("/")
async def create_paper(session: SessionDep, file: UploadFile = File()):
    try:
        contents = await file.read()
        file_name = await hash_pdf_file(contents)
        file_name += ".pdf"
        file_path = os.path.join(settings.UPLOAD_DIR, file_name)

        # Check if file already exists
        if os.path.exists(file_path):
            return HTTPException(status_code=409, detail="File already exists")

        # Create if it doesn't
        with open(file_path, "wb") as f:
            f.write(contents)

        # Convert to markdown
        await pdf_to_md(file_path)

        paper = PaperModel(id=file_name.split(".")[0])
        session.add(paper)
        session.commit()
        session.refresh(paper)

        return paper

    except Exception as e:
        return HTTPException(
            status_code=500, detail=f"Unable to process file, {str(e)}"
        )


@router.put("/{paper_id}")
def update_paper(paper_id: str): ...


@router.delete("/{paper_id}")
def delete_paper(paper_id: str, session: SessionDep):
    paper = session.get(PaperModel, paper_id)
    if paper:
        # pdf file
        file_path = os.path.join(settings.UPLOAD_DIR, f"{paper_id}.pdf")
        if os.path.exists(file_path):
            os.remove(file_path)

        # md file
        md_file_path = os.path.join(settings.UPLOAD_DIR, f"{paper_id}.md")
        if os.path.exists(md_file_path):
            os.remove(md_file_path)

        session.delete(paper)
        session.commit()
        return {"message": "Paper deleted successfully"}
    else:
        raise HTTPException(status_code=404, detail="Paper not found")
