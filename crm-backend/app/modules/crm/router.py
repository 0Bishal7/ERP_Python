# import uuid
 
# from fastapi import APIRouter, Depends, Query, Request
# from sqlalchemy import func, or_, select
# from sqlalchemy.ext.asyncio import AsyncSession
 
# from app.core.database import get_db
# from app.core.errors import api_error
# from app.core.schemas import Page
# from app.shared.audit import service as audit
# from app.shared.auth.dependencies import client_ip, require
# from app.shared.auth.principal import Principal
# from app.shared.rbac.scope import apply_scope, scope_for
# from app.shared.users.models import User
# from .models import Lead
# from .schemas import LeadCreate, LeadOut, LeadUpdate
 
# router = APIRouter(prefix="/crm", tags=["crm"])
 
 
# @router.get("/ping")
# async def crm_ping(p: Principal = Depends(require("crm.lead.view"))):
#     return {"module": "crm", "user": p.user.email, "scope": scope_for(p)}
 
 
# async def _lead_or_404(db: AsyncSession, lead_id: uuid.UUID, p: Principal) -> Lead:
#     stmt = apply_scope(select(Lead), Lead.owner_id, p).where(Lead.id == lead_id)
#     lead = await db.scalar(stmt)
#     if lead is None:
#         raise api_error(404, "lead_not_found", "Lead not found")
#     return lead
 
 
# def _check_owner_scope(owner: User, actor: Principal) -> None:
#     if actor.is_admin:
#         return
#     if actor.user.user_type == "manager":
#         if owner.id != actor.user.id and owner.manager_id != actor.user.id:
#             raise api_error(403, "lead_assign_out_of_scope", "You can only assign leads within your team")
#     elif owner.id != actor.user.id:
#         raise api_error(403, "lead_assign_out_of_scope", "You can only assign leads to yourself")
 
 
# @router.get("/leads", response_model=Page[LeadOut])
# async def list_leads(
#     page: int = Query(1, ge=1),
#     page_size: int = Query(25, ge=1, le=100),
#     q: str | None = Query(None, max_length=150),
#     status: str | None = Query(None, max_length=30),
#     p: Principal = Depends(require("crm.lead.view")),
#     db: AsyncSession = Depends(get_db),
# ):
#     stmt = apply_scope(select(Lead), Lead.owner_id, p)
#     count = apply_scope(select(func.count()).select_from(Lead), Lead.owner_id, p)
#     if q and q.strip():
#         needle = f"%{q.strip().lower()}%"
#         match = or_(
#             func.lower(Lead.company_name).like(needle),
#             func.lower(Lead.contact_name).like(needle),
#             func.lower(Lead.email).like(needle),
#         )
#         stmt, count = stmt.where(match), count.where(match)
#     if status:
#         stmt, count = stmt.where(Lead.status == status), count.where(Lead.status == status)
#     total = await db.scalar(count) or 0
#     rows = (await db.scalars(stmt.order_by(Lead.updated_at.desc()).offset((page - 1) * page_size).limit(page_size))).unique().all()
#     return Page(items=[LeadOut.from_lead(lead) for lead in rows], total=total, page=page, page_size=page_size)
 
 
# @router.post("/leads", response_model=LeadOut, status_code=201)
# async def create_lead(
#     body: LeadCreate,
#     request: Request,
#     p: Principal = Depends(require("crm.lead.create")),
#     db: AsyncSession = Depends(get_db),
# ):
#     owner_id = body.owner_id or p.user.id
#     if owner_id != p.user.id and not p.can("crm.lead.assign"):
#         raise api_error(403, "lead_assign_forbidden", "You do not have permission to assign leads")
#     owner = await db.get(User, owner_id)
#     if owner is None or not owner.is_active:
#         raise api_error(400, "lead_owner_not_found", "Lead owner is not an active user")
#     if not p.is_admin and owner.organization_id != p.user.organization_id:
#         raise api_error(400, "lead_owner_not_found", "Lead owner is not in your organization")
#     _check_owner_scope(owner, p)
 
#     fields = body.model_dump(exclude={"owner_id"})
#     fields["company_name"] = fields["company_name"].strip()
#     fields["contact_name"] = fields["contact_name"].strip()
#     if not fields["company_name"] or not fields["contact_name"]:
#         raise api_error(422, "invalid_lead", "Company name and contact name cannot be empty")
#     if fields.get("email"):
#         fields["email"] = str(fields["email"]).strip().lower()
#     lead = Lead(
#         **fields,
#         organization_id=p.user.organization_id,
#         owner_id=owner_id,
#         created_by_id=p.user.id,
#     )
#     lead.owner = owner
#     db.add(lead)
#     await db.flush()
#     audit.record(db, action="crm.lead.create", user_id=p.user.id, entity="lead", entity_id=lead.id,
#                  details={"company_name": lead.company_name, "owner_id": str(owner_id)}, ip=client_ip(request))
#     await db.commit()
#     await db.refresh(lead)
#     return LeadOut.from_lead(lead)
 
 
# @router.get("/leads/{lead_id}", response_model=LeadOut)
# async def get_lead(
#     lead_id: uuid.UUID,
#     p: Principal = Depends(require("crm.lead.view")),
#     db: AsyncSession = Depends(get_db),
# ):
#     return LeadOut.from_lead(await _lead_or_404(db, lead_id, p))
 
 
# @router.patch("/leads/{lead_id}", response_model=LeadOut)
# async def update_lead(
#     lead_id: uuid.UUID,
#     body: LeadUpdate,
#     request: Request,
#     p: Principal = Depends(require("crm.lead.update")),
#     db: AsyncSession = Depends(get_db),
# ):
#     lead = await _lead_or_404(db, lead_id, p)
#     changes = body.model_dump(exclude_unset=True)
#     if "owner_id" in changes:
#         owner_id = changes.pop("owner_id")
#         if not p.can("crm.lead.assign"):
#             raise api_error(403, "lead_assign_forbidden", "You do not have permission to assign leads")
#         owner = await db.get(User, owner_id) if owner_id else None
#         if owner is None or not owner.is_active:
#             raise api_error(400, "lead_owner_not_found", "Lead owner is not an active user")
#         if not p.is_admin and owner.organization_id != p.user.organization_id:
#             raise api_error(400, "lead_owner_not_found", "Lead owner is not in your organization")
#         _check_owner_scope(owner, p)
#         lead.owner_id = owner_id
#         lead.owner = owner
#     for key, value in changes.items():
#         if key in {"company_name", "contact_name", "status"}:
#             if value is None or not value.strip():
#                 raise api_error(422, "invalid_lead", f"{key} cannot be empty")
#         normalized = str(value).strip().lower() if key == "email" and value else value.strip() if isinstance(value, str) else value
#         setattr(lead, key, normalized)
#     audit.record(db, action="crm.lead.update", user_id=p.user.id, entity="lead", entity_id=lead.id,
#                  details={"fields": sorted(changes)}, ip=client_ip(request))
#     await db.commit()
#     await db.refresh(lead)
#     return LeadOut.from_lead(lead)
 
 
# @router.delete("/leads/{lead_id}", status_code=204)
# async def delete_lead(
#     lead_id: uuid.UUID,
#     request: Request,
#     p: Principal = Depends(require("crm.lead.delete")),
#     db: AsyncSession = Depends(get_db),
# ):
#     lead = await _lead_or_404(db, lead_id, p)
#     audit.record(db, action="crm.lead.delete", user_id=p.user.id, entity="lead", entity_id=lead.id,
#                  details={"company_name": lead.company_name}, ip=client_ip(request))
#     await db.delete(lead)
#     await db.commit()




import uuid
 
from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession
 
from app.core.database import get_db
from app.core.errors import api_error
from app.core.schemas import Page
from app.shared.audit import service as audit
from app.shared.auth.dependencies import client_ip, require
from app.shared.auth.principal import Principal
from app.shared.rbac.scope import apply_scope, scope_for
from app.shared.users.models import User
from .models import Lead
from .models import Deal
from .schemas import LeadCreate, LeadOut, LeadUpdate
from .schemas import DealCreate, DealOut, DealUpdate

 
router = APIRouter(prefix="/crm", tags=["crm"])


def _normalize_fields(fields: dict) -> dict:
    """Normalize incoming lead payload fields before persistence."""
    for key, value in fields.items():
        if value is None:
            continue
        # Trim any free-text string field
        if isinstance(value, str):
            fields[key] = value.strip()
        # Lowercase email-like fields
        if key in {"email", "lead_generator_email"} and isinstance(fields[key], str):
            fields[key] = fields[key].lower()
    return fields
 
 
@router.get("/ping")
async def crm_ping(p: Principal = Depends(require("crm.lead.view"))):
    return {"module": "crm", "user": p.user.email, "scope": scope_for(p)}

async def _deal_or_404(db: AsyncSession, deal_id: uuid.UUID, p: Principal) -> Deal:
    stmt = apply_scope(select(Deal), Deal.owner_id, p).where(Deal.id == deal_id)
    deal = await db.scalar(stmt)
    if deal is None:
        raise api_error(404, "deal_not_found", "Deal not found")
    return deal


def _check_owner_scope(owner: User, actor: Principal) -> None:
    if actor.is_admin:
        return
    if actor.user.user_type == "manager":
        if owner.id != actor.user.id and owner.manager_id != actor.user.id:
            raise api_error(403, "deal_assign_out_of_scope", "You can only assign deals within your team")
    elif owner.id != actor.user.id:
        raise api_error(403, "deal_assign_out_of_scope", "You can only assign deals to yourself")


@router.get("/deals", response_model=Page[DealOut])
async def list_deals(
    page: int = Query(1, ge=1),
    page_size: int = Query(25, ge=1, le=100),
    q: str | None = Query(None, max_length=150),
    stage: str | None = Query(None, max_length=50),
    p: Principal = Depends(require("crm.deal.view")),
    db: AsyncSession = Depends(get_db),
):
    stmt = apply_scope(select(Deal), Deal.owner_id, p)
    count = apply_scope(select(func.count()).select_from(Deal), Deal.owner_id, p)
    if q and q.strip():
        needle = f"%{q.strip().lower()}%"
        match = or_(
            func.lower(Deal.deal_name).like(needle),
            func.lower(Deal.contact_name).like(needle),
            func.lower(Deal.contact_number).like(needle),
            func.lower(Deal.gstin).like(needle),
            func.lower(Deal.pan).like(needle),
        )
        stmt, count = stmt.where(match), count.where(match)
    if stage:
        stmt, count = stmt.where(Deal.stage == stage), count.where(Deal.stage == stage)
    total = await db.scalar(count) or 0
    rows = (await db.scalars(stmt.order_by(Deal.updated_at.desc()).offset((page - 1) * page_size).limit(page_size))).unique().all()
    return Page(items=[DealOut.from_deal(deal) for deal in rows], total=total, page=page, page_size=page_size)


@router.post("/deals", response_model=DealOut, status_code=201)
async def create_deal(
    body: DealCreate,
    request: Request,
    p: Principal = Depends(require("crm.deal.create")),
    db: AsyncSession = Depends(get_db),
):
    owner_id = body.owner_id or p.user.id
    if owner_id != p.user.id and not p.can("crm.deal.assign"):
        raise api_error(403, "deal_assign_forbidden", "You do not have permission to assign deals")
    owner = await db.get(User, owner_id)
    if owner is None or not owner.is_active:
        raise api_error(400, "deal_owner_not_found", "Deal owner is not an active user")
    if not p.is_admin and owner.organization_id != p.user.organization_id:
        raise api_error(400, "deal_owner_not_found", "Deal owner is not in your organization")
    _check_owner_scope(owner, p)

    fields = _normalize_fields(body.model_dump(exclude={"owner_id"}))
    if not fields.get("deal_name"):
        raise api_error(422, "invalid_deal", "Deal name cannot be empty")

    deal = Deal(
        **fields,
        organization_id=p.user.organization_id,
        owner_id=owner_id,
        created_by_id=p.user.id,
    )
    deal.owner = owner
    db.add(deal)
    await db.flush()
    audit.record(db, action="crm.deal.create", user_id=p.user.id, entity="deal", entity_id=deal.id,
                 details={"deal_name": deal.deal_name, "owner_id": str(owner_id)}, ip=client_ip(request))
    await db.commit()
    await db.refresh(deal)
    return DealOut.from_deal(deal)


@router.get("/deals/{deal_id}", response_model=DealOut)
async def get_deal(
    deal_id: uuid.UUID,
    p: Principal = Depends(require("crm.deal.view")),
    db: AsyncSession = Depends(get_db),
):
    return DealOut.from_deal(await _deal_or_404(db, deal_id, p))


@router.patch("/deals/{deal_id}", response_model=DealOut)
async def update_deal(
    deal_id: uuid.UUID,
    body: DealUpdate,
    request: Request,
    p: Principal = Depends(require("crm.deal.update")),
    db: AsyncSession = Depends(get_db),
):
    deal = await _deal_or_404(db, deal_id, p)
    changes = body.model_dump(exclude_unset=True)
    if "owner_id" in changes:
        owner_id = changes.pop("owner_id")
        if not p.can("crm.deal.assign"):
            raise api_error(403, "deal_assign_forbidden", "You do not have permission to assign deals")
        owner = await db.get(User, owner_id) if owner_id else None
        if owner is None or not owner.is_active:
            raise api_error(400, "deal_owner_not_found", "Deal owner is not an active user")
        if not p.is_admin and owner.organization_id != p.user.organization_id:
            raise api_error(400, "deal_owner_not_found", "Deal owner is not in your organization")
        _check_owner_scope(owner, p)
        deal.owner_id = owner_id
        deal.owner = owner

    changes = _normalize_fields(changes)
    for key, value in changes.items():
        if key in {"deal_name", "stage"}:
            if value is None or not str(value).strip():
                raise api_error(422, "invalid_deal", f"{key} cannot be empty")
        setattr(deal, key, value)

    audit.record(db, action="crm.deal.update", user_id=p.user.id, entity="deal", entity_id=deal.id,
                 details={"fields": sorted(changes)}, ip=client_ip(request))
    await db.commit()
    await db.refresh(deal)
    return DealOut.from_deal(deal)


@router.delete("/deals/{deal_id}", status_code=204)
async def delete_deal(
    deal_id: uuid.UUID,
    request: Request,
    p: Principal = Depends(require("crm.deal.delete")),
    db: AsyncSession = Depends(get_db),
):
    deal = await _deal_or_404(db, deal_id, p)
    audit.record(db, action="crm.deal.delete", user_id=p.user.id, entity="deal", entity_id=deal.id,
                 details={"deal_name": deal.deal_name}, ip=client_ip(request))
    await db.delete(deal)
    await db.commit()
 
 
async def _lead_or_404(db: AsyncSession, lead_id: uuid.UUID, p: Principal) -> Lead:
    stmt = apply_scope(select(Lead), Lead.owner_id, p).where(Lead.id == lead_id)
    lead = await db.scalar(stmt)
    if lead is None:
        raise api_error(404, "lead_not_found", "Lead not found")
    return lead
 
 
def _check_owner_scope(owner: User, actor: Principal) -> None:
    if actor.is_admin:
        return
    if actor.user.user_type == "manager":
        if owner.id != actor.user.id and owner.manager_id != actor.user.id:
            raise api_error(403, "lead_assign_out_of_scope", "You can only assign leads within your team")
    elif owner.id != actor.user.id:
        raise api_error(403, "lead_assign_out_of_scope", "You can only assign leads to yourself")
 
 
@router.get("/leads", response_model=Page[LeadOut])
async def list_leads(
    page: int = Query(1, ge=1),
    page_size: int = Query(25, ge=1, le=100),
    q: str | None = Query(None, max_length=150),
    status: str | None = Query(None, max_length=30),
    p: Principal = Depends(require("crm.lead.view")),
    db: AsyncSession = Depends(get_db),
):
    stmt = apply_scope(select(Lead), Lead.owner_id, p)
    count = apply_scope(select(func.count()).select_from(Lead), Lead.owner_id, p)
    if q and q.strip():
        needle = f"%{q.strip().lower()}%"
        match = or_(
            func.lower(Lead.company_name).like(needle),
            func.lower(Lead.contact_name).like(needle),
            func.lower(Lead.email).like(needle),
            func.lower(Lead.lead_generator_email).like(needle),
            func.lower(Lead.tender_id).like(needle),
        )
        stmt, count = stmt.where(match), count.where(match)
    if status:
        stmt, count = stmt.where(Lead.status == status), count.where(Lead.status == status)
    total = await db.scalar(count) or 0
    rows = (await db.scalars(stmt.order_by(Lead.updated_at.desc()).offset((page - 1) * page_size).limit(page_size))).unique().all()
    return Page(items=[LeadOut.from_lead(lead) for lead in rows], total=total, page=page, page_size=page_size)
 
 
@router.post("/leads", response_model=LeadOut, status_code=201)
async def create_lead(
    body: LeadCreate,
    request: Request,
    p: Principal = Depends(require("crm.lead.create")),
    db: AsyncSession = Depends(get_db),
):
    owner_id = body.owner_id or p.user.id
    if owner_id != p.user.id and not p.can("crm.lead.assign"):
        raise api_error(403, "lead_assign_forbidden", "You do not have permission to assign leads")
    owner = await db.get(User, owner_id)
    if owner is None or not owner.is_active:
        raise api_error(400, "lead_owner_not_found", "Lead owner is not an active user")
    if not p.is_admin and owner.organization_id != p.user.organization_id:
        raise api_error(400, "lead_owner_not_found", "Lead owner is not in your organization")
    _check_owner_scope(owner, p)
 
    fields = _normalize_fields(body.model_dump(exclude={"owner_id"}))
    fields["company_name"] = fields["company_name"].strip()
    fields["contact_name"] = fields["contact_name"].strip()
    if not fields["company_name"] or not fields["contact_name"]:
        raise api_error(422, "invalid_lead", "Company name and contact name cannot be empty")
 
    lead = Lead(
        **fields,
        organization_id=p.user.organization_id,
        owner_id=owner_id,
        created_by_id=p.user.id,
    )
    lead.owner = owner
    db.add(lead)
    await db.flush()
    audit.record(db, action="crm.lead.create", user_id=p.user.id, entity="lead", entity_id=lead.id,
                 details={"company_name": lead.company_name, "owner_id": str(owner_id)}, ip=client_ip(request))
    await db.commit()
    await db.refresh(lead)
    return LeadOut.from_lead(lead)
 
 
@router.get("/leads/{lead_id}", response_model=LeadOut)
async def get_lead(
    lead_id: uuid.UUID,
    p: Principal = Depends(require("crm.lead.view")),
    db: AsyncSession = Depends(get_db),
):
    return LeadOut.from_lead(await _lead_or_404(db, lead_id, p))
 
 
@router.patch("/leads/{lead_id}", response_model=LeadOut)
async def update_lead(
    lead_id: uuid.UUID,
    body: LeadUpdate,
    request: Request,
    p: Principal = Depends(require("crm.lead.update")),
    db: AsyncSession = Depends(get_db),
):
    lead = await _lead_or_404(db, lead_id, p)
    changes = body.model_dump(exclude_unset=True)
    if "owner_id" in changes:
        owner_id = changes.pop("owner_id")
        if not p.can("crm.lead.assign"):
            raise api_error(403, "lead_assign_forbidden", "You do not have permission to assign leads")
        owner = await db.get(User, owner_id) if owner_id else None
        if owner is None or not owner.is_active:
            raise api_error(400, "lead_owner_not_found", "Lead owner is not an active user")
        if not p.is_admin and owner.organization_id != p.user.organization_id:
            raise api_error(400, "lead_owner_not_found", "Lead owner is not in your organization")
        _check_owner_scope(owner, p)
        lead.owner_id = owner_id
        lead.owner = owner
 
    changes = _normalize_fields(changes)
    for key, value in changes.items():
        if key in {"company_name", "contact_name", "status"}:
            if value is None or not str(value).strip():
                raise api_error(422, "invalid_lead", f"{key} cannot be empty")
        setattr(lead, key, value)

    audit.record(db, action="crm.lead.update", user_id=p.user.id, entity="lead", entity_id=lead.id,
                 details={"fields": sorted(changes)}, ip=client_ip(request))
    await db.commit()
    await db.refresh(lead)
    return LeadOut.from_lead(lead)
 
 
@router.delete("/leads/{lead_id}", status_code=204)
async def delete_lead(
    lead_id: uuid.UUID,
    request: Request,
    p: Principal = Depends(require("crm.lead.delete")),
    db: AsyncSession = Depends(get_db),
):
    lead = await _lead_or_404(db, lead_id, p)
    audit.record(db, action="crm.lead.delete", user_id=p.user.id, entity="lead", entity_id=lead.id,
                 details={"company_name": lead.company_name}, ip=client_ip(request))
    await db.delete(lead)
    await db.commit()