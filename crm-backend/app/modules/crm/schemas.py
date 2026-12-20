

# from __future__ import annotations

# import uuid
# from datetime import date, datetime
# from decimal import Decimal
# from typing import Any

# from pydantic import BaseModel, ConfigDict, EmailStr, Field


# # ============================================================================
# # Lead Schemas
# # ============================================================================

# class LeadBase(BaseModel):
#     company_name: str = Field(..., max_length=180)
#     contact_name: str = Field(..., max_length=150)
#     email: str | None = Field(None, max_length=255)
#     phone: str | None = Field(None, max_length=40)
#     contact_type: str | None = Field(None, max_length=50)
#     department_type: str | None = Field(None, max_length=80)
#     industry: str | None = Field(None, max_length=100)
#     company_level: str | None = Field(None, max_length=60)
#     customer_type: str | None = Field(None, max_length=80)
#     lead_source: str | None = Field(None, max_length=100)
#     tender_site: str | None = Field(None, max_length=100)
#     unit: str | None = Field(None, max_length=40)
#     status: str = Field("New", max_length=30)
#     notes: str | None = None

#     # Delivery Information
#     delivery_country: str | None = Field("India", max_length=100)
#     delivery_flat_no: str | None = Field(None, max_length=255)
#     delivery_street_address: str | None = Field(None, max_length=255)
#     delivery_city: str | None = Field(None, max_length=100)
#     delivery_state: str | None = Field(None, max_length=100)
#     delivery_zip_code: str | None = Field(None, max_length=20)
#     delivery_latitude: str | None = Field(None, max_length=50)
#     delivery_longitude: str | None = Field(None, max_length=50)

#     # Department Information
#     lead_generator_name: str | None = Field(None, max_length=150)
#     lead_generator_email: str | None = Field(None, max_length=255)
#     lead_generator_phone: str | None = Field(None, max_length=40)
#     tender_id: str | None = Field(None, max_length=100)

#     # Financial Guarantees
#     bg_name: str | None = Field(None, max_length=255)
#     bg_amount: Decimal | None = None
#     bg_validity_date: date | None = None
#     bg_address: str | None = None

#     emd_name: str | None = Field(None, max_length=255)
#     emd_amount: Decimal | None = None
#     emd_validity_date: date | None = None
#     emd_address: str | None = None

#     # Description Information
#     description: str | None = None
#     email_opt_out: bool | None = False
#     fax: str | None = Field(None, max_length=40)
#     annual_revenue: Decimal | None = None
#     no_of_employees: int | None = None
#     twitter: str | None = Field(None, max_length=100)
#     skype_id: str | None = Field(None, max_length=100)
#     email_body: str | None = None

#     # Enquiry
#     enquiry_item: str | None = Field(None, max_length=255)
#     enquiry_description: str | None = None
#     enquiry_make: str | None = Field(None, max_length=100)
#     enquiry_size: str | None = Field(None, max_length=50)
#     enquiry_grade: str | None = Field(None, max_length=50)
#     enquiry_quantity: Decimal | None = None
#     enquiry_units: str | None = Field("MT", max_length=20)
#     total_enquiry_qty: Decimal | None = None
#     tolerance_qty: Decimal | None = None


# class LeadCreate(LeadBase):
#     owner_id: uuid.UUID | None = None


# class LeadUpdate(BaseModel):
#     company_name: str | None = Field(None, max_length=180)
#     contact_name: str | None = Field(None, max_length=150)
#     email: str | None = Field(None, max_length=255)
#     phone: str | None = Field(None, max_length=40)
#     contact_type: str | None = Field(None, max_length=50)
#     department_type: str | None = Field(None, max_length=80)
#     industry: str | None = Field(None, max_length=100)
#     company_level: str | None = Field(None, max_length=60)
#     customer_type: str | None = Field(None, max_length=80)
#     lead_source: str | None = Field(None, max_length=100)
#     tender_site: str | None = Field(None, max_length=100)
#     unit: str | None = Field(None, max_length=40)
#     status: str | None = Field(None, max_length=30)
#     notes: str | None = None

#     delivery_country: str | None = Field(None, max_length=100)
#     delivery_flat_no: str | None = Field(None, max_length=255)
#     delivery_street_address: str | None = Field(None, max_length=255)
#     delivery_city: str | None = Field(None, max_length=100)
#     delivery_state: str | None = Field(None, max_length=100)
#     delivery_zip_code: str | None = Field(None, max_length=20)
#     delivery_latitude: str | None = Field(None, max_length=50)
#     delivery_longitude: str | None = Field(None, max_length=50)

#     lead_generator_name: str | None = Field(None, max_length=150)
#     lead_generator_email: str | None = Field(None, max_length=255)
#     lead_generator_phone: str | None = Field(None, max_length=40)
#     tender_id: str | None = Field(None, max_length=100)

#     bg_name: str | None = Field(None, max_length=255)
#     bg_amount: Decimal | None = None
#     bg_validity_date: date | None = None
#     bg_address: str | None = None

#     emd_name: str | None = Field(None, max_length=255)
#     emd_amount: Decimal | None = None
#     emd_validity_date: date | None = None
#     emd_address: str | None = None

#     description: str | None = None
#     email_opt_out: bool | None = None
#     fax: str | None = Field(None, max_length=40)
#     annual_revenue: Decimal | None = None
#     no_of_employees: int | None = None
#     twitter: str | None = Field(None, max_length=100)
#     skype_id: str | None = Field(None, max_length=100)
#     email_body: str | None = None

#     enquiry_item: str | None = Field(None, max_length=255)
#     enquiry_description: str | None = None
#     enquiry_make: str | None = Field(None, max_length=100)
#     enquiry_size: str | None = Field(None, max_length=50)
#     enquiry_grade: str | None = Field(None, max_length=50)
#     enquiry_quantity: Decimal | None = None
#     enquiry_units: str | None = Field(None, max_length=20)
#     total_enquiry_qty: Decimal | None = None
#     tolerance_qty: Decimal | None = None

#     owner_id: uuid.UUID | None = None


# class LeadOut(LeadBase):
#     model_config = ConfigDict(from_attributes=True)

#     id: uuid.UUID
#     organization_id: uuid.UUID | None
#     owner_id: uuid.UUID
#     created_by_id: uuid.UUID
#     created_at: datetime
#     updated_at: datetime

#     @classmethod
#     def from_lead(cls, lead: Any) -> "LeadOut":
#         return cls.model_validate(lead)


# # ============================================================================
# # Deal Schemas
# # ============================================================================

# class DealBase(BaseModel):
#     deal_name: str = Field(..., max_length=255)
#     contact_name: str | None = Field(None, max_length=150)
#     group: str | None = Field(None, max_length=100)
#     customer_level: str | None = Field(None, max_length=60)

#     gstin: str | None = Field(None, max_length=50)
#     pan: str | None = Field(None, max_length=20)

#     contact_number: str | None = Field(None, max_length=40)
#     gupshup_whatsapp_opt_in: bool = False

#     stage: str = Field("Enquiry", max_length=50)
#     pipeline: str | None = Field("Standard (Standard)", max_length=100)
#     payment_terms: str | None = Field("Immediate Pay", max_length=100)
#     order_won_date: datetime | None = None
#     amount: Decimal | None = None

#     quantity_tolerance: Decimal | None = None
#     leads_subject: str | None = Field(None, max_length=255)

#     next_follow_up_date_time: datetime | None = None
#     next_follow_up_remark: str | None = None
#     lead_receive_date_time: datetime | None = None

#     total_payments_received: Decimal | None = Decimal("0.00")


# class DealCreate(DealBase):
#     owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None


# class DealUpdate(BaseModel):
#     deal_name: str | None = Field(None, max_length=255)
#     contact_name: str | None = Field(None, max_length=150)
#     group: str | None = Field(None, max_length=100)
#     customer_level: str | None = Field(None, max_length=60)

#     gstin: str | None = Field(None, max_length=50)
#     pan: str | None = Field(None, max_length=20)

#     contact_number: str | None = Field(None, max_length=40)
#     gupshup_whatsapp_opt_in: bool | None = None

#     stage: str | None = Field(None, max_length=50)
#     pipeline: str | None = Field(None, max_length=100)
#     payment_terms: str | None = Field(None, max_length=100)
#     order_won_date: datetime | None = None
#     amount: Decimal | None = None

#     quantity_tolerance: Decimal | None = None
#     leads_subject: str | None = Field(None, max_length=255)

#     next_follow_up_date_time: datetime | None = None
#     next_follow_up_remark: str | None = None
#     lead_receive_date_time: datetime | None = None

#     total_payments_received: Decimal | None = None

#     owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None


# class DealOut(DealBase):
#     model_config = ConfigDict(from_attributes=True)

#     id: uuid.UUID
#     organization_id: uuid.UUID | None
#     owner_id: uuid.UUID
#     created_by_id: uuid.UUID
#     lead_id: uuid.UUID | None = None
#     created_at: datetime
#     updated_at: datetime

#     @classmethod
#     def from_deal(cls, deal: Any) -> "DealOut":
#         return cls.model_validate(deal)


# # ============================================================================
# # Contact Schemas
# # ============================================================================

# class ContactBase(BaseModel):
#     first_name: str | None = Field(None, max_length=150)
#     last_name: str = Field(..., max_length=150)
#     customer_name: str | None = Field(None, max_length=180)

#     email: str | None = Field(None, max_length=255)
#     secondary_email: str | None = Field(None, max_length=255)
#     mobile_1: str | None = Field(None, max_length=40)
#     mobile_2: str | None = Field(None, max_length=40)
#     landline_no: str | None = Field(None, max_length=40)
#     landline_no_2: str | None = Field(None, max_length=40)

#     account_level: str | None = Field(None, max_length=60)
#     contact_type: str | None = Field(None, max_length=50)
#     lead_source: str | None = Field(None, max_length=100)
#     title: str | None = Field(None, max_length=150)
#     department_type: str | None = Field(None, max_length=80)

#     gupshup_whatsapp_opt_in: bool = False

#     # Mailing Address
#     mailing_country_region: str | None = Field("India", max_length=100)
#     mailing_flat_no: str | None = Field(None, max_length=255)
#     mailing_street_address: str | None = Field(None, max_length=255)
#     mailing_city: str | None = Field(None, max_length=100)
#     mailing_state_province: str | None = Field(None, max_length=100)
#     mailing_zip_postal_code: str | None = Field(None, max_length=20)
#     mailing_latitude: str | None = Field(None, max_length=50)
#     mailing_longitude: str | None = Field(None, max_length=50)

#     # Other Address
#     other_country_region: str | None = Field(None, max_length=100)
#     other_flat_no: str | None = Field(None, max_length=255)
#     other_street_address: str | None = Field(None, max_length=255)
#     other_city: str | None = Field(None, max_length=100)
#     other_state_province: str | None = Field(None, max_length=100)
#     other_zip_postal_code: str | None = Field(None, max_length=20)
#     other_latitude: str | None = Field(None, max_length=50)
#     other_longitude: str | None = Field(None, max_length=50)

#     description: str | None = None


# class ContactCreate(ContactBase):
#     owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None


# class ContactUpdate(BaseModel):
#     first_name: str | None = Field(None, max_length=150)
#     last_name: str | None = Field(None, max_length=150)
#     customer_name: str | None = Field(None, max_length=180)

#     email: str | None = Field(None, max_length=255)
#     secondary_email: str | None = Field(None, max_length=255)
#     mobile_1: str | None = Field(None, max_length=40)
#     mobile_2: str | None = Field(None, max_length=40)
#     landline_no: str | None = Field(None, max_length=40)
#     landline_no_2: str | None = Field(None, max_length=40)

#     account_level: str | None = Field(None, max_length=60)
#     contact_type: str | None = Field(None, max_length=50)
#     lead_source: str | None = Field(None, max_length=100)
#     title: str | None = Field(None, max_length=150)
#     department_type: str | None = Field(None, max_length=80)

#     gupshup_whatsapp_opt_in: bool | None = None

#     mailing_country_region: str | None = Field(None, max_length=100)
#     mailing_flat_no: str | None = Field(None, max_length=255)
#     mailing_street_address: str | None = Field(None, max_length=255)
#     mailing_city: str | None = Field(None, max_length=100)
#     mailing_state_province: str | None = Field(None, max_length=100)
#     mailing_zip_postal_code: str | None = Field(None, max_length=20)
#     mailing_latitude: str | None = Field(None, max_length=50)
#     mailing_longitude: str | None = Field(None, max_length=50)

#     other_country_region: str | None = Field(None, max_length=100)
#     other_flat_no: str | None = Field(None, max_length=255)
#     other_street_address: str | None = Field(None, max_length=255)
#     other_city: str | None = Field(None, max_length=100)
#     other_state_province: str | None = Field(None, max_length=100)
#     other_zip_postal_code: str | None = Field(None, max_length=20)
#     other_latitude: str | None = Field(None, max_length=50)
#     other_longitude: str | None = Field(None, max_length=50)

#     description: str | None = None

#     owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None


# class ContactOut(ContactBase):
#     model_config = ConfigDict(from_attributes=True)

#     id: uuid.UUID
#     organization_id: uuid.UUID | None
#     owner_id: uuid.UUID
#     created_by_id: uuid.UUID
#     lead_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None
#     created_at: datetime
#     updated_at: datetime

#     @classmethod
#     def from_contact(cls, contact: Any) -> "ContactOut":
#         return cls.model_validate(contact)


# # ============================================================================
# # Customer Schemas
# # ============================================================================

# class CustomerBase(BaseModel):
#     customer_name: str = Field(..., max_length=180)
#     parent_customer: str | None = Field(None, max_length=180)
#     customer_number: str | None = Field(None, max_length=100)
#     type: str | None = Field(None, max_length=100)
#     industry: str | None = Field(None, max_length=150)

#     company_status: str | None = Field(None, max_length=60)
#     landline_phone: str | None = Field(None, max_length=40)
#     mobile: str | None = Field(None, max_length=40)
#     website: str | None = Field(None, max_length=255)
#     ownership: str | None = Field(None, max_length=100)
#     email_id: str | None = Field(None, max_length=255)

#     attachment_if_any: str | None = Field(None, max_length=255)
#     vendo_registration_form: str | None = Field(None, max_length=255)
#     vendor_code: str | None = Field(None, max_length=100)
#     group: str | None = Field(None, max_length=100)
#     gstin: str | None = Field(None, max_length=50)
#     gupshup_whatsapp_message_opt_in: bool = False

#     # Registered Office
#     registered_country_region: str | None = Field("India", max_length=100)
#     registered_flat_no: str | None = Field(None, max_length=255)
#     registered_street_address: str | None = Field(None, max_length=255)
#     registered_city: str | None = Field(None, max_length=100)
#     registered_state_province: str | None = Field(None, max_length=100)
#     registered_zip_postal_code: str | None = Field(None, max_length=20)
#     registered_latitude: str | None = Field(None, max_length=50)
#     registered_longitude: str | None = Field(None, max_length=50)

#     account_level: str | None = Field(None, max_length=60)
#     customer_type: str | None = Field(None, max_length=80)
#     pan: str | None = Field(None, max_length=20)

#     # Corporate Office
#     corporate_country_region: str | None = Field(None, max_length=100)
#     corporate_flat_no: str | None = Field(None, max_length=255)
#     corporate_street_address: str | None = Field(None, max_length=255)
#     corporate_city: str | None = Field(None, max_length=100)
#     corporate_state_province: str | None = Field(None, max_length=100)
#     corporate_zip_postal_code: str | None = Field(None, max_length=20)
#     corporate_latitude: str | None = Field(None, max_length=50)
#     corporate_longitude: str | None = Field(None, max_length=50)

#     description: str | None = None


# class CustomerCreate(CustomerBase):
#     customer_owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None
#     contact_id: uuid.UUID | None = None


# class CustomerUpdate(BaseModel):
#     customer_name: str | None = Field(None, max_length=180)
#     parent_customer: str | None = Field(None, max_length=180)
#     customer_number: str | None = Field(None, max_length=100)
#     type: str | None = Field(None, max_length=100)
#     industry: str | None = Field(None, max_length=150)

#     company_status: str | None = Field(None, max_length=60)
#     landline_phone: str | None = Field(None, max_length=40)
#     mobile: str | None = Field(None, max_length=40)
#     website: str | None = Field(None, max_length=255)
#     ownership: str | None = Field(None, max_length=100)
#     email_id: str | None = Field(None, max_length=255)

#     attachment_if_any: str | None = Field(None, max_length=255)
#     vendo_registration_form: str | None = Field(None, max_length=255)
#     vendor_code: str | None = Field(None, max_length=100)
#     group: str | None = Field(None, max_length=100)
#     gstin: str | None = Field(None, max_length=50)
#     gupshup_whatsapp_message_opt_in: bool | None = None

#     registered_country_region: str | None = Field(None, max_length=100)
#     registered_flat_no: str | None = Field(None, max_length=255)
#     registered_street_address: str | None = Field(None, max_length=255)
#     registered_city: str | None = Field(None, max_length=100)
#     registered_state_province: str | None = Field(None, max_length=100)
#     registered_zip_postal_code: str | None = Field(None, max_length=20)
#     registered_latitude: str | None = Field(None, max_length=50)
#     registered_longitude: str | None = Field(None, max_length=50)

#     account_level: str | None = Field(None, max_length=60)
#     customer_type: str | None = Field(None, max_length=80)
#     pan: str | None = Field(None, max_length=20)

#     corporate_country_region: str | None = Field(None, max_length=100)
#     corporate_flat_no: str | None = Field(None, max_length=255)
#     corporate_street_address: str | None = Field(None, max_length=255)
#     corporate_city: str | None = Field(None, max_length=100)
#     corporate_state_province: str | None = Field(None, max_length=100)
#     corporate_zip_postal_code: str | None = Field(None, max_length=20)
#     corporate_latitude: str | None = Field(None, max_length=50)
#     corporate_longitude: str | None = Field(None, max_length=50)

#     description: str | None = None

#     customer_owner_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None
#     contact_id: uuid.UUID | None = None


# class CustomerOut(CustomerBase):
#     model_config = ConfigDict(from_attributes=True)

#     id: uuid.UUID
#     organization_id: uuid.UUID | None
#     customer_owner_id: uuid.UUID
#     created_by_id: uuid.UUID
#     lead_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None
#     contact_id: uuid.UUID | None = None
#     created_at: datetime
#     updated_at: datetime

#     @classmethod
#     def from_customer(cls, customer: Any) -> "CustomerOut":
#         return cls.model_validate(customer)


# # ============================================================================
# # Quote Freight Schemas
# # ============================================================================

# class QuoteFreightBase(BaseModel):
#     freight_from: str | None = Field(None, max_length=255)
#     freight_charge: Decimal | None = None
#     final_freight_region: bool = False
#     loading_unloading_charge: Decimal | None = None
#     miscellaneous_charges: Decimal | None = None
#     remarks: str | None = None
#     total: Decimal | None = None


# class QuoteFreightIn(QuoteFreightBase):
#     """Input row when creating or updating a quote."""
#     pass


# class QuoteFreightOut(QuoteFreightBase):
#     model_config = ConfigDict(from_attributes=True)

#     id: uuid.UUID
#     quote_id: uuid.UUID
#     created_at: datetime
#     updated_at: datetime


# # ============================================================================
# # Quote Schemas
# # ============================================================================

# class QuoteBase(BaseModel):
#     quote_number: str | None = Field(None, max_length=100)
#     quote_name: str | None = Field(None, max_length=255)
#     subject: str | None = Field(None, max_length=255)

#     # Links to CRM Entities
#     customer_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None
#     contact_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None

#     # Terms & Delivery
#     quote_valid_till: datetime | None = None
#     insurance: str | None = Field(None, max_length=100)
#     delivery_terms: str | None = Field(None, max_length=150)
#     delivery_mode: str | None = Field(None, max_length=100)
#     delivery_period: str | None = Field(None, max_length=100)
#     ld_clause: str | None = Field(None, max_length=50)
#     dispatch_form: str | None = Field(None, max_length=150)

#     # Delivery Address
#     delivery_country_region: str | None = Field("India", max_length=100)
#     delivery_flat_no: str | None = Field(None, max_length=255)
#     delivery_street_address: str | None = Field(None, max_length=255)
#     delivery_city: str | None = Field(None, max_length=100)
#     delivery_state_province: str | None = Field(None, max_length=100)
#     delivery_zip_postal_code: str | None = Field(None, max_length=20)
#     delivery_latitude: str | None = Field(None, max_length=50)
#     delivery_longitude: str | None = Field(None, max_length=50)

#     # Additional Remarks & Sales Person
#     additional_remarks: str | None = None
#     sales_person: str | None = Field(None, max_length=150)
#     sales_person_phone: str | None = Field(None, max_length=40)

#     # Payment Terms
#     payment_terms: str | None = Field(None, max_length=100)
#     terms_details: str | None = None

#     # Rate Approval
#     rate_approval_status: str = Field("Pending Rate", max_length=60)
#     rate_approved_by: str | None = Field(None, max_length=150)
#     rate_approval_date: date | None = None
#     admin_rate_remarks: str | None = None

#     # Conversion / Chase Up
#     convertible_to_so: bool = False
#     chaseup_1: datetime | None = None

#     # Financial Totals
#     freight_total: Decimal | None = Decimal("0.00")
#     subtotal: Decimal | None = None
#     discount: Decimal | None = None
#     tax_amount: Decimal | None = None
#     total_amount: Decimal | None = None


# class QuoteCreate(QuoteBase):
#     owner_id: uuid.UUID | None = None
#     freight_rows: list[QuoteFreightIn] | None = None


# class QuoteUpdate(BaseModel):
#     quote_number: str | None = Field(None, max_length=100)
#     quote_name: str | None = Field(None, max_length=255)
#     subject: str | None = Field(None, max_length=255)

#     customer_id: uuid.UUID | None = None
#     deal_id: uuid.UUID | None = None
#     contact_id: uuid.UUID | None = None
#     lead_id: uuid.UUID | None = None

#     quote_valid_till: datetime | None = None
#     insurance: str | None = Field(None, max_length=100)
#     delivery_terms: str | None = Field(None, max_length=150)
#     delivery_mode: str | None = Field(None, max_length=100)
#     delivery_period: str | None = Field(None, max_length=100)
#     ld_clause: str | None = Field(None, max_length=50)
#     dispatch_form: str | None = Field(None, max_length=150)

#     delivery_country_region: str | None = Field(None, max_length=100)
#     delivery_flat_no: str | None = Field(None, max_length=255)
#     delivery_street_address: str | None = Field(None, max_length=255)
#     delivery_city: str | None = Field(None, max_length=100)
#     delivery_state_province: str | None = Field(None, max_length=100)
#     delivery_zip_postal_code: str | None = Field(None, max_length=20)
#     delivery_latitude: str | None = Field(None, max_length=50)
#     delivery_longitude: str | None = Field(None, max_length=50)

#     additional_remarks: str | None = None
#     sales_person: str | None = Field(None, max_length=150)
#     sales_person_phone: str | None = Field(None, max_length=40)

#     payment_terms: str | None = Field(None, max_length=100)
#     terms_details: str | None = None

#     rate_approval_status: str | None = Field(None, max_length=60)
#     rate_approved_by: str | None = Field(None, max_length=150)
#     rate_approval_date: date | None = None
#     admin_rate_remarks: str | None = None

#     convertible_to_so: bool | None = None
#     chaseup_1: datetime | None = None

#     freight_total: Decimal | None = None
#     subtotal: Decimal | None = None
#     discount: Decimal | None = None
#     tax_amount: Decimal | None = None
#     total_amount: Decimal | None = None

#     owner_id: uuid.UUID | None = None
#     freight_rows: list[QuoteFreightIn] | None = None


# class QuoteOut(QuoteBase):
#     model_config = ConfigDict(from_attributes=True)

#     id: uuid.UUID
#     organization_id: uuid.UUID | None
#     owner_id: uuid.UUID
#     created_by_id: uuid.UUID
#     created_at: datetime
#     updated_at: datetime

#     freight_rows: list[QuoteFreightOut] = Field(default_factory=list)

#     @classmethod
#     def from_quote(cls, quote: Any) -> "QuoteOut":
#         return cls.model_validate(quote)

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


# ============================================================================
# Quote Freight Schemas
# ============================================================================

class QuoteFreightBase(BaseModel):
    freight_from: str | None = Field(None, max_length=255)
    freight_charge: Decimal | None = None
    final_freight_region: bool = False
    loading_unloading_charge: Decimal | None = None
    miscellaneous_charges: Decimal | None = None
    remarks: str | None = None
    total: Decimal | None = None


class QuoteFreightIn(QuoteFreightBase):
    """Input row when creating or updating a quote."""
    pass


class QuoteFreightOut(QuoteFreightBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    quote_id: uuid.UUID
    created_at: datetime
    updated_at: datetime


# ============================================================================
# Quote Schemas
# ============================================================================

class QuoteBase(BaseModel):
    quote_number: str | None = Field(None, max_length=100)
    quote_name: str | None = Field(None, max_length=255)
    subject: str | None = Field(None, max_length=255)

    # Links to CRM Entities
    customer_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None
    contact_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None

    # Terms & Delivery
    quote_valid_till: datetime | None = None
    insurance: str | None = Field(None, max_length=100)
    delivery_terms: str | None = Field(None, max_length=150)
    delivery_mode: str | None = Field(None, max_length=100)
    delivery_period: str | None = Field(None, max_length=100)
    ld_clause: str | None = Field(None, max_length=50)
    dispatch_form: str | None = Field(None, max_length=150)

    # Delivery Address
    delivery_country_region: str | None = Field("India", max_length=100)
    delivery_flat_no: str | None = Field(None, max_length=255)
    delivery_street_address: str | None = Field(None, max_length=255)
    delivery_city: str | None = Field(None, max_length=100)
    delivery_state_province: str | None = Field(None, max_length=100)
    delivery_zip_postal_code: str | None = Field(None, max_length=20)
    delivery_latitude: str | None = Field(None, max_length=50)
    delivery_longitude: str | None = Field(None, max_length=50)

    # Additional Remarks & Sales Person
    additional_remarks: str | None = None
    sales_person: str | None = Field(None, max_length=150)
    sales_person_phone: str | None = Field(None, max_length=40)

    # Payment Terms
    payment_terms: str | None = Field(None, max_length=100)
    terms_details: str | None = None

    # Rate Approval
    rate_approval_status: str = Field("Pending Rate", max_length=60)
    rate_approved_by: str | None = Field(None, max_length=150)
    rate_approval_date: date | None = None
    admin_rate_remarks: str | None = None

    # Conversion / Chase Up
    convertible_to_so: bool = False
    chaseup_1: datetime | None = None

    # Financial Totals
    freight_total: Decimal | None = Decimal("0.00")
    subtotal: Decimal | None = None
    discount: Decimal | None = None
    tax_amount: Decimal | None = None
    total_amount: Decimal | None = None


class QuoteCreate(QuoteBase):
    owner_id: uuid.UUID | None = None
    freight_rows: list[QuoteFreightIn] | None = None


class QuoteUpdate(BaseModel):
    quote_number: str | None = Field(None, max_length=100)
    quote_name: str | None = Field(None, max_length=255)
    subject: str | None = Field(None, max_length=255)

    customer_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None
    contact_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None

    quote_valid_till: datetime | None = None
    insurance: str | None = Field(None, max_length=100)
    delivery_terms: str | None = Field(None, max_length=150)
    delivery_mode: str | None = Field(None, max_length=100)
    delivery_period: str | None = Field(None, max_length=100)
    ld_clause: str | None = Field(None, max_length=50)
    dispatch_form: str | None = Field(None, max_length=150)

    delivery_country_region: str | None = Field(None, max_length=100)
    delivery_flat_no: str | None = Field(None, max_length=255)
    delivery_street_address: str | None = Field(None, max_length=255)
    delivery_city: str | None = Field(None, max_length=100)
    delivery_state_province: str | None = Field(None, max_length=100)
    delivery_zip_postal_code: str | None = Field(None, max_length=20)
    delivery_latitude: str | None = Field(None, max_length=50)
    delivery_longitude: str | None = Field(None, max_length=50)

    additional_remarks: str | None = None
    sales_person: str | None = Field(None, max_length=150)
    sales_person_phone: str | None = Field(None, max_length=40)

    payment_terms: str | None = Field(None, max_length=100)
    terms_details: str | None = None

    rate_approval_status: str | None = Field(None, max_length=60)
    rate_approved_by: str | None = Field(None, max_length=150)
    rate_approval_date: date | None = None
    admin_rate_remarks: str | None = None

    convertible_to_so: bool | None = None
    chaseup_1: datetime | None = None

    freight_total: Decimal | None = None
    subtotal: Decimal | None = None
    discount: Decimal | None = None
    tax_amount: Decimal | None = None
    total_amount: Decimal | None = None

    owner_id: uuid.UUID | None = None
    freight_rows: list[QuoteFreightIn] | None = None


class QuoteOut(QuoteBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID | None
    owner_id: uuid.UUID
    created_by_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    freight_rows: list[QuoteFreightOut] = Field(default_factory=list)

    @classmethod
    def from_quote(cls, quote: Any) -> "QuoteOut":
        return cls.model_validate(quote)


# ============================================================================
# Sales Order Item Schemas
# ============================================================================

class SalesOrderItemBase(BaseModel):
    serial_no: int | None = None
    product_name: str | None = Field(None, max_length=255)
    description: str | None = None
    hsn_code: str | None = Field(None, max_length=50)
    make: str | None = Field(None, max_length=100)
    size: str | None = Field(None, max_length=50)
    grade: str | None = Field(None, max_length=50)
    qty: Decimal | None = None
    unit: str | None = Field(None, max_length=20)
    qty_tolerance: Decimal | None = None
    list_price: Decimal | None = None
    amount: Decimal | None = None


class SalesOrderItemIn(SalesOrderItemBase):
    """Input row when creating or updating a sales order."""
    pass


class SalesOrderItemOut(SalesOrderItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    sales_order_id: uuid.UUID
    created_at: datetime
    updated_at: datetime


# ============================================================================
# Sales Order Schemas
# ============================================================================

class SalesOrderBase(BaseModel):
    # --- Sales Order Information ---
    so_number: str | None = Field(None, max_length=100)
    customer_name: str | None = Field(None, max_length=180)
    contact_name: str | None = Field(None, max_length=150)
    purchase_order_no: str | None = Field(None, max_length=100)
    purchase_order_date: datetime | None = None
    subject: str | None = Field(None, max_length=255)
    sales_order_date: datetime | None = None

    # Party emails
    party_name: str | None = Field(None, max_length=180)
    party_email_cc: str | None = Field(None, max_length=255)
    party_email_to: str | None = Field(None, max_length=255)
    party_email_bcc: str | None = Field(None, max_length=255)

    # --- Quote / Deal Reference Data ---
    quote_valid_till: datetime | None = None
    total_enquired_qty: Decimal | None = None
    total_dispatches_done: Decimal | None = None
    order_status: str = Field("Open", max_length=60)

    # --- Terms & Delivery ---
    delivery_period: str | None = Field(None, max_length=100)
    delivery_timeline: str | None = Field(None, max_length=150)
    delivery_term: str | None = Field(None, max_length=150)
    claim_submission_window_days: int | None = None
    delivery_mode: str | None = Field(None, max_length=100)
    insurance: str | None = Field(None, max_length=100)
    ld_clauses: str | None = Field(None, max_length=100)
    packing_type: str | None = Field(None, max_length=100)
    carrier: str | None = Field(None, max_length=150)
    dispatch_point: str | None = Field(None, max_length=150)

    # --- Terms and Conditions ---
    terms_and_conditions: str | None = None

    # --- Billing Address ---
    billing_country_region: str | None = Field(None, max_length=100)
    billing_flat_no: str | None = Field(None, max_length=255)
    billing_street_address: str | None = Field(None, max_length=255)
    billing_city: str | None = Field(None, max_length=100)
    billing_state_province: str | None = Field(None, max_length=100)
    billing_zip_postal_code: str | None = Field(None, max_length=20)
    billing_latitude: str | None = Field(None, max_length=50)
    billing_longitude: str | None = Field(None, max_length=50)

    # --- Shipping Address ---
    shipping_country_region: str | None = Field(None, max_length=100)
    shipping_flat_no: str | None = Field(None, max_length=255)
    shipping_street_address: str | None = Field(None, max_length=255)
    shipping_city: str | None = Field(None, max_length=100)
    shipping_state_province: str | None = Field(None, max_length=100)
    shipping_zip_postal_code: str | None = Field(None, max_length=20)
    shipping_latitude: str | None = Field(None, max_length=50)
    shipping_longitude: str | None = Field(None, max_length=50)

    # --- Delivery Address ---
    delivery_country_region: str | None = Field("India", max_length=100)
    delivery_flat_no: str | None = Field(None, max_length=255)
    delivery_street_address: str | None = Field(None, max_length=255)
    delivery_city: str | None = Field(None, max_length=100)
    delivery_state_province: str | None = Field(None, max_length=100)
    delivery_zip_postal_code: str | None = Field(None, max_length=20)
    delivery_latitude: str | None = Field(None, max_length=50)
    delivery_longitude: str | None = Field(None, max_length=50)

    # --- Description Information ---
    description: str | None = None

    # --- Misc ---
    customer_no: str | None = Field(None, max_length=100)
    excise_duty: Decimal | None = None
    pending: str | None = Field(None, max_length=100)
    sales_person_email: str | None = Field(None, max_length=255)
    sales_commission: Decimal | None = None

    # --- CRM Links ---
    customer_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None
    quote_id: uuid.UUID | None = None
    contact_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None

    # --- Financial Totals ---
    subtotal: Decimal | None = None
    discount: Decimal | None = None
    tax_amount: Decimal | None = None
    total_amount: Decimal | None = None


class SalesOrderCreate(SalesOrderBase):
    owner_id: uuid.UUID | None = None
    order_items: list[SalesOrderItemIn] | None = None


class SalesOrderUpdate(BaseModel):
    so_number: str | None = Field(None, max_length=100)
    customer_name: str | None = Field(None, max_length=180)
    contact_name: str | None = Field(None, max_length=150)
    purchase_order_no: str | None = Field(None, max_length=100)
    purchase_order_date: datetime | None = None
    subject: str | None = Field(None, max_length=255)
    sales_order_date: datetime | None = None

    party_name: str | None = Field(None, max_length=180)
    party_email_cc: str | None = Field(None, max_length=255)
    party_email_to: str | None = Field(None, max_length=255)
    party_email_bcc: str | None = Field(None, max_length=255)

    quote_valid_till: datetime | None = None
    total_enquired_qty: Decimal | None = None
    total_dispatches_done: Decimal | None = None
    order_status: str | None = Field(None, max_length=60)

    delivery_period: str | None = Field(None, max_length=100)
    delivery_timeline: str | None = Field(None, max_length=150)
    delivery_term: str | None = Field(None, max_length=150)
    claim_submission_window_days: int | None = None
    delivery_mode: str | None = Field(None, max_length=100)
    insurance: str | None = Field(None, max_length=100)
    ld_clauses: str | None = Field(None, max_length=100)
    packing_type: str | None = Field(None, max_length=100)
    carrier: str | None = Field(None, max_length=150)
    dispatch_point: str | None = Field(None, max_length=150)

    terms_and_conditions: str | None = None

    billing_country_region: str | None = Field(None, max_length=100)
    billing_flat_no: str | None = Field(None, max_length=255)
    billing_street_address: str | None = Field(None, max_length=255)
    billing_city: str | None = Field(None, max_length=100)
    billing_state_province: str | None = Field(None, max_length=100)
    billing_zip_postal_code: str | None = Field(None, max_length=20)
    billing_latitude: str | None = Field(None, max_length=50)
    billing_longitude: str | None = Field(None, max_length=50)

    shipping_country_region: str | None = Field(None, max_length=100)
    shipping_flat_no: str | None = Field(None, max_length=255)
    shipping_street_address: str | None = Field(None, max_length=255)
    shipping_city: str | None = Field(None, max_length=100)
    shipping_state_province: str | None = Field(None, max_length=100)
    shipping_zip_postal_code: str | None = Field(None, max_length=20)
    shipping_latitude: str | None = Field(None, max_length=50)
    shipping_longitude: str | None = Field(None, max_length=50)

    delivery_country_region: str | None = Field(None, max_length=100)
    delivery_flat_no: str | None = Field(None, max_length=255)
    delivery_street_address: str | None = Field(None, max_length=255)
    delivery_city: str | None = Field(None, max_length=100)
    delivery_state_province: str | None = Field(None, max_length=100)
    delivery_zip_postal_code: str | None = Field(None, max_length=20)
    delivery_latitude: str | None = Field(None, max_length=50)
    delivery_longitude: str | None = Field(None, max_length=50)

    description: str | None = None

    customer_no: str | None = Field(None, max_length=100)
    excise_duty: Decimal | None = None
    pending: str | None = Field(None, max_length=100)
    sales_person_email: str | None = Field(None, max_length=255)
    sales_commission: Decimal | None = None

    customer_id: uuid.UUID | None = None
    deal_id: uuid.UUID | None = None
    quote_id: uuid.UUID | None = None
    contact_id: uuid.UUID | None = None
    lead_id: uuid.UUID | None = None

    subtotal: Decimal | None = None
    discount: Decimal | None = None
    tax_amount: Decimal | None = None
    total_amount: Decimal | None = None

    owner_id: uuid.UUID | None = None
    order_items: list[SalesOrderItemIn] | None = None


class SalesOrderOut(SalesOrderBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID | None
    owner_id: uuid.UUID
    created_by_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    order_items: list[SalesOrderItemOut] = Field(default_factory=list)

    @classmethod
    def from_sales_order(cls, sales_order: Any) -> "SalesOrderOut":
        return cls.model_validate(sales_order)