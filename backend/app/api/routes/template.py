from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.dependencies.db import get_db

from app.dependencies.auth import get_current_user

from app.models.user import User

from app.schemas.template import TemplateCreate

from app.services.template_service import (
    create_template,
    get_templates,
    delete_template
)

router = APIRouter()


@router.post("/")
def add_template(
    template: TemplateCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return create_template(
        db,
        template.category,
        template.default_amount,
        current_user.id
    )


@router.get("/")
def fetch_templates(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return get_templates(
        db,
        current_user.id
    )


@router.delete("/{template_id}")
def remove_template(
    template_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    deleted = delete_template(
        db,
        template_id,
        current_user.id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Template not found"
        )

    return {
        "message": "Template deleted"
    }