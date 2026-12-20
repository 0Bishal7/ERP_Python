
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
# from .models import Deal
# from .schemas import LeadCreate, LeadOut, LeadUpdate
# from .schemas import DealCreate, DealOut, DealUpdate
# from .models import Contact
# from .schemas import ContactCreate, ContactOut, ContactUpdate

 
# router = APIRouter(prefix="/crm", tags=["crm"])


# def _normalize_fields(fields: dict) -> dict:
#     """Normalize incoming lead payload fields before persistence."""
#     for key, value in fields.items():
#         if value is None:
#             continue
#         # Trim any free-text string field
#         if isinstance(value, str):
#             fields[key] = value.strip()
#         # Lowercase email-like fields
#         if key in {"email", "lead_generator_email"} and isinstance(fields[key], str):
#             fields[key] = fields[key].lower()
#     return fields
 
 
# @router.get("/ping")
# async def crm_ping(p: Principal = Depends(require("crm.lead.view"))):
#     return {"module": "crm", "user": p.user.email, "scope": scope_for(p)}

# async def _deal_or_404(db: AsyncSession, deal_id: uuid.UUID, p: Principal) -> Deal:
#     stmt = apply_scope(select(Deal), Deal.owner_id, p).where(Deal.id == deal_id)
#     deal = await db.scalar(stmt)
#     if deal is None:
#         raise api_error(404, "deal_not_found", "Deal not found")
#     return deal


# def _check_owner_scope(owner: User, actor: Principal) -> None:
#     if actor.is_admin:
#         return
#     if actor.user.user_type == "manager":
#         if owner.id != actor.user.id and owner.manager_id != actor.user.id:
#             raise api_error(403, "deal_assign_out_of_scope", "You can only assign deals within your team")
#     elif owner.id != actor.user.id:
#         raise api_error(403, "deal_assign_out_of_scope", "You can only assign deals to yourself")


# @router.get("/deals", response_model=Page[DealOut])
# async def list_deals(
#     page: int = Query(1, ge=1),
#     page_size: int = Query(25, ge=1, le=100),
#     q: str | None = Query(None, max_length=150),
#     stage: str | None = Query(None, max_length=50),
#     p: Principal = Depends(require("crm.deal.view")),
#     db: AsyncSession = Depends(get_db),
# ):
#     stmt = apply_scope(select(Deal), Deal.owner_id, p)
#     count = apply_scope(select(func.count()).select_from(Deal), Deal.owner_id, p)
#     if q and q.strip():
#         needle = f"%{q.strip().lower()}%"
#         match = or_(
#             func.lower(Deal.deal_name).like(needle),
#             func.lower(Deal.contact_name).like(needle),
#             func.lower(Deal.contact_number).like(needle),
#             func.lower(Deal.gstin).like(needle),
#             func.lower(Deal.pan).like(needle),
#         )
#         stmt, count = stmt.where(match), count.where(match)
#     if stage:
#         stmt, count = stmt.where(Deal.stage == stage), count.where(Deal.stage == stage)
#     total = await db.scalar(count) or 0
#     rows = (await db.scalars(stmt.order_by(Deal.updated_at.desc()).offset((page - 1) * page_size).limit(page_size))).unique().all()
#     return Page(items=[DealOut.from_deal(deal) for deal in rows], total=total, page=page, page_size=page_size)


# @router.post("/deals", response_model=DealOut, status_code=201)
# async def create_deal(
#     body: DealCreate,
#     request: Request,
#     p: Principal = Depends(require("crm.deal.create")),
#     db: AsyncSession = Depends(get_db),
# ):
#     owner_id = body.owner_id or p.user.id
#     if owner_id != p.user.id and not p.can("crm.deal.assign"):
#         raise api_error(403, "deal_assign_forbidden", "You do not have permission to assign deals")
#     owner = await db.get(User, owner_id)
#     if owner is None or not owner.is_active:
#         raise api_error(400, "deal_owner_not_found", "Deal owner is not an active user")
#     if not p.is_admin and owner.organization_id != p.user.organization_id:
#         raise api_error(400, "deal_owner_not_found", "Deal owner is not in your organization")
#     _check_owner_scope(owner, p)

#     fields = _normalize_fields(body.model_dump(exclude={"owner_id"}))
#     if not fields.get("deal_name"):
#         raise api_error(422, "invalid_deal", "Deal name cannot be empty")

#     deal = Deal(
#         **fields,
#         organization_id=p.user.organization_id,
#         owner_id=owner_id,
#         created_by_id=p.user.id,
#     )
#     deal.owner = owner
#     db.add(deal)
#     await db.flush()
#     audit.record(db, action="crm.deal.create", user_id=p.user.id, entity="deal", entity_id=deal.id,
#                  details={"deal_name": deal.deal_name, "owner_id": str(owner_id)}, ip=client_ip(request))
#     await db.commit()
#     await db.refresh(deal)
#     return DealOut.from_deal(deal)


# @router.get("/deals/{deal_id}", response_model=DealOut)
# async def get_deal(
#     deal_id: uuid.UUID,
#     p: Principal = Depends(require("crm.deal.view")),
#     db: AsyncSession = Depends(get_db),
# ):
#     return DealOut.from_deal(await _deal_or_404(db, deal_id, p))


# @router.patch("/deals/{deal_id}", response_model=DealOut)
# async def update_deal(
#     deal_id: uuid.UUID,
#     body: DealUpdate,
#     request: Request,
#     p: Principal = Depends(require("crm.deal.update")),
#     db: AsyncSession = Depends(get_db),
# ):
#     deal = await _deal_or_404(db, deal_id, p)
#     changes = body.model_dump(exclude_unset=True)
#     if "owner_id" in changes:
#         owner_id = changes.pop("owner_id")
#         if not p.can("crm.deal.assign"):
#             raise api_error(403, "deal_assign_forbidden", "You do not have permission to assign deals")
#         owner = await db.get(User, owner_id) if owner_id else None
#         if owner is None or not owner.is_active:
#             raise api_error(400, "deal_owner_not_found", "Deal owner is not an active user")
#         if not p.is_admin and owner.organization_id != p.user.organization_id:
#             raise api_error(400, "deal_owner_not_found", "Deal owner is not in your organization")
#         _check_owner_scope(owner, p)
#         deal.owner_id = owner_id
#         deal.owner = owner

#     changes = _normalize_fields(changes)
#     for key, value in changes.items():
#         if key in {"deal_name", "stage"}:
#             if value is None or not str(value).strip():
#                 raise api_error(422, "invalid_deal", f"{key} cannot be empty")
#         setattr(deal, key, value)

#     audit.record(db, action="crm.deal.update", user_id=p.user.id, entity="deal", entity_id=deal.id,
#                  details={"fields": sorted(changes)}, ip=client_ip(request))
#     await db.commit()
#     await db.refresh(deal)
#     return DealOut.from_deal(deal)


# @router.delete("/deals/{deal_id}", status_code=204)
# async def delete_deal(
#     deal_id: uuid.UUID,
#     request: Request,
#     p: Principal = Depends(require("crm.deal.delete")),
#     db: AsyncSession = Depends(get_db),
# ):
#     deal = await _deal_or_404(db, deal_id, p)
#     audit.record(db, action="crm.deal.delete", user_id=p.user.id, entity="deal", entity_id=deal.id,
#                  details={"deal_name": deal.deal_name}, ip=client_ip(request))
#     await db.delete(deal)
#     await db.commit()
 
 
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
#             func.lower(Lead.lead_generator_email).like(needle),
#             func.lower(Lead.tender_id).like(needle),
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
 
#     fields = _normalize_fields(body.model_dump(exclude={"owner_id"}))
#     fields["company_name"] = fields["company_name"].strip()
#     fields["contact_name"] = fields["contact_name"].strip()
#     if not fields["company_name"] or not fields["contact_name"]:
#         raise api_error(422, "invalid_lead", "Company name and contact name cannot be empty")
 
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
 
#     changes = _normalize_fields(changes)
#     for key, value in changes.items():
#         if key in {"company_name", "contact_name", "status"}:
#             if value is None or not str(value).strip():
#                 raise api_error(422, "invalid_lead", f"{key} cannot be empty")
#         setattr(lead, key, value)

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

# def _normalize_contact_fields(fields: dict) -> dict:
#     """Normalize incoming contact payload fields before persistence."""
#     for key, value in fields.items():
#         if value is None:
#             continue
#         if isinstance(value, str):
#             fields[key] = value.strip()
#         if key in {"email", "secondary_email"} and isinstance(fields[key], str):
#             fields[key] = fields[key].lower()
#     return fields


# async def _contact_or_404(db: AsyncSession, contact_id: uuid.UUID, p: Principal) -> Contact:
#     stmt = apply_scope(select(Contact), Contact.owner_id, p).where(Contact.id == contact_id)
#     contact = await db.scalar(stmt)
#     if contact is None:
#         raise api_error(404, "contact_not_found", "Contact not found")
#     return contact


# def _check_contact_owner_scope(owner: User, actor: Principal) -> None:
#     if actor.is_admin:
#         return
#     if actor.user.user_type == "manager":
#         if owner.id != actor.user.id and owner.manager_id != actor.user.id:
#             raise api_error(403, "contact_assign_out_of_scope", "You can only assign contacts within your team")
#     elif owner.id != actor.user.id:
#         raise api_error(403, "contact_assign_out_of_scope", "You can only assign contacts to yourself")


# @router.get("/contacts", response_model=Page[ContactOut])
# async def list_contacts(
#     page: int = Query(1, ge=1),
#     page_size: int = Query(25, ge=1, le=100),
#     q: str | None = Query(None, max_length=150),
#     contact_type: str | None = Query(None, max_length=50),
#     department_type: str | None = Query(None, max_length=80),
#     p: Principal = Depends(require("crm.contact.view")),
#     db: AsyncSession = Depends(get_db),
# ):
#     stmt = apply_scope(select(Contact), Contact.owner_id, p)
#     count = apply_scope(select(func.count()).select_from(Contact), Contact.owner_id, p)
#     if q and q.strip():
#         needle = f"%{q.strip().lower()}%"
#         match = or_(
#             func.lower(Contact.first_name).like(needle),
#             func.lower(Contact.last_name).like(needle),
#             func.lower(Contact.customer_name).like(needle),
#             func.lower(Contact.email).like(needle),
#             func.lower(Contact.secondary_email).like(needle),
#             func.lower(Contact.mobile_1).like(needle),
#             func.lower(Contact.mobile_2).like(needle),
#             func.lower(Contact.landline_no).like(needle),
#             func.lower(Contact.landline_no_2).like(needle),
#         )
#         stmt, count = stmt.where(match), count.where(match)
#     if contact_type:
#         stmt, count = stmt.where(Contact.contact_type == contact_type), count.where(Contact.contact_type == contact_type)
#     if department_type:
#         stmt, count = stmt.where(Contact.department_type == department_type), count.where(Contact.department_type == department_type)
#     total = await db.scalar(count) or 0
#     rows = (await db.scalars(stmt.order_by(Contact.updated_at.desc()).offset((page - 1) * page_size).limit(page_size))).unique().all()
#     return Page(items=[ContactOut.from_contact(contact) for contact in rows], total=total, page=page, page_size=page_size)


# @router.post("/contacts", response_model=ContactOut, status_code=201)
# async def create_contact(
#     body: ContactCreate,
#     request: Request,
#     p: Principal = Depends(require("crm.contact.create")),
#     db: AsyncSession = Depends(get_db),
# ):
#     owner_id = body.owner_id or p.user.id
#     if owner_id != p.user.id and not p.can("crm.contact.assign"):
#         raise api_error(403, "contact_assign_forbidden", "You do not have permission to assign contacts")
#     owner = await db.get(User, owner_id)
#     if owner is None or not owner.is_active:
#         raise api_error(400, "contact_owner_not_found", "Contact owner is not an active user")
#     if not p.is_admin and owner.organization_id != p.user.organization_id:
#         raise api_error(400, "contact_owner_not_found", "Contact owner is not in your organization")
#     _check_contact_owner_scope(owner, p)

#     fields = _normalize_contact_fields(body.model_dump(exclude={"owner_id"}))
#     fields["last_name"] = (fields.get("last_name") or "").strip()
#     if not fields["last_name"]:
#         raise api_error(422, "invalid_contact", "Last name cannot be empty")

#     contact = Contact(
#         **fields,
#         organization_id=p.user.organization_id,
#         owner_id=owner_id,
#         created_by_id=p.user.id,
#     )
#     contact.owner = owner
#     db.add(contact)
#     await db.flush()
#     audit.record(db, action="crm.contact.create", user_id=p.user.id, entity="contact", entity_id=contact.id,
#                  details={"last_name": contact.last_name, "owner_id": str(owner_id)}, ip=client_ip(request))
#     await db.commit()
#     await db.refresh(contact)
#     return ContactOut.from_contact(contact)


# @router.get("/contacts/{contact_id}", response_model=ContactOut)
# async def get_contact(
#     contact_id: uuid.UUID,
#     p: Principal = Depends(require("crm.contact.view")),
#     db: AsyncSession = Depends(get_db),
# ):
#     return ContactOut.from_contact(await _contact_or_404(db, contact_id, p))


# @router.patch("/contacts/{contact_id}", response_model=ContactOut)
# async def update_contact(
#     contact_id: uuid.UUID,
#     body: ContactUpdate,
#     request: Request,
#     p: Principal = Depends(require("crm.contact.update")),
#     db: AsyncSession = Depends(get_db),
# ):
#     contact = await _contact_or_404(db, contact_id, p)
#     changes = body.model_dump(exclude_unset=True)
#     if "owner_id" in changes:
#         owner_id = changes.pop("owner_id")
#         if not p.can("crm.contact.assign"):
#             raise api_error(403, "contact_assign_forbidden", "You do not have permission to assign contacts")
#         owner = await db.get(User, owner_id) if owner_id else None
#         if owner is None or not owner.is_active:
#             raise api_error(400, "contact_owner_not_found", "Contact owner is not an active user")
#         if not p.is_admin and owner.organization_id != p.user.organization_id:
#             raise api_error(400, "contact_owner_not_found", "Contact owner is not in your organization")
#         _check_contact_owner_scope(owner, p)
#         contact.owner_id = owner_id
#         contact.owner = owner

#     changes = _normalize_contact_fields(changes)
#     for key, value in changes.items():
#         if key == "last_name":
#             if value is None or not str(value).strip():
#                 raise api_error(422, "invalid_contact", "last_name cannot be empty")
#         setattr(contact, key, value)

#     audit.record(db, action="crm.contact.update", user_id=p.user.id, entity="contact", entity_id=contact.id,
#                  details={"fields": sorted(changes)}, ip=client_ip(request))
#     await db.commit()
#     await db.refresh(contact)
#     return ContactOut.from_contact(contact)


# @router.delete("/contacts/{contact_id}", status_code=204)
# async def delete_contact(
#     contact_id: uuid.UUID,
#     request: Request,
#     p: Principal = Depends(require("crm.contact.delete")),
#     db: AsyncSession = Depends(get_db),
# ):
#     contact = await _contact_or_404(db, contact_id, p)
#     audit.record(db, action="crm.contact.delete", user_id=p.user.id, entity="contact", entity_id=contact.id,
#                  details={"last_name": contact.last_name}, ip=client_ip(request))
#     await db.delete(contact)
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
from .models import Contact, Customer, Deal, Lead
from .schemas import (
    ContactCreate,
    ContactOut,
    ContactUpdate,
    CustomerCreate,
    CustomerOut,
    CustomerUpdate,
    DealCreate,
    DealOut,
    DealUpdate,
    LeadCreate,
    LeadOut,
    LeadUpdate,
)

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


def _normalize_contact_fields(fields: dict) -> dict:
    """Normalize incoming contact payload fields before persistence."""
    for key, value in fields.items():
        if value is None:
            continue
        if isinstance(value, str):
            fields[key] = value.strip()
        if key in {"email", "secondary_email"} and isinstance(fields[key], str):
            fields[key] = fields[key].lower()
    return fields


async def _contact_or_404(db: AsyncSession, contact_id: uuid.UUID, p: Principal) -> Contact:
    stmt = apply_scope(select(Contact), Contact.owner_id, p).where(Contact.id == contact_id)
    contact = await db.scalar(stmt)
    if contact is None:
        raise api_error(404, "contact_not_found", "Contact not found")
    return contact


def _check_contact_owner_scope(owner: User, actor: Principal) -> None:
    if actor.is_admin:
        return
    if actor.user.user_type == "manager":
        if owner.id != actor.user.id and owner.manager_id != actor.user.id:
            raise api_error(403, "contact_assign_out_of_scope", "You can only assign contacts within your team")
    elif owner.id != actor.user.id:
        raise api_error(403, "contact_assign_out_of_scope", "You can only assign contacts to yourself")


@router.get("/contacts", response_model=Page[ContactOut])
async def list_contacts(
    page: int = Query(1, ge=1),
    page_size: int = Query(25, ge=1, le=100),
    q: str | None = Query(None, max_length=150),
    contact_type: str | None = Query(None, max_length=50),
    department_type: str | None = Query(None, max_length=80),
    p: Principal = Depends(require("crm.contact.view")),
    db: AsyncSession = Depends(get_db),
):
    stmt = apply_scope(select(Contact), Contact.owner_id, p)
    count = apply_scope(select(func.count()).select_from(Contact), Contact.owner_id, p)
    if q and q.strip():
        needle = f"%{q.strip().lower()}%"
        match = or_(
            func.lower(Contact.first_name).like(needle),
            func.lower(Contact.last_name).like(needle),
            func.lower(Contact.customer_name).like(needle),
            func.lower(Contact.email).like(needle),
            func.lower(Contact.secondary_email).like(needle),
            func.lower(Contact.mobile_1).like(needle),
            func.lower(Contact.mobile_2).like(needle),
            func.lower(Contact.landline_no).like(needle),
            func.lower(Contact.landline_no_2).like(needle),
        )
        stmt, count = stmt.where(match), count.where(match)
    if contact_type:
        stmt, count = stmt.where(Contact.contact_type == contact_type), count.where(Contact.contact_type == contact_type)
    if department_type:
        stmt, count = stmt.where(Contact.department_type == department_type), count.where(Contact.department_type == department_type)
    total = await db.scalar(count) or 0
    rows = (await db.scalars(stmt.order_by(Contact.updated_at.desc()).offset((page - 1) * page_size).limit(page_size))).unique().all()
    return Page(items=[ContactOut.from_contact(contact) for contact in rows], total=total, page=page, page_size=page_size)


@router.post("/contacts", response_model=ContactOut, status_code=201)
async def create_contact(
    body: ContactCreate,
    request: Request,
    p: Principal = Depends(require("crm.contact.create")),
    db: AsyncSession = Depends(get_db),
):
    owner_id = body.owner_id or p.user.id
    if owner_id != p.user.id and not p.can("crm.contact.assign"):
        raise api_error(403, "contact_assign_forbidden", "You do not have permission to assign contacts")
    owner = await db.get(User, owner_id)
    if owner is None or not owner.is_active:
        raise api_error(400, "contact_owner_not_found", "Contact owner is not an active user")
    if not p.is_admin and owner.organization_id != p.user.organization_id:
        raise api_error(400, "contact_owner_not_found", "Contact owner is not in your organization")
    _check_contact_owner_scope(owner, p)

    fields = _normalize_contact_fields(body.model_dump(exclude={"owner_id"}))
    fields["last_name"] = (fields.get("last_name") or "").strip()
    if not fields["last_name"]:
        raise api_error(422, "invalid_contact", "Last name cannot be empty")

    contact = Contact(
        **fields,
        organization_id=p.user.organization_id,
        owner_id=owner_id,
        created_by_id=p.user.id,
    )
    contact.owner = owner
    db.add(contact)
    await db.flush()
    audit.record(db, action="crm.contact.create", user_id=p.user.id, entity="contact", entity_id=contact.id,
                 details={"last_name": contact.last_name, "owner_id": str(owner_id)}, ip=client_ip(request))
    await db.commit()
    await db.refresh(contact)
    return ContactOut.from_contact(contact)


@router.get("/contacts/{contact_id}", response_model=ContactOut)
async def get_contact(
    contact_id: uuid.UUID,
    p: Principal = Depends(require("crm.contact.view")),
    db: AsyncSession = Depends(get_db),
):
    return ContactOut.from_contact(await _contact_or_404(db, contact_id, p))


@router.patch("/contacts/{contact_id}", response_model=ContactOut)
async def update_contact(
    contact_id: uuid.UUID,
    body: ContactUpdate,
    request: Request,
    p: Principal = Depends(require("crm.contact.update")),
    db: AsyncSession = Depends(get_db),
):
    contact = await _contact_or_404(db, contact_id, p)
    changes = body.model_dump(exclude_unset=True)
    if "owner_id" in changes:
        owner_id = changes.pop("owner_id")
        if not p.can("crm.contact.assign"):
            raise api_error(403, "contact_assign_forbidden", "You do not have permission to assign contacts")
        owner = await db.get(User, owner_id) if owner_id else None
        if owner is None or not owner.is_active:
            raise api_error(400, "contact_owner_not_found", "Contact owner is not an active user")
        if not p.is_admin and owner.organization_id != p.user.organization_id:
            raise api_error(400, "contact_owner_not_found", "Contact owner is not in your organization")
        _check_contact_owner_scope(owner, p)
        contact.owner_id = owner_id
        contact.owner = owner

    changes = _normalize_contact_fields(changes)
    for key, value in changes.items():
        if key == "last_name":
            if value is None or not str(value).strip():
                raise api_error(422, "invalid_contact", "last_name cannot be empty")
        setattr(contact, key, value)

    audit.record(db, action="crm.contact.update", user_id=p.user.id, entity="contact", entity_id=contact.id,
                 details={"fields": sorted(changes)}, ip=client_ip(request))
    await db.commit()
    await db.refresh(contact)
    return ContactOut.from_contact(contact)


@router.delete("/contacts/{contact_id}", status_code=204)
async def delete_contact(
    contact_id: uuid.UUID,
    request: Request,
    p: Principal = Depends(require("crm.contact.delete")),
    db: AsyncSession = Depends(get_db),
):
    contact = await _contact_or_404(db, contact_id, p)
    audit.record(db, action="crm.contact.delete", user_id=p.user.id, entity="contact", entity_id=contact.id,
                 details={"last_name": contact.last_name}, ip=client_ip(request))
    await db.delete(contact)
    await db.commit()


# ---------------------------------------------------------------------------
# Customers
# ---------------------------------------------------------------------------

def _normalize_customer_fields(fields: dict) -> dict:
    """Normalize incoming customer payload fields before persistence."""
    for key, value in fields.items():
        if value is None:
            continue
        if isinstance(value, str):
            fields[key] = value.strip()
        if key in {"email_id"} and isinstance(fields[key], str):
            fields[key] = fields[key].lower()
    return fields


async def _customer_or_404(db: AsyncSession, customer_id: uuid.UUID, p: Principal) -> Customer:
    stmt = apply_scope(select(Customer), Customer.customer_owner_id, p).where(Customer.id == customer_id)
    customer = await db.scalar(stmt)
    if customer is None:
        raise api_error(404, "customer_not_found", "Customer not found")
    return customer


def _check_customer_owner_scope(owner: User, actor: Principal) -> None:
    if actor.is_admin:
        return
    if actor.user.user_type == "manager":
        if owner.id != actor.user.id and owner.manager_id != actor.user.id:
            raise api_error(403, "customer_assign_out_of_scope", "You can only assign customers within your team")
    elif owner.id != actor.user.id:
        raise api_error(403, "customer_assign_out_of_scope", "You can only assign customers to yourself")


@router.get("/customers", response_model=Page[CustomerOut])
async def list_customers(
    page: int = Query(1, ge=1),
    page_size: int = Query(25, ge=1, le=100),
    q: str | None = Query(None, max_length=150),
    type: str | None = Query(None, max_length=100),
    industry: str | None = Query(None, max_length=150),
    company_status: str | None = Query(None, max_length=60),
    p: Principal = Depends(require("crm.customer.view")),
    db: AsyncSession = Depends(get_db),
):
    stmt = apply_scope(select(Customer), Customer.customer_owner_id, p)
    count = apply_scope(select(func.count()).select_from(Customer), Customer.customer_owner_id, p)
    if q and q.strip():
        needle = f"%{q.strip().lower()}%"
        match = or_(
            func.lower(Customer.customer_name).like(needle),
            func.lower(Customer.parent_customer).like(needle),
            func.lower(Customer.customer_number).like(needle),
            func.lower(Customer.email_id).like(needle),
            func.lower(Customer.mobile).like(needle),
            func.lower(Customer.landline_phone).like(needle),
            func.lower(Customer.gstin).like(needle),
            func.lower(Customer.pan).like(needle),
            func.lower(Customer.vendor_code).like(needle),
        )
        stmt, count = stmt.where(match), count.where(match)
    if type:
        stmt, count = stmt.where(Customer.type == type), count.where(Customer.type == type)
    if industry:
        stmt, count = stmt.where(Customer.industry == industry), count.where(Customer.industry == industry)
    if company_status:
        stmt, count = stmt.where(Customer.company_status == company_status), count.where(Customer.company_status == company_status)
    total = await db.scalar(count) or 0
    rows = (await db.scalars(stmt.order_by(Customer.updated_at.desc()).offset((page - 1) * page_size).limit(page_size))).unique().all()
    return Page(items=[CustomerOut.from_customer(customer) for customer in rows], total=total, page=page, page_size=page_size)


@router.post("/customers", response_model=CustomerOut, status_code=201)
async def create_customer(
    body: CustomerCreate,
    request: Request,
    p: Principal = Depends(require("crm.customer.create")),
    db: AsyncSession = Depends(get_db),
):
    owner_id = body.customer_owner_id or p.user.id
    if owner_id != p.user.id and not p.can("crm.customer.assign"):
        raise api_error(403, "customer_assign_forbidden", "You do not have permission to assign customers")
    owner = await db.get(User, owner_id)
    if owner is None or not owner.is_active:
        raise api_error(400, "customer_owner_not_found", "Customer owner is not an active user")
    if not p.is_admin and owner.organization_id != p.user.organization_id:
        raise api_error(400, "customer_owner_not_found", "Customer owner is not in your organization")
    _check_customer_owner_scope(owner, p)

    fields = _normalize_customer_fields(body.model_dump(exclude={"customer_owner_id"}))
    fields["customer_name"] = (fields.get("customer_name") or "").strip()
    if not fields["customer_name"]:
        raise api_error(422, "invalid_customer", "Customer name cannot be empty")

    customer = Customer(
        **fields,
        organization_id=p.user.organization_id,
        customer_owner_id=owner_id,
        created_by_id=p.user.id,
    )
    customer.owner = owner
    db.add(customer)
    await db.flush()
    audit.record(db, action="crm.customer.create", user_id=p.user.id, entity="customer", entity_id=customer.id,
                 details={"customer_name": customer.customer_name, "owner_id": str(owner_id)}, ip=client_ip(request))
    await db.commit()
    await db.refresh(customer)
    return CustomerOut.from_customer(customer)


@router.get("/customers/{customer_id}", response_model=CustomerOut)
async def get_customer(
    customer_id: uuid.UUID,
    p: Principal = Depends(require("crm.customer.view")),
    db: AsyncSession = Depends(get_db),
):
    return CustomerOut.from_customer(await _customer_or_404(db, customer_id, p))


@router.patch("/customers/{customer_id}", response_model=CustomerOut)
async def update_customer(
    customer_id: uuid.UUID,
    body: CustomerUpdate,
    request: Request,
    p: Principal = Depends(require("crm.customer.update")),
    db: AsyncSession = Depends(get_db),
):
    customer = await _customer_or_404(db, customer_id, p)
    changes = body.model_dump(exclude_unset=True)
    if "customer_owner_id" in changes:
        owner_id = changes.pop("customer_owner_id")
        if not p.can("crm.customer.assign"):
            raise api_error(403, "customer_assign_forbidden", "You do not have permission to assign customers")
        owner = await db.get(User, owner_id) if owner_id else None
        if owner is None or not owner.is_active:
            raise api_error(400, "customer_owner_not_found", "Customer owner is not an active user")
        if not p.is_admin and owner.organization_id != p.user.organization_id:
            raise api_error(400, "customer_owner_not_found", "Customer owner is not in your organization")
        _check_customer_owner_scope(owner, p)
        customer.customer_owner_id = owner_id
        customer.owner = owner

    changes = _normalize_customer_fields(changes)
    for key, value in changes.items():
        if key == "customer_name":
            if value is None or not str(value).strip():
                raise api_error(422, "invalid_customer", "customer_name cannot be empty")
        setattr(customer, key, value)

    audit.record(db, action="crm.customer.update", user_id=p.user.id, entity="customer", entity_id=customer.id,
                 details={"fields": sorted(changes)}, ip=client_ip(request))
    await db.commit()
    await db.refresh(customer)
    return CustomerOut.from_customer(customer)


@router.delete("/customers/{customer_id}", status_code=204)
async def delete_customer(
    customer_id: uuid.UUID,
    request: Request,
    p: Principal = Depends(require("crm.customer.delete")),
    db: AsyncSession = Depends(get_db),
):
    customer = await _customer_or_404(db, customer_id, p)
    audit.record(db, action="crm.customer.delete", user_id=p.user.id, entity="customer", entity_id=customer.id,
                 details={"customer_name": customer.customer_name}, ip=client_ip(request))
    await db.delete(customer)
    await db.commit()