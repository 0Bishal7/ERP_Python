# import uuid

# from sqlalchemy import ForeignKey, Index, String, Text, Uuid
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
