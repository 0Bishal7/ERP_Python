


# import uuid
# from datetime import date, datetime
# from decimal import Decimal

# from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Index, Numeric, String, Text, Uuid
# from sqlalchemy.orm import Mapped, mapped_column, relationship

# from app.core.base import Base, TimestampMixin, uuid_pk


# class Lead(Base, TimestampMixin):
#     """A prospect that can later be qualified into the deal and order flow."""

#     __tablename__ = "crm_leads"
#     __table_args__ = (Index("ix_crm_leads_org_status", "organization_id", "status"),)

#     id: Mapped[uuid.UUID] = uuid_pk()
#     organization_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
#     )
#     company_name: Mapped[str] = mapped_column(String(180), index=True)
#     contact_name: Mapped[str] = mapped_column(String(150))
#     email: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
#     phone: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     contact_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     department_type: Mapped[str | None] = mapped_column(String(80), nullable=True)
#     industry: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     company_level: Mapped[str | None] = mapped_column(String(60), nullable=True)
#     customer_type: Mapped[str | None] = mapped_column(String(80), nullable=True)
#     lead_source: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     tender_site: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     unit: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     status: Mapped[str] = mapped_column(String(30), default="New", index=True)
#     notes: Mapped[str | None] = mapped_column(Text, nullable=True)
#     owner_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
#     )
#     created_by_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
#     )
#     owner = relationship("User", foreign_keys=[owner_id], lazy="joined")

#     # --- Delivery Information ---
#     delivery_country: Mapped[str | None] = mapped_column(String(100), nullable=True, default="India")
#     delivery_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     delivery_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     delivery_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     delivery_state: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     delivery_zip_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
#     delivery_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     delivery_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

#     # --- Department Information ---
#     lead_generator_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
#     lead_generator_email: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     lead_generator_phone: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     tender_id: Mapped[str | None] = mapped_column(String(100), nullable=True)

#     # --- Financial Guarantees ---
#     bg_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     bg_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     bg_validity_date: Mapped[date | None] = mapped_column(Date, nullable=True)
#     bg_address: Mapped[str | None] = mapped_column(Text, nullable=True)

#     emd_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     emd_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     emd_validity_date: Mapped[date | None] = mapped_column(Date, nullable=True)
#     emd_address: Mapped[str | None] = mapped_column(Text, nullable=True)

#     # --- Description Information ---
#     description: Mapped[str | None] = mapped_column(Text, nullable=True)
#     email_opt_out: Mapped[bool | None] = mapped_column(Boolean, nullable=True, default=False)
#     fax: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     annual_revenue: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     no_of_employees: Mapped[int | None] = mapped_column(nullable=True)
#     twitter: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     skype_id: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     email_body: Mapped[str | None] = mapped_column(Text, nullable=True)

#     # --- Enquiry (Assuming single row fields based on screenshot) ---
#     enquiry_item: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     enquiry_description: Mapped[str | None] = mapped_column(Text, nullable=True)
#     enquiry_make: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     enquiry_size: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     enquiry_grade: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     enquiry_quantity: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     enquiry_units: Mapped[str | None] = mapped_column(String(20), nullable=True, default="MT")
#     total_enquiry_qty: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     tolerance_qty: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)


# class Deal(Base, TimestampMixin):
#     """Represents a potential revenue opportunity in the sales pipeline."""

#     __tablename__ = "crm_deals"
#     __table_args__ = (Index("ix_crm_deals_org_stage", "organization_id", "stage"),)

#     id: Mapped[uuid.UUID] = uuid_pk()
#     organization_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
#     )
    
#     # --- Deal Information (Based on Screenshot) ---
#     deal_name: Mapped[str] = mapped_column(String(255), index=True)
#     contact_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
#     group: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     customer_level: Mapped[str | None] = mapped_column(String(60), nullable=True)
    
#     # Financial Identifiers
#     gstin: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     pan: Mapped[str | None] = mapped_column(String(20), nullable=True)
    
#     # Contact & Communication
#     contact_number: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     gupshup_whatsapp_opt_in: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
#     # Pipeline & Sales Data
#     stage: Mapped[str] = mapped_column(String(50), default="Enquiry", index=True) # e.g., Enquiry, Qualified, Proposal
#     pipeline: Mapped[str | None] = mapped_column(String(100), nullable=True, default="Standard (Standard)")
#     payment_terms: Mapped[str | None] = mapped_column(String(100), nullable=True, default="Immediate Pay")
#     order_won_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
#     amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    
#     # Inventory / Order Specifics
#     quantity_tolerance: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     leads_subject: Mapped[str | None] = mapped_column(String(255), nullable=True)
    
#     # --- Follow Up ---
#     next_follow_up_date_time: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
#     next_follow_up_remark: Mapped[str | None] = mapped_column(Text, nullable=True)
#     lead_receive_date_time: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

#     # --- Payment Tracker ---
#     total_payments_received: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True, default=0.00)

#     # --- Relationships ---
#     owner_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
#     )
#     created_by_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
#     )
    
#     # Optional: Link back to Lead if this Deal was converted from a Lead
#     lead_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True
#     )

#     # Relations
#     owner = relationship("User", foreign_keys=[owner_id], lazy="joined")
#     lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")


# class Contact(Base, TimestampMixin):
#     """A person/contact record (mirrors Zoho CRM Contacts module)."""

#     __tablename__ = "crm_contacts"
#     __table_args__ = (
#         Index("ix_crm_contacts_org_type", "organization_id", "contact_type"),
#         Index("ix_crm_contacts_org_dept", "organization_id", "department_type"),
#     )

#     id: Mapped[uuid.UUID] = uuid_pk()
#     organization_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
#     )

#     # --- Contact Information ---
#     first_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
#     last_name: Mapped[str] = mapped_column(String(150), index=True)  # required, like Zoho
#     customer_name: Mapped[str | None] = mapped_column(String(180), nullable=True, index=True)

#     email: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
#     secondary_email: Mapped[str | None] = mapped_column(String(255), nullable=True)  # Description Info section in screenshot
#     mobile_1: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     mobile_2: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     landline_no: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     landline_no_2: Mapped[str | None] = mapped_column(String(40), nullable=True)

#     account_level: Mapped[str | None] = mapped_column(String(60), nullable=True)
#     contact_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     lead_source: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     title: Mapped[str | None] = mapped_column(String(150), nullable=True)
#     department_type: Mapped[str | None] = mapped_column(String(80), nullable=True)

#     gupshup_whatsapp_opt_in: Mapped[bool] = mapped_column(
#         Boolean, default=False, nullable=False
#     )

#     # --- Address Information: Mailing Address ---
#     mailing_country_region: Mapped[str | None] = mapped_column(String(100), nullable=True, default="India")
#     mailing_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     mailing_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     mailing_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     mailing_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     mailing_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
#     mailing_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     mailing_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

#     # --- Address Information: Other Address ---
#     other_country_region: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     other_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     other_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     other_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     other_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     other_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
#     other_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     other_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

#     # --- Description Information ---
#     description: Mapped[str | None] = mapped_column(Text, nullable=True)

#     # --- Ownership / Auditing ---
#     owner_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
#     )
#     created_by_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
#     )

#     # Optional links to existing CRM records (consistent with your Lead/Deal flow)
#     lead_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True
#     )
#     deal_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_deals.id", ondelete="SET NULL"), nullable=True
#     )

#     # --- Relationships ---
#     owner = relationship("User", foreign_keys=[owner_id], lazy="joined")
#     lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")
#     deal = relationship("Deal", foreign_keys=[deal_id], lazy="joined")


# class Customer(Base, TimestampMixin):
#     """A customer/account record (mirrors Zoho CRM Accounts/Customers module)."""

#     __tablename__ = "crm_customers"
#     __table_args__ = (
#         Index("ix_crm_customers_org_type", "organization_id", "type"),
#         Index("ix_crm_customers_org_industry", "organization_id", "industry"),
#         Index("ix_crm_customers_org_status", "organization_id", "company_status"),
#     )

#     id: Mapped[uuid.UUID] = uuid_pk()
#     organization_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
#     )

#     # --- Customer Information ---
#     customer_owner_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
#     )
#     customer_name: Mapped[str] = mapped_column(String(180), index=True)
#     parent_customer: Mapped[str | None] = mapped_column(String(180), nullable=True)
#     customer_number: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
#     type: Mapped[str | None] = mapped_column(
#         String(100), nullable=True
#     )  # e.g., Limited, LLP, Partnership, Proprietorship, PSU/GOVPVT
#     industry: Mapped[str | None] = mapped_column(String(150), nullable=True)

#     # --- Right Column of Customer Information ---
#     company_status: Mapped[str | None] = mapped_column(String(60), nullable=True)
#     landline_phone: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     mobile: Mapped[str | None] = mapped_column(String(40), nullable=True)
#     website: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     ownership: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     email_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)

#     attachment_if_any: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     vendo_registration_form: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     vendor_code: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     group: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     gstin: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     gupshup_whatsapp_message_opt_in: Mapped[bool] = mapped_column(
#         Boolean, default=False, nullable=False
#     )

#     # --- Address Information: Registered Office ---
#     registered_country_region: Mapped[str | None] = mapped_column(
#         String(100), nullable=True, default="India"
#     )
#     registered_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     registered_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     registered_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     registered_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     registered_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
#     registered_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     registered_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

#     # --- Account Level / Type / PAN ---
#     account_level: Mapped[str | None] = mapped_column(String(60), nullable=True)
#     customer_type: Mapped[str | None] = mapped_column(String(80), nullable=True)
#     pan: Mapped[str | None] = mapped_column(String(20), nullable=True)

#     # --- Address Information: Corporate Office ---
#     corporate_country_region: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     corporate_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     corporate_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     corporate_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     corporate_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     corporate_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
#     corporate_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     corporate_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

#     # --- Description Information ---
#     description: Mapped[str | None] = mapped_column(Text, nullable=True)

#     # --- Ownership / Auditing ---
#     created_by_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
#     )

#     # Optional links to existing CRM records (consistent with your Lead/Deal/Contact flow)
#     lead_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True
#     )
#     deal_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_deals.id", ondelete="SET NULL"), nullable=True
#     )
#     contact_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_contacts.id", ondelete="SET NULL"), nullable=True
#     )

#     # --- Relationships ---
#     owner = relationship("User", foreign_keys=[customer_owner_id], lazy="joined")
#     lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")
#     deal = relationship("Deal", foreign_keys=[deal_id], lazy="joined")
#     contact = relationship("Contact", foreign_keys=[contact_id], lazy="joined")


# class Quote(Base, TimestampMixin):
#     """A quote record (mirrors Zoho CRM Quotes module)."""

#     __tablename__ = "crm_quotes"
#     __table_args__ = (
#         Index("ix_crm_quotes_org_status", "organization_id", "rate_approval_status"),
#         Index("ix_crm_quotes_org_customer", "organization_id", "customer_id"),
#         Index("ix_crm_quotes_org_deal", "organization_id", "deal_id"),
#     )

#     id: Mapped[uuid.UUID] = uuid_pk()
#     organization_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
#     )

#     # --- Core Identifiers ---
#     quote_number: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
#     quote_name: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
#     subject: Mapped[str | None] = mapped_column(String(255), nullable=True)

#     # --- Links to CRM Entities ---
#     customer_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_customers.id", ondelete="SET NULL"), nullable=True, index=True
#     )
#     deal_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_deals.id", ondelete="SET NULL"), nullable=True, index=True
#     )
#     contact_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_contacts.id", ondelete="SET NULL"), nullable=True, index=True
#     )
#     lead_id: Mapped[uuid.UUID | None] = mapped_column(
#         Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True, index=True
#     )

#     # --- Terms & Delivery ---
#     quote_valid_till: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
#     insurance: Mapped[str | None] = mapped_column(String(100), nullable=True)  # e.g., Client, ARASPL
#     delivery_terms: Mapped[str | None] = mapped_column(String(150), nullable=True)  # e.g., ExWorks
#     delivery_mode: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     delivery_period: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     ld_clause: Mapped[str | None] = mapped_column(String(50), nullable=True)  # e.g., NO / YES
#     dispatch_form: Mapped[str | None] = mapped_column(String(150), nullable=True)

#     # --- Delivery Address ---
#     delivery_country_region: Mapped[str | None] = mapped_column(
#         String(100), nullable=True, default="India"
#     )
#     delivery_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     delivery_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     delivery_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     delivery_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     delivery_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
#     delivery_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
#     delivery_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

#     # --- Additional Remarks & Sales Person ---
#     additional_remarks: Mapped[str | None] = mapped_column(Text, nullable=True)
#     sales_person: Mapped[str | None] = mapped_column(String(150), nullable=True)
#     sales_person_phone: Mapped[str | None] = mapped_column(String(40), nullable=True)

#     # --- Payment Terms ---
#     payment_terms: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     terms_details: Mapped[str | None] = mapped_column(Text, nullable=True)

#     # --- Rate Approval ---
#     rate_approval_status: Mapped[str] = mapped_column(
#         String(60), default="Pending Rate", nullable=False, index=True
#     )
#     rate_approved_by: Mapped[str | None] = mapped_column(String(150), nullable=True)
#     rate_approval_date: Mapped[date | None] = mapped_column(Date, nullable=True)
#     admin_rate_remarks: Mapped[str | None] = mapped_column(Text, nullable=True)

#     # --- Conversion / Chase Up ---
#     convertible_to_so: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
#     chaseup_1: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

#     # --- Financial Totals ---
#     freight_total: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True, default=0.00)
#     subtotal: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     discount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     tax_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     total_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)

#     # --- Ownership / Auditing ---
#     owner_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
#     )
#     created_by_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
#     )

#     # --- Relationships ---
#     owner = relationship("User", foreign_keys=[owner_id], lazy="joined")
#     customer = relationship("Customer", foreign_keys=[customer_id], lazy="joined")
#     deal = relationship("Deal", foreign_keys=[deal_id], lazy="joined")
#     contact = relationship("Contact", foreign_keys=[contact_id], lazy="joined")
#     lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")
#     freight_rows = relationship(
#         "QuoteFreight", back_populates="quote", cascade="all, delete-orphan", lazy="selectin"
#     )


# class QuoteFreight(Base, TimestampMixin):
#     """A single freight row belonging to a Quote (Freight table in Zoho CRM)."""

#     __tablename__ = "crm_quote_freights"
#     __table_args__ = (Index("ix_crm_quote_freights_quote", "quote_id"),)

#     id: Mapped[uuid.UUID] = uuid_pk()
#     quote_id: Mapped[uuid.UUID] = mapped_column(
#         Uuid, ForeignKey("crm_quotes.id", ondelete="CASCADE"), nullable=False, index=True
#     )

#     freight_from: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     freight_charge: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     final_freight_region: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
#     loading_unloading_charge: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     miscellaneous_charges: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
#     remarks: Mapped[str | None] = mapped_column(Text, nullable=True)
#     total: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)

#     # --- Relationship ---
#     quote = relationship("Quote", back_populates="freight_rows")
import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Index, Numeric, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.base import Base, TimestampMixin, uuid_pk


class Lead(Base, TimestampMixin):
    """A prospect that can later be qualified into the deal and order flow."""

    __tablename__ = "crm_leads"
    __table_args__ = (Index("ix_crm_leads_org_status", "organization_id", "status"),)

    id: Mapped[uuid.UUID] = uuid_pk()
    organization_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
    )
    company_name: Mapped[str] = mapped_column(String(180), index=True)
    contact_name: Mapped[str] = mapped_column(String(150))
    email: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    phone: Mapped[str | None] = mapped_column(String(40), nullable=True)
    contact_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
    department_type: Mapped[str | None] = mapped_column(String(80), nullable=True)
    industry: Mapped[str | None] = mapped_column(String(100), nullable=True)
    company_level: Mapped[str | None] = mapped_column(String(60), nullable=True)
    customer_type: Mapped[str | None] = mapped_column(String(80), nullable=True)
    lead_source: Mapped[str | None] = mapped_column(String(100), nullable=True)
    tender_site: Mapped[str | None] = mapped_column(String(100), nullable=True)
    unit: Mapped[str | None] = mapped_column(String(40), nullable=True)
    status: Mapped[str] = mapped_column(String(30), default="New", index=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    owner_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    owner = relationship("User", foreign_keys=[owner_id], lazy="joined")

    # --- Delivery Information ---
    delivery_country: Mapped[str | None] = mapped_column(String(100), nullable=True, default="India")
    delivery_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    delivery_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    delivery_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    delivery_state: Mapped[str | None] = mapped_column(String(100), nullable=True)
    delivery_zip_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    delivery_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    delivery_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Department Information ---
    lead_generator_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
    lead_generator_email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    lead_generator_phone: Mapped[str | None] = mapped_column(String(40), nullable=True)
    tender_id: Mapped[str | None] = mapped_column(String(100), nullable=True)

    # --- Financial Guarantees ---
    bg_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    bg_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    bg_validity_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    bg_address: Mapped[str | None] = mapped_column(Text, nullable=True)

    emd_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    emd_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    emd_validity_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    emd_address: Mapped[str | None] = mapped_column(Text, nullable=True)

    # --- Description Information ---
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    email_opt_out: Mapped[bool | None] = mapped_column(Boolean, nullable=True, default=False)
    fax: Mapped[str | None] = mapped_column(String(40), nullable=True)
    annual_revenue: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    no_of_employees: Mapped[int | None] = mapped_column(nullable=True)
    twitter: Mapped[str | None] = mapped_column(String(100), nullable=True)
    skype_id: Mapped[str | None] = mapped_column(String(100), nullable=True)
    email_body: Mapped[str | None] = mapped_column(Text, nullable=True)

    # --- Enquiry (Assuming single row fields based on screenshot) ---
    enquiry_item: Mapped[str | None] = mapped_column(String(255), nullable=True)
    enquiry_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    enquiry_make: Mapped[str | None] = mapped_column(String(100), nullable=True)
    enquiry_size: Mapped[str | None] = mapped_column(String(50), nullable=True)
    enquiry_grade: Mapped[str | None] = mapped_column(String(50), nullable=True)
    enquiry_quantity: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    enquiry_units: Mapped[str | None] = mapped_column(String(20), nullable=True, default="MT")
    total_enquiry_qty: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    tolerance_qty: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)


class Deal(Base, TimestampMixin):
    """Represents a potential revenue opportunity in the sales pipeline."""

    __tablename__ = "crm_deals"
    __table_args__ = (Index("ix_crm_deals_org_stage", "organization_id", "stage"),)

    id: Mapped[uuid.UUID] = uuid_pk()
    organization_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
    )
    
    # --- Deal Information (Based on Screenshot) ---
    deal_name: Mapped[str] = mapped_column(String(255), index=True)
    contact_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
    group: Mapped[str | None] = mapped_column(String(100), nullable=True)
    customer_level: Mapped[str | None] = mapped_column(String(60), nullable=True)
    
    # Financial Identifiers
    gstin: Mapped[str | None] = mapped_column(String(50), nullable=True)
    pan: Mapped[str | None] = mapped_column(String(20), nullable=True)
    
    # Contact & Communication
    contact_number: Mapped[str | None] = mapped_column(String(40), nullable=True)
    gupshup_whatsapp_opt_in: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Pipeline & Sales Data
    stage: Mapped[str] = mapped_column(String(50), default="Enquiry", index=True) # e.g., Enquiry, Qualified, Proposal
    pipeline: Mapped[str | None] = mapped_column(String(100), nullable=True, default="Standard (Standard)")
    payment_terms: Mapped[str | None] = mapped_column(String(100), nullable=True, default="Immediate Pay")
    order_won_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    
    # Inventory / Order Specifics
    quantity_tolerance: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    leads_subject: Mapped[str | None] = mapped_column(String(255), nullable=True)
    
    # --- Follow Up ---
    next_follow_up_date_time: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    next_follow_up_remark: Mapped[str | None] = mapped_column(Text, nullable=True)
    lead_receive_date_time: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    # --- Payment Tracker ---
    total_payments_received: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True, default=0.00)

    # --- Relationships ---
    owner_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    
    # Optional: Link back to Lead if this Deal was converted from a Lead
    lead_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True
    )

    # Relations
    owner = relationship("User", foreign_keys=[owner_id], lazy="joined")
    lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")


class Contact(Base, TimestampMixin):
    """A person/contact record (mirrors Zoho CRM Contacts module)."""

    __tablename__ = "crm_contacts"
    __table_args__ = (
        Index("ix_crm_contacts_org_type", "organization_id", "contact_type"),
        Index("ix_crm_contacts_org_dept", "organization_id", "department_type"),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    organization_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
    )

    # --- Contact Information ---
    first_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
    last_name: Mapped[str] = mapped_column(String(150), index=True)  # required, like Zoho
    customer_name: Mapped[str | None] = mapped_column(String(180), nullable=True, index=True)

    email: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    secondary_email: Mapped[str | None] = mapped_column(String(255), nullable=True)  # Description Info section in screenshot
    mobile_1: Mapped[str | None] = mapped_column(String(40), nullable=True)
    mobile_2: Mapped[str | None] = mapped_column(String(40), nullable=True)
    landline_no: Mapped[str | None] = mapped_column(String(40), nullable=True)
    landline_no_2: Mapped[str | None] = mapped_column(String(40), nullable=True)

    account_level: Mapped[str | None] = mapped_column(String(60), nullable=True)
    contact_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
    lead_source: Mapped[str | None] = mapped_column(String(100), nullable=True)
    title: Mapped[str | None] = mapped_column(String(150), nullable=True)
    department_type: Mapped[str | None] = mapped_column(String(80), nullable=True)

    gupshup_whatsapp_opt_in: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )

    # --- Address Information: Mailing Address ---
    mailing_country_region: Mapped[str | None] = mapped_column(String(100), nullable=True, default="India")
    mailing_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    mailing_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    mailing_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    mailing_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
    mailing_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    mailing_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    mailing_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Address Information: Other Address ---
    other_country_region: Mapped[str | None] = mapped_column(String(100), nullable=True)
    other_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    other_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    other_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    other_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
    other_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    other_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    other_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Description Information ---
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # --- Ownership / Auditing ---
    owner_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )

    # Optional links to existing CRM records (consistent with your Lead/Deal flow)
    lead_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True
    )
    deal_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_deals.id", ondelete="SET NULL"), nullable=True
    )

    # --- Relationships ---
    owner = relationship("User", foreign_keys=[owner_id], lazy="joined")
    lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")
    deal = relationship("Deal", foreign_keys=[deal_id], lazy="joined")


class Customer(Base, TimestampMixin):
    """A customer/account record (mirrors Zoho CRM Accounts/Customers module)."""

    __tablename__ = "crm_customers"
    __table_args__ = (
        Index("ix_crm_customers_org_type", "organization_id", "type"),
        Index("ix_crm_customers_org_industry", "organization_id", "industry"),
        Index("ix_crm_customers_org_status", "organization_id", "company_status"),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    organization_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
    )

    # --- Customer Information ---
    customer_owner_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    customer_name: Mapped[str] = mapped_column(String(180), index=True)
    parent_customer: Mapped[str | None] = mapped_column(String(180), nullable=True)
    customer_number: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    type: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )  # e.g., Limited, LLP, Partnership, Proprietorship, PSU/GOVPVT
    industry: Mapped[str | None] = mapped_column(String(150), nullable=True)

    # --- Right Column of Customer Information ---
    company_status: Mapped[str | None] = mapped_column(String(60), nullable=True)
    landline_phone: Mapped[str | None] = mapped_column(String(40), nullable=True)
    mobile: Mapped[str | None] = mapped_column(String(40), nullable=True)
    website: Mapped[str | None] = mapped_column(String(255), nullable=True)
    ownership: Mapped[str | None] = mapped_column(String(100), nullable=True)
    email_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)

    attachment_if_any: Mapped[str | None] = mapped_column(String(255), nullable=True)
    vendo_registration_form: Mapped[str | None] = mapped_column(String(255), nullable=True)
    vendor_code: Mapped[str | None] = mapped_column(String(100), nullable=True)
    group: Mapped[str | None] = mapped_column(String(100), nullable=True)
    gstin: Mapped[str | None] = mapped_column(String(50), nullable=True)
    gupshup_whatsapp_message_opt_in: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )

    # --- Address Information: Registered Office ---
    registered_country_region: Mapped[str | None] = mapped_column(
        String(100), nullable=True, default="India"
    )
    registered_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    registered_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    registered_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    registered_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
    registered_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    registered_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    registered_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Account Level / Type / PAN ---
    account_level: Mapped[str | None] = mapped_column(String(60), nullable=True)
    customer_type: Mapped[str | None] = mapped_column(String(80), nullable=True)
    pan: Mapped[str | None] = mapped_column(String(20), nullable=True)

    # --- Address Information: Corporate Office ---
    corporate_country_region: Mapped[str | None] = mapped_column(String(100), nullable=True)
    corporate_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    corporate_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    corporate_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    corporate_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
    corporate_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    corporate_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    corporate_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Description Information ---
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # --- Ownership / Auditing ---
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )

    # Optional links to existing CRM records (consistent with your Lead/Deal/Contact flow)
    lead_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True
    )
    deal_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_deals.id", ondelete="SET NULL"), nullable=True
    )
    contact_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_contacts.id", ondelete="SET NULL"), nullable=True
    )

    # --- Relationships ---
    owner = relationship("User", foreign_keys=[customer_owner_id], lazy="joined")
    lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")
    deal = relationship("Deal", foreign_keys=[deal_id], lazy="joined")
    contact = relationship("Contact", foreign_keys=[contact_id], lazy="joined")


class Quote(Base, TimestampMixin):
    """A quote record (mirrors Zoho CRM Quotes module)."""

    __tablename__ = "crm_quotes"
    __table_args__ = (
        Index("ix_crm_quotes_org_status", "organization_id", "rate_approval_status"),
        Index("ix_crm_quotes_org_customer", "organization_id", "customer_id"),
        Index("ix_crm_quotes_org_deal", "organization_id", "deal_id"),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    organization_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
    )

    # --- Core Identifiers ---
    quote_number: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    quote_name: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    subject: Mapped[str | None] = mapped_column(String(255), nullable=True)

    # --- Links to CRM Entities ---
    customer_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_customers.id", ondelete="SET NULL"), nullable=True, index=True
    )
    deal_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_deals.id", ondelete="SET NULL"), nullable=True, index=True
    )
    contact_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_contacts.id", ondelete="SET NULL"), nullable=True, index=True
    )
    lead_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True, index=True
    )

    # --- Terms & Delivery ---
    quote_valid_till: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    insurance: Mapped[str | None] = mapped_column(String(100), nullable=True)  # e.g., Client, ARASPL
    delivery_terms: Mapped[str | None] = mapped_column(String(150), nullable=True)  # e.g., ExWorks
    delivery_mode: Mapped[str | None] = mapped_column(String(100), nullable=True)
    delivery_period: Mapped[str | None] = mapped_column(String(100), nullable=True)
    ld_clause: Mapped[str | None] = mapped_column(String(50), nullable=True)  # e.g., NO / YES
    dispatch_form: Mapped[str | None] = mapped_column(String(150), nullable=True)

    # --- Delivery Address ---
    delivery_country_region: Mapped[str | None] = mapped_column(
        String(100), nullable=True, default="India"
    )
    delivery_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    delivery_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    delivery_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    delivery_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
    delivery_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    delivery_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    delivery_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Additional Remarks & Sales Person ---
    additional_remarks: Mapped[str | None] = mapped_column(Text, nullable=True)
    sales_person: Mapped[str | None] = mapped_column(String(150), nullable=True)
    sales_person_phone: Mapped[str | None] = mapped_column(String(40), nullable=True)

    # --- Payment Terms ---
    payment_terms: Mapped[str | None] = mapped_column(String(100), nullable=True)
    terms_details: Mapped[str | None] = mapped_column(Text, nullable=True)

    # --- Rate Approval ---
    rate_approval_status: Mapped[str] = mapped_column(
        String(60), default="Pending Rate", nullable=False, index=True
    )
    rate_approved_by: Mapped[str | None] = mapped_column(String(150), nullable=True)
    rate_approval_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    admin_rate_remarks: Mapped[str | None] = mapped_column(Text, nullable=True)

    # --- Conversion / Chase Up ---
    convertible_to_so: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    chaseup_1: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    # --- Financial Totals ---
    freight_total: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True, default=0.00)
    subtotal: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    discount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    tax_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    total_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)

    # --- Ownership / Auditing ---
    owner_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )

    # --- Relationships ---
    owner = relationship("User", foreign_keys=[owner_id], lazy="joined")
    customer = relationship("Customer", foreign_keys=[customer_id], lazy="joined")
    deal = relationship("Deal", foreign_keys=[deal_id], lazy="joined")
    contact = relationship("Contact", foreign_keys=[contact_id], lazy="joined")
    lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")
    freight_rows = relationship(
        "QuoteFreight", back_populates="quote", cascade="all, delete-orphan", lazy="selectin"
    )


class QuoteFreight(Base, TimestampMixin):
    """A single freight row belonging to a Quote (Freight table in Zoho CRM)."""

    __tablename__ = "crm_quote_freights"
    __table_args__ = (Index("ix_crm_quote_freights_quote", "quote_id"),)

    id: Mapped[uuid.UUID] = uuid_pk()
    quote_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("crm_quotes.id", ondelete="CASCADE"), nullable=False, index=True
    )

    freight_from: Mapped[str | None] = mapped_column(String(255), nullable=True)
    freight_charge: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    final_freight_region: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    loading_unloading_charge: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    miscellaneous_charges: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    remarks: Mapped[str | None] = mapped_column(Text, nullable=True)
    total: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)

    # --- Relationship ---
    quote = relationship("Quote", back_populates="freight_rows")


class SalesOrder(Base, TimestampMixin):
    """A sales order record (mirrors Zoho CRM Sales Orders module)."""

    __tablename__ = "crm_sales_orders"
    __table_args__ = (
        Index("ix_crm_sales_orders_org_status", "organization_id", "order_status"),
        Index("ix_crm_sales_orders_org_customer", "organization_id", "customer_id"),
        Index("ix_crm_sales_orders_org_deal", "organization_id", "deal_id"),
        Index("ix_crm_sales_orders_org_quote", "organization_id", "quote_id"),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    organization_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
    )

    # --- Sales Order Information ---
    so_number: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    customer_name: Mapped[str | None] = mapped_column(String(180), nullable=True, index=True)
    contact_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
    purchase_order_no: Mapped[str | None] = mapped_column(String(100), nullable=True)
    purchase_order_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    subject: Mapped[str | None] = mapped_column(String(255), nullable=True)
    sales_order_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    # Party emails
    party_name: Mapped[str | None] = mapped_column(String(180), nullable=True)
    party_email_cc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    party_email_to: Mapped[str | None] = mapped_column(String(255), nullable=True)
    party_email_bcc: Mapped[str | None] = mapped_column(String(255), nullable=True)

    # --- Quote / Deal Reference Data ---
    quote_valid_till: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    total_enquired_qty: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    total_dispatches_done: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    order_status: Mapped[str] = mapped_column(String(60), default="Open", nullable=False, index=True)

    # --- Terms & Delivery ---
    delivery_period: Mapped[str | None] = mapped_column(String(100), nullable=True)
    delivery_timeline: Mapped[str | None] = mapped_column(String(150), nullable=True)
    delivery_term: Mapped[str | None] = mapped_column(String(150), nullable=True)
    claim_submission_window_days: Mapped[int | None] = mapped_column(nullable=True)
    delivery_mode: Mapped[str | None] = mapped_column(String(100), nullable=True)
    insurance: Mapped[str | None] = mapped_column(String(100), nullable=True)  # e.g., Client, ARASPL
    ld_clauses: Mapped[str | None] = mapped_column(String(100), nullable=True)
    packing_type: Mapped[str | None] = mapped_column(String(100), nullable=True)
    carrier: Mapped[str | None] = mapped_column(String(150), nullable=True)
    dispatch_point: Mapped[str | None] = mapped_column(String(150), nullable=True)

    # --- Terms and Conditions ---
    terms_and_conditions: Mapped[str | None] = mapped_column(Text, nullable=True)

    # --- Address Information: Billing Address ---
    billing_country_region: Mapped[str | None] = mapped_column(String(100), nullable=True)
    billing_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    billing_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    billing_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    billing_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
    billing_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    billing_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    billing_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Address Information: Shipping Address ---
    shipping_country_region: Mapped[str | None] = mapped_column(String(100), nullable=True)
    shipping_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    shipping_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    shipping_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    shipping_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
    shipping_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    shipping_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    shipping_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Address Information: Delivery Address ---
    delivery_country_region: Mapped[str | None] = mapped_column(
        String(100), nullable=True, default="India"
    )
    delivery_flat_no: Mapped[str | None] = mapped_column(String(255), nullable=True)
    delivery_street_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    delivery_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    delivery_state_province: Mapped[str | None] = mapped_column(String(100), nullable=True)
    delivery_zip_postal_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    delivery_latitude: Mapped[str | None] = mapped_column(String(50), nullable=True)
    delivery_longitude: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # --- Description Information ---
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # --- Misc ---
    customer_no: Mapped[str | None] = mapped_column(String(100), nullable=True)
    excise_duty: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    pending: Mapped[str | None] = mapped_column(String(100), nullable=True)
    sales_person_email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    sales_commission: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)

    # --- Links to CRM Entities ---
    customer_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_customers.id", ondelete="SET NULL"), nullable=True, index=True
    )
    deal_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_deals.id", ondelete="SET NULL"), nullable=True, index=True
    )
    quote_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_quotes.id", ondelete="SET NULL"), nullable=True, index=True
    )
    contact_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_contacts.id", ondelete="SET NULL"), nullable=True, index=True
    )
    lead_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("crm_leads.id", ondelete="SET NULL"), nullable=True, index=True
    )

    # --- Financial Totals ---
    subtotal: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    discount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    tax_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    total_amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)

    # --- Ownership / Auditing ---
    owner_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )

    # --- Relationships ---
    owner = relationship("User", foreign_keys=[owner_id], lazy="joined")
    customer = relationship("Customer", foreign_keys=[customer_id], lazy="joined")
    deal = relationship("Deal", foreign_keys=[deal_id], lazy="joined")
    quote = relationship("Quote", foreign_keys=[quote_id], lazy="joined")
    contact = relationship("Contact", foreign_keys=[contact_id], lazy="joined")
    lead = relationship("Lead", foreign_keys=[lead_id], lazy="joined")
    order_items = relationship(
        "SalesOrderItem", back_populates="sales_order", cascade="all, delete-orphan", lazy="selectin"
    )


class SalesOrderItem(Base, TimestampMixin):
    """A single ordered item row belonging to a Sales Order (Ordered Items grid in Zoho CRM)."""

    __tablename__ = "crm_sales_order_items"
    __table_args__ = (Index("ix_crm_sales_order_items_order", "sales_order_id"),)

    id: Mapped[uuid.UUID] = uuid_pk()
    sales_order_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("crm_sales_orders.id", ondelete="CASCADE"), nullable=False, index=True
    )

    serial_no: Mapped[int | None] = mapped_column(nullable=True)
    product_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    hsn_code: Mapped[str | None] = mapped_column(String(50), nullable=True)
    make: Mapped[str | None] = mapped_column(String(100), nullable=True)
    size: Mapped[str | None] = mapped_column(String(50), nullable=True)
    grade: Mapped[str | None] = mapped_column(String(50), nullable=True)
    qty: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    unit: Mapped[str | None] = mapped_column(String(20), nullable=True)
    qty_tolerance: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    list_price: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    amount: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)

    # --- Relationship ---
    sales_order = relationship("SalesOrder", back_populates="order_items")