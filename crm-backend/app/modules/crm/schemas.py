import uuid
from datetime import datetime

from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

LeadStatus = Literal["New", "Contacted", "Qualified", "Unqualified"]


class LeadFields(BaseModel):
    company_name: str = Field(min_length=2, max_length=180)
    contact_name: str = Field(min_length=2, max_length=150)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=40)
    contact_type: str | None = Field(default=None, max_length=50)
    department_type: str | None = Field(default=None, max_length=80)
    industry: str | None = Field(default=None, max_length=100)
    company_level: str | None = Field(default=None, max_length=60)
    customer_type: str | None = Field(default=None, max_length=80)
    lead_source: str | None = Field(default=None, max_length=100)
    tender_site: str | None = Field(default=None, max_length=100)
    unit: str | None = Field(default=None, max_length=40)
    status: LeadStatus = "New"
    notes: str | None = Field(default=None, max_length=5000)


class LeadCreate(LeadFields):
    owner_id: uuid.UUID | None = None


class LeadUpdate(BaseModel):
    company_name: str | None = Field(default=None, min_length=2, max_length=180)
    contact_name: str | None = Field(default=None, min_length=2, max_length=150)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=40)
    contact_type: str | None = Field(default=None, max_length=50)
    department_type: str | None = Field(default=None, max_length=80)
    industry: str | None = Field(default=None, max_length=100)
    company_level: str | None = Field(default=None, max_length=60)
    customer_type: str | None = Field(default=None, max_length=80)
    lead_source: str | None = Field(default=None, max_length=100)
    tender_site: str | None = Field(default=None, max_length=100)
    unit: str | None = Field(default=None, max_length=40)
    status: LeadStatus | None = None
    notes: str | None = Field(default=None, max_length=5000)
    owner_id: uuid.UUID | None = None


class LeadOut(LeadFields):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    organization_id: uuid.UUID | None
    owner_id: uuid.UUID
    owner_name: str
    created_by_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_lead(cls, lead):
        return cls.model_validate({
            **{key: getattr(lead, key) for key in LeadFields.model_fields},
            "id": lead.id,
            "organization_id": lead.organization_id,
            "owner_id": lead.owner_id,
            "owner_name": lead.owner.full_name,
            "created_by_id": lead.created_by_id,
            "created_at": lead.created_at,
            "updated_at": lead.updated_at,
        })