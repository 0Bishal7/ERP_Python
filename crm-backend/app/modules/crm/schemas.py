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

DealStage = Literal["Enquiry", "Qualified", "Proposal", "Negotiation", "Won", "Lost"]


class DealFields(BaseModel):
    # --- Deal Information ---
    deal_name: str = Field(min_length=2, max_length=255)
    contact_name: str | None = Field(default=None, max_length=150)
    group: str | None = Field(default=None, max_length=100)
    customer_level: str | None = Field(default=None, max_length=60)

    # --- Financial Identifiers ---
    gstin: str | None = Field(default=None, max_length=50)
    pan: str | None = Field(default=None, max_length=20)

    # --- Contact & Communication ---
    contact_number: str | None = Field(default=None, max_length=40)
    gupshup_whatsapp_opt_in: bool = False

    # --- Pipeline & Sales Data ---
    stage: DealStage = "Enquiry"
    pipeline: str | None = Field(default="Standard (Standard)", max_length=100)
    payment_terms: str | None = Field(default="Immediate Pay", max_length=100)
    order_won_date: datetime | None = None
    amount: Decimal | None = Field(default=None, ge=0)

    # --- Inventory / Order Specifics ---
    quantity_tolerance: Decimal | None = Field(default=None, ge=0)
    leads_subject: str | None = Field(default=None, max_length=255)

    # --- Follow Up ---
    next_follow_up_date_time: datetime | None = None
    next_follow_up_remark: str | None = Field(default=None, max_length=5000)
    lead_receive_date_time: datetime | None = None

    # --- Payment Tracker ---
    total_payments_received: Decimal | None = Field(default=Decimal("0.00"), ge=0)


class DealCreate(DealFields):
    owner_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None


class DealUpdate(BaseModel):
    deal_name: str | None = Field(default=None, min_length=2, max_length=255)
    contact_name: str | None = Field(default=None, max_length=150)
    group: str | None = Field(default=None, max_length=100)
    customer_level: str | None = Field(default=None, max_length=60)
    gstin: str | None = Field(default=None, max_length=50)
    pan: str | None = Field(default=None, max_length=20)
    contact_number: str | None = Field(default=None, max_length=40)
    gupshup_whatsapp_opt_in: bool | None = None
    stage: DealStage | None = None
    pipeline: str | None = Field(default=None, max_length=100)
    payment_terms: str | None = Field(default=None, max_length=100)
    order_won_date: datetime | None = None
    amount: Decimal | None = Field(default=None, ge=0)
    quantity_tolerance: Decimal | None = Field(default=None, ge=0)
    leads_subject: str | None = Field(default=None, max_length=255)
    next_follow_up_date_time: datetime | None = None
    next_follow_up_remark: str | None = Field(default=None, max_length=5000)
    lead_receive_date_time: datetime | None = None
    total_payments_received: Decimal | None = Field(default=None, ge=0)
    owner_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None


class DealOut(DealFields):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    organization_id: uuid.UUID | None
    owner_id: uuid.UUID
    owner_name: str
    created_by_id: uuid.UUID
    lead_id: uuid.UUID | None
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_deal(cls, deal):
        return cls.model_validate({
            **{key: getattr(deal, key) for key in DealFields.model_fields},
            "id": deal.id,
            "organization_id": deal.organization_id,
            "owner_id": deal.owner_id,
            "owner_name": deal.owner.full_name,
            "created_by_id": deal.created_by_id,
            "lead_id": deal.lead_id,
            "created_at": deal.created_at,
            "updated_at": deal.updated_at,
        })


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