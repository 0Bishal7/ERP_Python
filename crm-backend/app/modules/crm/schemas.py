# import uuid
# from datetime import datetime

# from typing import Literal

# from pydantic import BaseModel, ConfigDict, EmailStr, Field

# LeadStatus = Literal["New", "Contacted", "Qualified", "Unqualified"]


# class LeadFields(BaseModel):
#     company_name: str = Field(min_length=2, max_length=180)
#     contact_name: str = Field(min_length=2, max_length=150)
#     email: EmailStr | None = None
#     phone: str | None = Field(default=None, max_length=40)
#     contact_type: str | None = Field(default=None, max_length=50)
#     department_type: str | None = Field(default=None, max_length=80)
#     industry: str | None = Field(default=None, max_length=100)
#     company_level: str | None = Field(default=None, max_length=60)
#     customer_type: str | None = Field(default=None, max_length=80)
#     lead_source: str | None = Field(default=None, max_length=100)
#     tender_site: str | None = Field(default=None, max_length=100)
#     unit: str | None = Field(default=None, max_length=40)
#     status: LeadStatus = "New"
#     notes: str | None = Field(default=None, max_length=5000)


# class LeadCreate(LeadFields):
#     owner_id: uuid.UUID | None = None


# class LeadUpdate(BaseModel):
#     company_name: str | None = Field(default=None, min_length=2, max_length=180)
#     contact_name: str | None = Field(default=None, min_length=2, max_length=150)
#     email: EmailStr | None = None
#     phone: str | None = Field(default=None, max_length=40)
#     contact_type: str | None = Field(default=None, max_length=50)
#     department_type: str | None = Field(default=None, max_length=80)
#     industry: str | None = Field(default=None, max_length=100)
#     company_level: str | None = Field(default=None, max_length=60)
#     customer_type: str | None = Field(default=None, max_length=80)
#     lead_source: str | None = Field(default=None, max_length=100)
#     tender_site: str | None = Field(default=None, max_length=100)
#     unit: str | None = Field(default=None, max_length=40)
#     status: LeadStatus | None = None
#     notes: str | None = Field(default=None, max_length=5000)
#     owner_id: uuid.UUID | None = None


# class LeadOut(LeadFields):
#     model_config = ConfigDict(from_attributes=True)
#     id: uuid.UUID
#     organization_id: uuid.UUID | None
#     owner_id: uuid.UUID
#     owner_name: str
#     created_by_id: uuid.UUID
#     created_at: datetime
#     updated_at: datetime

#     @classmethod
#     def from_lead(cls, lead):
#         return cls.model_validate({
#             **{key: getattr(lead, key) for key in LeadFields.model_fields},
#             "id": lead.id,
#             "organization_id": lead.organization_id,
#             "owner_id": lead.owner_id,
#             "owner_name": lead.owner.full_name,
#             "created_by_id": lead.created_by_id,
#             "created_at": lead.created_at,
#             "updated_at": lead.updated_at,
#         })

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

LeadStatus = Literal["New", "Contacted", "Qualified", "Unqualified"]


class DeliveryInfoFields(BaseModel):
    delivery_country: str | None = Field(default="India", max_length=100)
    delivery_flat_no: str | None = Field(default=None, max_length=255)
    delivery_street_address: str | None = Field(default=None, max_length=255)
    delivery_city: str | None = Field(default=None, max_length=100)
    delivery_state: str | None = Field(default=None, max_length=100)
    delivery_zip_code: str | None = Field(default=None, max_length=20)
    delivery_latitude: str | None = Field(default=None, max_length=50)
    delivery_longitude: str | None = Field(default=None, max_length=50)


class DepartmentInfoFields(BaseModel):
    lead_generator_name: str | None = Field(default=None, max_length=150)
    lead_generator_email: EmailStr | None = None
    lead_generator_phone: str | None = Field(default=None, max_length=40)
    tender_id: str | None = Field(default=None, max_length=100)


class FinancialGuaranteeFields(BaseModel):
    bg_name: str | None = Field(default=None, max_length=255)
    bg_amount: Decimal | None = Field(default=None, ge=0)
    bg_validity_date: date | None = None
    bg_address: str | None = Field(default=None, max_length=2000)

    emd_name: str | None = Field(default=None, max_length=255)
    emd_amount: Decimal | None = Field(default=None, ge=0)
    emd_validity_date: date | None = None
    emd_address: str | None = Field(default=None, max_length=2000)


class DescriptionInfoFields(BaseModel):
    description: str | None = Field(default=None, max_length=5000)
    email_opt_out: bool | None = False
    fax: str | None = Field(default=None, max_length=40)
    annual_revenue: Decimal | None = Field(default=None, ge=0)
    no_of_employees: int | None = Field(default=None, ge=0)
    twitter: str | None = Field(default=None, max_length=100)
    skype_id: str | None = Field(default=None, max_length=100)
    email_body: str | None = Field(default=None, max_length=5000)


class EnquiryFields(BaseModel):
    enquiry_item: str | None = Field(default=None, max_length=255)
    enquiry_description: str | None = Field(default=None, max_length=2000)
    enquiry_make: str | None = Field(default=None, max_length=100)
    enquiry_size: str | None = Field(default=None, max_length=50)
    enquiry_grade: str | None = Field(default=None, max_length=50)
    enquiry_quantity: Decimal | None = Field(default=None, ge=0)
    enquiry_units: str | None = Field(default="MT", max_length=20)
    total_enquiry_qty: Decimal | None = Field(default=None, ge=0)
    tolerance_qty: Decimal | None = Field(default=None, ge=0)


class LeadFields(
    DeliveryInfoFields,
    DepartmentInfoFields,
    FinancialGuaranteeFields,
    DescriptionInfoFields,
    EnquiryFields,
):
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


class LeadUpdate(
    DeliveryInfoFields,
    DepartmentInfoFields,
    FinancialGuaranteeFields,
    DescriptionInfoFields,
    EnquiryFields,
):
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