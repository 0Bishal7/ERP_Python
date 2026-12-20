

# import uuid
# from datetime import date, datetime
# from decimal import Decimal
# from typing import Literal

# from pydantic import BaseModel, ConfigDict, EmailStr, Field

# LeadStatus = Literal["New", "Contacted", "Qualified", "Unqualified"]

# DealStage = Literal["Enquiry", "Qualified", "Proposal", "Negotiation", "Won", "Lost"]


# class DealFields(BaseModel):
#     # --- Deal Information ---
#     deal_name: str = Field(min_length=2, max_length=255)
#     contact_name: str | None = Field(default=None, max_length=150)
#     group: str | None = Field(default=None, max_length=100)
#     customer_level: str | None = Field(default=None, max_length=60)

#     # --- Financial Identifiers ---
#     gstin: str | None = Field(default=None, max_length=50)
#     pan: str | None = Field(default=None, max_length=20)

#     # --- Contact & Communication ---
#     contact_number: str | None = Field(default=None, max_length=40)
#     gupshup_whatsapp_opt_in: bool = False

#     # --- Pipeline & Sales Data ---
#     stage: DealStage = "Enquiry"
#     pipeline: str | None = Field(default="Standard (Standard)", max_length=100)
#     payment_terms: str | None = Field(default="Immediate Pay", max_length=100)
#     order_won_date: datetime | None = None
#     amount: Decimal | None = Field(default=None, ge=0)

#     # --- Inventory / Order Specifics ---
#     quantity_tolerance: Decimal | None = Field(default=None, ge=0)
#     leads_subject: str | None = Field(default=None, max_length=255)

#     # --- Follow Up ---
#     next_follow_up_date_time: datetime | None = None
#     next_follow_up_remark: str | None = Field(default=None, max_length=5000)
#     lead_receive_date_time: datetime | None = None

#     # --- Payment Tracker ---
#     total_payments_received: Decimal | None = Field(default=Decimal("0.00"), ge=0)


# class DealCreate(DealFields):
#     owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None


# class DealUpdate(BaseModel):
#     deal_name: str | None = Field(default=None, min_length=2, max_length=255)
#     contact_name: str | None = Field(default=None, max_length=150)
#     group: str | None = Field(default=None, max_length=100)
#     customer_level: str | None = Field(default=None, max_length=60)
#     gstin: str | None = Field(default=None, max_length=50)
#     pan: str | None = Field(default=None, max_length=20)
#     contact_number: str | None = Field(default=None, max_length=40)
#     gupshup_whatsapp_opt_in: bool | None = None
#     stage: DealStage | None = None
#     pipeline: str | None = Field(default=None, max_length=100)
#     payment_terms: str | None = Field(default=None, max_length=100)
#     order_won_date: datetime | None = None
#     amount: Decimal | None = Field(default=None, ge=0)
#     quantity_tolerance: Decimal | None = Field(default=None, ge=0)
#     leads_subject: str | None = Field(default=None, max_length=255)
#     next_follow_up_date_time: datetime | None = None
#     next_follow_up_remark: str | None = Field(default=None, max_length=5000)
#     lead_receive_date_time: datetime | None = None
#     total_payments_received: Decimal | None = Field(default=None, ge=0)
#     owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None


# class DealOut(DealFields):
#     model_config = ConfigDict(from_attributes=True)
#     id: uuid.UUID
#     organization_id: uuid.UUID | None
#     owner_id: uuid.UUID
#     owner_name: str
#     created_by_id: uuid.UUID
#     lead_id: uuid.UUID | None
#     created_at: datetime
#     updated_at: datetime

#     @classmethod
#     def from_deal(cls, deal):
#         return cls.model_validate({
#             **{key: getattr(deal, key) for key in DealFields.model_fields},
#             "id": deal.id,
#             "organization_id": deal.organization_id,
#             "owner_id": deal.owner_id,
#             "owner_name": deal.owner.full_name,
#             "created_by_id": deal.created_by_id,
#             "lead_id": deal.lead_id,
#             "created_at": deal.created_at,
#             "updated_at": deal.updated_at,
#         })


# class DeliveryInfoFields(BaseModel):
#     delivery_country: str | None = Field(default="India", max_length=100)
#     delivery_flat_no: str | None = Field(default=None, max_length=255)
#     delivery_street_address: str | None = Field(default=None, max_length=255)
#     delivery_city: str | None = Field(default=None, max_length=100)
#     delivery_state: str | None = Field(default=None, max_length=100)
#     delivery_zip_code: str | None = Field(default=None, max_length=20)
#     delivery_latitude: str | None = Field(default=None, max_length=50)
#     delivery_longitude: str | None = Field(default=None, max_length=50)


# class DepartmentInfoFields(BaseModel):
#     lead_generator_name: str | None = Field(default=None, max_length=150)
#     lead_generator_email: EmailStr | None = None
#     lead_generator_phone: str | None = Field(default=None, max_length=40)
#     tender_id: str | None = Field(default=None, max_length=100)


# class FinancialGuaranteeFields(BaseModel):
#     bg_name: str | None = Field(default=None, max_length=255)
#     bg_amount: Decimal | None = Field(default=None, ge=0)
#     bg_validity_date: date | None = None
#     bg_address: str | None = Field(default=None, max_length=2000)

#     emd_name: str | None = Field(default=None, max_length=255)
#     emd_amount: Decimal | None = Field(default=None, ge=0)
#     emd_validity_date: date | None = None
#     emd_address: str | None = Field(default=None, max_length=2000)


# class DescriptionInfoFields(BaseModel):
#     description: str | None = Field(default=None, max_length=5000)
#     email_opt_out: bool | None = False
#     fax: str | None = Field(default=None, max_length=40)
#     annual_revenue: Decimal | None = Field(default=None, ge=0)
#     no_of_employees: int | None = Field(default=None, ge=0)
#     twitter: str | None = Field(default=None, max_length=100)
#     skype_id: str | None = Field(default=None, max_length=100)
#     email_body: str | None = Field(default=None, max_length=5000)


# class EnquiryFields(BaseModel):
#     enquiry_item: str | None = Field(default=None, max_length=255)
#     enquiry_description: str | None = Field(default=None, max_length=2000)
#     enquiry_make: str | None = Field(default=None, max_length=100)
#     enquiry_size: str | None = Field(default=None, max_length=50)
#     enquiry_grade: str | None = Field(default=None, max_length=50)
#     enquiry_quantity: Decimal | None = Field(default=None, ge=0)
#     enquiry_units: str | None = Field(default="MT", max_length=20)
#     total_enquiry_qty: Decimal | None = Field(default=None, ge=0)
#     tolerance_qty: Decimal | None = Field(default=None, ge=0)


# class LeadFields(
#     DeliveryInfoFields,
#     DepartmentInfoFields,
#     FinancialGuaranteeFields,
#     DescriptionInfoFields,
#     EnquiryFields,
# ):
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


# class LeadUpdate(
#     DeliveryInfoFields,
#     DepartmentInfoFields,
#     FinancialGuaranteeFields,
#     DescriptionInfoFields,
#     EnquiryFields,
# ):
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

# # --- Contact (add below the Deal/Lead blocks) ---

# ContactType = Literal[
#     "None", "Customer", "Vendor", "Partner", "Prospect", "Other"
# ]

# DepartmentType = Literal[
#     "None",
#     "Sales/Marketing",
#     "Accounts/Finance",
#     "Supply Chain",
#     "Tenders",
#     "Logistics",
#     "Procurement/Purchase Officer",
#     "Banking/Finance",
#     "Quality Control",
#     "Others",
# ]

# AccountLevel = Literal["None", "A", "B", "C"]


# class ContactFields(BaseModel):
#     # --- Contact Information ---
#     first_name: str | None = Field(default=None, max_length=150)
#     last_name: str = Field(min_length=1, max_length=150)
#     customer_name: str | None = Field(default=None, max_length=180)

#     email: EmailStr | None = None
#     secondary_email: EmailStr | None = None
#     mobile_1: str | None = Field(default=None, max_length=40)
#     mobile_2: str | None = Field(default=None, max_length=40)
#     landline_no: str | None = Field(default=None, max_length=40)
#     landline_no_2: str | None = Field(default=None, max_length=40)

#     account_level: AccountLevel | None = "None"
#     contact_type: ContactType | None = "None"
#     lead_source: str | None = Field(default=None, max_length=100)
#     title: str | None = Field(default=None, max_length=150)
#     department_type: DepartmentType | None = "None"

#     gupshup_whatsapp_opt_in: bool = False

#     # --- Mailing Address ---
#     mailing_country_region: str | None = Field(default="India", max_length=100)
#     mailing_flat_no: str | None = Field(default=None, max_length=255)
#     mailing_street_address: str | None = Field(default=None, max_length=255)
#     mailing_city: str | None = Field(default=None, max_length=100)
#     mailing_state_province: str | None = Field(default=None, max_length=100)
#     mailing_zip_postal_code: str | None = Field(default=None, max_length=20)
#     mailing_latitude: str | None = Field(default=None, max_length=50)
#     mailing_longitude: str | None = Field(default=None, max_length=50)

#     # --- Other Address ---
#     other_country_region: str | None = Field(default=None, max_length=100)
#     other_flat_no: str | None = Field(default=None, max_length=255)
#     other_street_address: str | None = Field(default=None, max_length=255)
#     other_city: str | None = Field(default=None, max_length=100)
#     other_state_province: str | None = Field(default=None, max_length=100)
#     other_zip_postal_code: str | None = Field(default=None, max_length=20)
#     other_latitude: str | None = Field(default=None, max_length=50)
#     other_longitude: str | None = Field(default=None, max_length=50)

#     # --- Description Information ---
#     description: str | None = Field(default=None, max_length=5000)


# class ContactCreate(ContactFields):
#     owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None


# class ContactUpdate(BaseModel):
#     first_name: str | None = Field(default=None, max_length=150)
#     last_name: str | None = Field(default=None, min_length=1, max_length=150)
#     customer_name: str | None = Field(default=None, max_length=180)
#     email: EmailStr | None = None
#     secondary_email: EmailStr | None = None
#     mobile_1: str | None = Field(default=None, max_length=40)
#     mobile_2: str | None = Field(default=None, max_length=40)
#     landline_no: str | None = Field(default=None, max_length=40)
#     landline_no_2: str | None = Field(default=None, max_length=40)
#     account_level: AccountLevel | None = None
#     contact_type: ContactType | None = None
#     lead_source: str | None = Field(default=None, max_length=100)
#     title: str | None = Field(default=None, max_length=150)
#     department_type: DepartmentType | None = None
#     gupshup_whatsapp_opt_in: bool | None = None
#     mailing_country_region: str | None = Field(default=None, max_length=100)
#     mailing_flat_no: str | None = Field(default=None, max_length=255)
#     mailing_street_address: str | None = Field(default=None, max_length=255)
#     mailing_city: str | None = Field(default=None, max_length=100)
#     mailing_state_province: str | None = Field(default=None, max_length=100)
#     mailing_zip_postal_code: str | None = Field(default=None, max_length=20)
#     mailing_latitude: str | None = Field(default=None, max_length=50)
#     mailing_longitude: str | None = Field(default=None, max_length=50)
#     other_country_region: str | None = Field(default=None, max_length=100)
#     other_flat_no: str | None = Field(default=None, max_length=255)
#     other_street_address: str | None = Field(default=None, max_length=255)
#     other_city: str | None = Field(default=None, max_length=100)
#     other_state_province: str | None = Field(default=None, max_length=100)
#     other_zip_postal_code: str | None = Field(default=None, max_length=20)
#     other_latitude: str | None = Field(default=None, max_length=50)
#     other_longitude: str | None = Field(default=None, max_length=50)
#     description: str | None = Field(default=None, max_length=5000)
#     owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None


# class ContactOut(ContactFields):
#     model_config = ConfigDict(from_attributes=True)
#     id: uuid.UUID
#     organization_id: uuid.UUID | None
#     owner_id: uuid.UUID
#     owner_name: str
#     created_by_id: uuid.UUID
#     lead_id: uuid.UUID | None
#     deal_id: uuid.UUID | None
#     created_at: datetime
#     updated_at: datetime

#     @classmethod
#     def from_contact(cls, contact):
#         return cls.model_validate({
#             **{key: getattr(contact, key) for key in ContactFields.model_fields},
#             "id": contact.id,
#             "organization_id": contact.organization_id,
#             "owner_id": contact.owner_id,
#             "owner_name": contact.owner.full_name,
#             "created_by_id": contact.created_by_id,
#             "lead_id": contact.lead_id,
#             "deal_id": contact.deal_id,
#             "created_at": contact.created_at,
#             "updated_at": contact.updated_at,
#         })

from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Any

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# ============================================================================
# Lead Schemas
# ============================================================================

class LeadBase(BaseModel):
    company_name: str = Field(..., max_length=180)
    contact_name: str = Field(..., max_length=150)
    email: str | None = Field(None, max_length=255)
    phone: str | None = Field(None, max_length=40)
    contact_type: str | None = Field(None, max_length=50)
    department_type: str | None = Field(None, max_length=80)
    industry: str | None = Field(None, max_length=100)
    company_level: str | None = Field(None, max_length=60)
    customer_type: str | None = Field(None, max_length=80)
    lead_source: str | None = Field(None, max_length=100)
    tender_site: str | None = Field(None, max_length=100)
    unit: str | None = Field(None, max_length=40)
    status: str = Field("New", max_length=30)
    notes: str | None = None

    # Delivery Information
    delivery_country: str | None = Field("India", max_length=100)
    delivery_flat_no: str | None = Field(None, max_length=255)
    delivery_street_address: str | None = Field(None, max_length=255)
    delivery_city: str | None = Field(None, max_length=100)
    delivery_state: str | None = Field(None, max_length=100)
    delivery_zip_code: str | None = Field(None, max_length=20)
    delivery_latitude: str | None = Field(None, max_length=50)
    delivery_longitude: str | None = Field(None, max_length=50)

    # Department Information
    lead_generator_name: str | None = Field(None, max_length=150)
    lead_generator_email: str | None = Field(None, max_length=255)
    lead_generator_phone: str | None = Field(None, max_length=40)
    tender_id: str | None = Field(None, max_length=100)

    # Financial Guarantees
    bg_name: str | None = Field(None, max_length=255)
    bg_amount: Decimal | None = None
    bg_validity_date: date | None = None
    bg_address: str | None = None

    emd_name: str | None = Field(None, max_length=255)
    emd_amount: Decimal | None = None
    emd_validity_date: date | None = None
    emd_address: str | None = None

    # Description Information
    description: str | None = None
    email_opt_out: bool | None = False
    fax: str | None = Field(None, max_length=40)
    annual_revenue: Decimal | None = None
    no_of_employees: int | None = None
    twitter: str | None = Field(None, max_length=100)
    skype_id: str | None = Field(None, max_length=100)
    email_body: str | None = None

    # Enquiry
    enquiry_item: str | None = Field(None, max_length=255)
    enquiry_description: str | None = None
    enquiry_make: str | None = Field(None, max_length=100)
    enquiry_size: str | None = Field(None, max_length=50)
    enquiry_grade: str | None = Field(None, max_length=50)
    enquiry_quantity: Decimal | None = None
    enquiry_units: str | None = Field("MT", max_length=20)
    total_enquiry_qty: Decimal | None = None
    tolerance_qty: Decimal | None = None


class LeadCreate(LeadBase):
    owner_id: uuid.UUID | None = None


class LeadUpdate(BaseModel):
    company_name: str | None = Field(None, max_length=180)
    contact_name: str | None = Field(None, max_length=150)
    email: str | None = Field(None, max_length=255)
    phone: str | None = Field(None, max_length=40)
    contact_type: str | None = Field(None, max_length=50)
    department_type: str | None = Field(None, max_length=80)
    industry: str | None = Field(None, max_length=100)
    company_level: str | None = Field(None, max_length=60)
    customer_type: str | None = Field(None, max_length=80)
    lead_source: str | None = Field(None, max_length=100)
    tender_site: str | None = Field(None, max_length=100)
    unit: str | None = Field(None, max_length=40)
    status: str | None = Field(None, max_length=30)
    notes: str | None = None

    delivery_country: str | None = Field(None, max_length=100)
    delivery_flat_no: str | None = Field(None, max_length=255)
    delivery_street_address: str | None = Field(None, max_length=255)
    delivery_city: str | None = Field(None, max_length=100)
    delivery_state: str | None = Field(None, max_length=100)
    delivery_zip_code: str | None = Field(None, max_length=20)
    delivery_latitude: str | None = Field(None, max_length=50)
    delivery_longitude: str | None = Field(None, max_length=50)

    lead_generator_name: str | None = Field(None, max_length=150)
    lead_generator_email: str | None = Field(None, max_length=255)
    lead_generator_phone: str | None = Field(None, max_length=40)
    tender_id: str | None = Field(None, max_length=100)

    bg_name: str | None = Field(None, max_length=255)
    bg_amount: Decimal | None = None
    bg_validity_date: date | None = None
    bg_address: str | None = None

    emd_name: str | None = Field(None, max_length=255)
    emd_amount: Decimal | None = None
    emd_validity_date: date | None = None
    emd_address: str | None = None

    description: str | None = None
    email_opt_out: bool | None = None
    fax: str | None = Field(None, max_length=40)
    annual_revenue: Decimal | None = None
    no_of_employees: int | None = None
    twitter: str | None = Field(None, max_length=100)
    skype_id: str | None = Field(None, max_length=100)
    email_body: str | None = None

    enquiry_item: str | None = Field(None, max_length=255)
    enquiry_description: str | None = None
    enquiry_make: str | None = Field(None, max_length=100)
    enquiry_size: str | None = Field(None, max_length=50)
    enquiry_grade: str | None = Field(None, max_length=50)
    enquiry_quantity: Decimal | None = None
    enquiry_units: str | None = Field(None, max_length=20)
    total_enquiry_qty: Decimal | None = None
    tolerance_qty: Decimal | None = None

    owner_id: uuid.UUID | None = None


class LeadOut(LeadBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID | None
    owner_id: uuid.UUID
    created_by_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_lead(cls, lead: Any) -> "LeadOut":
        return cls.model_validate(lead)


# ============================================================================
# Deal Schemas
# ============================================================================

class DealBase(BaseModel):
    deal_name: str = Field(..., max_length=255)
    contact_name: str | None = Field(None, max_length=150)
    group: str | None = Field(None, max_length=100)
    customer_level: str | None = Field(None, max_length=60)

    gstin: str | None = Field(None, max_length=50)
    pan: str | None = Field(None, max_length=20)

    contact_number: str | None = Field(None, max_length=40)
    gupshup_whatsapp_opt_in: bool = False

    stage: str = Field("Enquiry", max_length=50)
    pipeline: str | None = Field("Standard (Standard)", max_length=100)
    payment_terms: str | None = Field("Immediate Pay", max_length=100)
    order_won_date: datetime | None = None
    amount: Decimal | None = None

    quantity_tolerance: Decimal | None = None
    leads_subject: str | None = Field(None, max_length=255)

    next_follow_up_date_time: datetime | None = None
    next_follow_up_remark: str | None = None
    lead_receive_date_time: datetime | None = None

    total_payments_received: Decimal | None = Decimal("0.00")


class DealCreate(DealBase):
    owner_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None


class DealUpdate(BaseModel):
    deal_name: str | None = Field(None, max_length=255)
    contact_name: str | None = Field(None, max_length=150)
    group: str | None = Field(None, max_length=100)
    customer_level: str | None = Field(None, max_length=60)

    gstin: str | None = Field(None, max_length=50)
    pan: str | None = Field(None, max_length=20)

    contact_number: str | None = Field(None, max_length=40)
    gupshup_whatsapp_opt_in: bool | None = None

    stage: str | None = Field(None, max_length=50)
    pipeline: str | None = Field(None, max_length=100)
    payment_terms: str | None = Field(None, max_length=100)
    order_won_date: datetime | None = None
    amount: Decimal | None = None

    quantity_tolerance: Decimal | None = None
    leads_subject: str | None = Field(None, max_length=255)

    next_follow_up_date_time: datetime | None = None
    next_follow_up_remark: str | None = None
    lead_receive_date_time: datetime | None = None

    total_payments_received: Decimal | None = None

    owner_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None


class DealOut(DealBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID | None
    owner_id: uuid.UUID
    created_by_id: uuid.UUID
    lead_id: uuid.UUID | None = None
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_deal(cls, deal: Any) -> "DealOut":
        return cls.model_validate(deal)


# ============================================================================
# Contact Schemas
# ============================================================================

class ContactBase(BaseModel):
    first_name: str | None = Field(None, max_length=150)
    last_name: str = Field(..., max_length=150)
    customer_name: str | None = Field(None, max_length=180)

    email: str | None = Field(None, max_length=255)
    secondary_email: str | None = Field(None, max_length=255)
    mobile_1: str | None = Field(None, max_length=40)
    mobile_2: str | None = Field(None, max_length=40)
    landline_no: str | None = Field(None, max_length=40)
    landline_no_2: str | None = Field(None, max_length=40)

    account_level: str | None = Field(None, max_length=60)
    contact_type: str | None = Field(None, max_length=50)
    lead_source: str | None = Field(None, max_length=100)
    title: str | None = Field(None, max_length=150)
    department_type: str | None = Field(None, max_length=80)

    gupshup_whatsapp_opt_in: bool = False

    # Mailing Address
    mailing_country_region: str | None = Field("India", max_length=100)
    mailing_flat_no: str | None = Field(None, max_length=255)
    mailing_street_address: str | None = Field(None, max_length=255)
    mailing_city: str | None = Field(None, max_length=100)
    mailing_state_province: str | None = Field(None, max_length=100)
    mailing_zip_postal_code: str | None = Field(None, max_length=20)
    mailing_latitude: str | None = Field(None, max_length=50)
    mailing_longitude: str | None = Field(None, max_length=50)

    # Other Address
    other_country_region: str | None = Field(None, max_length=100)
    other_flat_no: str | None = Field(None, max_length=255)
    other_street_address: str | None = Field(None, max_length=255)
    other_city: str | None = Field(None, max_length=100)
    other_state_province: str | None = Field(None, max_length=100)
    other_zip_postal_code: str | None = Field(None, max_length=20)
    other_latitude: str | None = Field(None, max_length=50)
    other_longitude: str | None = Field(None, max_length=50)

    description: str | None = None


class ContactCreate(ContactBase):
    owner_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None


class ContactUpdate(BaseModel):
    first_name: str | None = Field(None, max_length=150)
    last_name: str | None = Field(None, max_length=150)
    customer_name: str | None = Field(None, max_length=180)

    email: str | None = Field(None, max_length=255)
    secondary_email: str | None = Field(None, max_length=255)
    mobile_1: str | None = Field(None, max_length=40)
    mobile_2: str | None = Field(None, max_length=40)
    landline_no: str | None = Field(None, max_length=40)
    landline_no_2: str | None = Field(None, max_length=40)

    account_level: str | None = Field(None, max_length=60)
    contact_type: str | None = Field(None, max_length=50)
    lead_source: str | None = Field(None, max_length=100)
    title: str | None = Field(None, max_length=150)
    department_type: str | None = Field(None, max_length=80)

    gupshup_whatsapp_opt_in: bool | None = None

    mailing_country_region: str | None = Field(None, max_length=100)
    mailing_flat_no: str | None = Field(None, max_length=255)
    mailing_street_address: str | None = Field(None, max_length=255)
    mailing_city: str | None = Field(None, max_length=100)
    mailing_state_province: str | None = Field(None, max_length=100)
    mailing_zip_postal_code: str | None = Field(None, max_length=20)
    mailing_latitude: str | None = Field(None, max_length=50)
    mailing_longitude: str | None = Field(None, max_length=50)

    other_country_region: str | None = Field(None, max_length=100)
    other_flat_no: str | None = Field(None, max_length=255)
    other_street_address: str | None = Field(None, max_length=255)
    other_city: str | None = Field(None, max_length=100)
    other_state_province: str | None = Field(None, max_length=100)
    other_zip_postal_code: str | None = Field(None, max_length=20)
    other_latitude: str | None = Field(None, max_length=50)
    other_longitude: str | None = Field(None, max_length=50)

    description: str | None = None

    owner_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None


class ContactOut(ContactBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID | None
    owner_id: uuid.UUID
    created_by_id: uuid.UUID
    lead_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_contact(cls, contact: Any) -> "ContactOut":
        return cls.model_validate(contact)


# ============================================================================
# Customer Schemas
# ============================================================================

class CustomerBase(BaseModel):
    customer_name: str = Field(..., max_length=180)
    parent_customer: str | None = Field(None, max_length=180)
    customer_number: str | None = Field(None, max_length=100)
    type: str | None = Field(None, max_length=100)
    industry: str | None = Field(None, max_length=150)

    company_status: str | None = Field(None, max_length=60)
    landline_phone: str | None = Field(None, max_length=40)
    mobile: str | None = Field(None, max_length=40)
    website: str | None = Field(None, max_length=255)
    ownership: str | None = Field(None, max_length=100)
    email_id: str | None = Field(None, max_length=255)

    attachment_if_any: str | None = Field(None, max_length=255)
    vendo_registration_form: str | None = Field(None, max_length=255)
    vendor_code: str | None = Field(None, max_length=100)
    group: str | None = Field(None, max_length=100)
    gstin: str | None = Field(None, max_length=50)
    gupshup_whatsapp_message_opt_in: bool = False

    # Registered Office
    registered_country_region: str | None = Field("India", max_length=100)
    registered_flat_no: str | None = Field(None, max_length=255)
    registered_street_address: str | None = Field(None, max_length=255)
    registered_city: str | None = Field(None, max_length=100)
    registered_state_province: str | None = Field(None, max_length=100)
    registered_zip_postal_code: str | None = Field(None, max_length=20)
    registered_latitude: str | None = Field(None, max_length=50)
    registered_longitude: str | None = Field(None, max_length=50)

    account_level: str | None = Field(None, max_length=60)
    customer_type: str | None = Field(None, max_length=80)
    pan: str | None = Field(None, max_length=20)

    # Corporate Office
    corporate_country_region: str | None = Field(None, max_length=100)
    corporate_flat_no: str | None = Field(None, max_length=255)
    corporate_street_address: str | None = Field(None, max_length=255)
    corporate_city: str | None = Field(None, max_length=100)
    corporate_state_province: str | None = Field(None, max_length=100)
    corporate_zip_postal_code: str | None = Field(None, max_length=20)
    corporate_latitude: str | None = Field(None, max_length=50)
    corporate_longitude: str | None = Field(None, max_length=50)

    description: str | None = None


class CustomerCreate(CustomerBase):
    customer_owner_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None
    contact_id: uuid.UUID | None = None


class CustomerUpdate(BaseModel):
    customer_name: str | None = Field(None, max_length=180)
    parent_customer: str | None = Field(None, max_length=180)
    customer_number: str | None = Field(None, max_length=100)
    type: str | None = Field(None, max_length=100)
    industry: str | None = Field(None, max_length=150)

    company_status: str | None = Field(None, max_length=60)
    landline_phone: str | None = Field(None, max_length=40)
    mobile: str | None = Field(None, max_length=40)
    website: str | None = Field(None, max_length=255)
    ownership: str | None = Field(None, max_length=100)
    email_id: str | None = Field(None, max_length=255)

    attachment_if_any: str | None = Field(None, max_length=255)
    vendo_registration_form: str | None = Field(None, max_length=255)
    vendor_code: str | None = Field(None, max_length=100)
    group: str | None = Field(None, max_length=100)
    gstin: str | None = Field(None, max_length=50)
    gupshup_whatsapp_message_opt_in: bool | None = None

    registered_country_region: str | None = Field(None, max_length=100)
    registered_flat_no: str | None = Field(None, max_length=255)
    registered_street_address: str | None = Field(None, max_length=255)
    registered_city: str | None = Field(None, max_length=100)
    registered_state_province: str | None = Field(None, max_length=100)
    registered_zip_postal_code: str | None = Field(None, max_length=20)
    registered_latitude: str | None = Field(None, max_length=50)
    registered_longitude: str | None = Field(None, max_length=50)

    account_level: str | None = Field(None, max_length=60)
    customer_type: str | None = Field(None, max_length=80)
    pan: str | None = Field(None, max_length=20)

    corporate_country_region: str | None = Field(None, max_length=100)
    corporate_flat_no: str | None = Field(None, max_length=255)
    corporate_street_address: str | None = Field(None, max_length=255)
    corporate_city: str | None = Field(None, max_length=100)
    corporate_state_province: str | None = Field(None, max_length=100)
    corporate_zip_postal_code: str | None = Field(None, max_length=20)
    corporate_latitude: str | None = Field(None, max_length=50)
    corporate_longitude: str | None = Field(None, max_length=50)

    description: str | None = None

    customer_owner_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None
    contact_id: uuid.UUID | None = None


class CustomerOut(CustomerBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID | None
    customer_owner_id: uuid.UUID
    created_by_id: uuid.UUID
    lead_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None
    contact_id: uuid.UUID | None = None
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_customer(cls, customer: Any) -> "CustomerOut":
        return cls.model_validate(customer)