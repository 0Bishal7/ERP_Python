# """Idempotent bootstrap. Safe to run on every deploy:

#     python -m app.scripts.seed

# * syncs the permission table with app/shared/rbac/registry.py
# * creates starter departments and roles (existing roles are never overwritten)
# * creates the first admin from FIRST_ADMIN_EMAIL / FIRST_ADMIN_PASSWORD if no admin exists
# """
# import asyncio

# from sqlalchemy import select
# from sqlalchemy.ext.asyncio import AsyncSession

# from app.core.config import get_settings
# from app.core.database import SessionLocal
# from app.core.security import hash_password, password_problems
# from app.core.utils import utcnow
# from app.shared.rbac.defaults import DEFAULT_DEPARTMENTS, DEFAULT_ROLES
# from app.shared.rbac.models import Permission, Role
# from app.shared.rbac.registry import PERMISSIONS, module_of
# from app.shared.users.models import Department, User


# # --- Deal Permissions (add these codes to app/shared/rbac/registry.py too) ---
# DEAL_PERMISSIONS = {
#     "crm.deal.view": "View deals",
#     "crm.deal.create": "Create deals",
#     "crm.deal.update": "Update deals",
#     "crm.deal.delete": "Delete deals",
#     "crm.deal.assign": "Assign deals to other users",
# }

# # --- Customer Permissions ---
# CUSTOMER_PERMISSIONS = {
#     "crm.customer.view": "View customers",
#     "crm.customer.create": "Create customers",
#     "crm.customer.update": "Update customers",
#     "crm.customer.delete": "Delete customers",
#     "crm.customer.assign": "Assign customers to other users",
# }

# # --- Quote Permissions ---
# QUOTE_PERMISSIONS = {
#     "crm.quote.view": "View quotes",
#     "crm.quote.create": "Create quotes",
#     "crm.quote.update": "Update quotes",
#     "crm.quote.delete": "Delete quotes",
#     "crm.quote.assign": "Assign quotes to other users",
# }


# async def seed_all(
#     db: AsyncSession,
#     admin_email: str | None = None,
#     admin_password: str | None = None,
#     admin_name: str = "System Admin",
# ) -> None:
#     # 1) permissions
#     existing = {p.code: p for p in (await db.scalars(select(Permission))).all()}
#     all_permissions = {
#         **PERMISSIONS,
#         **DEAL_PERMISSIONS,
#         **CUSTOMER_PERMISSIONS,
#         **QUOTE_PERMISSIONS,
#     }
#     for code, description in all_permissions.items():
#         if code in existing:
#             existing[code].description = description
#         else:
#             db.add(Permission(code=code, module=module_of(code), description=description))
#     await db.flush()
#     perms = {p.code: p for p in (await db.scalars(select(Permission))).all()}

#     # 2) departments
#     have = {d.code for d in (await db.scalars(select(Department))).all()}
#     for name, code in DEFAULT_DEPARTMENTS:
#         if code not in have:
#             db.add(Department(name=name, code=code))

#     # 3) roles (only created, never overwritten, so admin edits survive deploys)
#     role_names = {r.name for r in (await db.scalars(select(Role))).all()}
#     for name, (description, codes) in DEFAULT_ROLES.items():
#         if name not in role_names:
#             db.add(Role(name=name, description=description, is_system=True,
#                         permissions=[perms[c] for c in codes]))

#     # Keep the standard broad sales bundles from granting lead creation implicitly.
#     # Admins grant that action through the dedicated Lead Creator role (or another
#     # explicitly configured role) to the users who should have it.
#     standard_sales_roles = (await db.scalars(
#         select(Role).where(Role.name.in_(["Sales Staff", "Tender Staff"]))
#     )).all()
#     for role in standard_sales_roles:
#         role.permissions = [permission for permission in role.permissions
#                             if permission.code != "crm.lead.create"]

#     # 3b) attach Deal permissions to the standard sales roles (add-only, never revoke)
#     for role in standard_sales_roles:
#         current_codes = {p.code for p in role.permissions}
#         for code in {"crm.deal.view", "crm.deal.create", "crm.deal.update"}:
#             if code not in current_codes:
#                 role.permissions.append(perms[code])

#     # 3c) attach Customer permissions to the standard sales roles (add-only, never revoke)
#     for role in standard_sales_roles:
#         current_codes = {p.code for p in role.permissions}
#         for code in {"crm.customer.view", "crm.customer.create", "crm.customer.update"}:
#             if code not in current_codes:
#                 role.permissions.append(perms[code])

#     # 3d) attach Quote permissions to the standard sales roles (add-only, never revoke)
#     for role in standard_sales_roles:
#         current_codes = {p.code for p in role.permissions}
#         for code in {"crm.quote.view", "crm.quote.create", "crm.quote.update"}:
#             if code not in current_codes:
#                 role.permissions.append(perms[code])

#     # 4) first admin
#     has_admin = await db.scalar(select(User.id).where(User.user_type == "admin").limit(1))
#     if not has_admin:
#         if admin_email and admin_password:
#             settings = get_settings()
#             problems = password_problems(admin_password, settings.min_password_length, admin_email)
#             if problems:
#                 raise SystemExit(f"FIRST_ADMIN_PASSWORD is too weak: {', '.join(problems)}")
#             db.add(User(
#                 email=admin_email.strip().lower(), full_name=admin_name,
#                 password_hash=hash_password(admin_password), user_type="admin",
#                 password_changed_at=utcnow(),
#             ))
#             print(f"Created first admin: {admin_email}")
#         else:
#             print("No admin exists. Set FIRST_ADMIN_EMAIL and FIRST_ADMIN_PASSWORD and run again.")
#     await db.commit()


# async def main() -> None:
#     s = get_settings()
#     async with SessionLocal() as db:
#         await seed_all(db, s.first_admin_email, s.first_admin_password, s.first_admin_name)
#     print("Seed complete.")


# if __name__ == "__main__":
#     asyncio.run(main())

"""Idempotent bootstrap. Safe to run on every deploy:

    python -m app.scripts.seed

* syncs the permission table with app/shared/rbac/registry.py
* creates starter departments and roles (existing roles are never overwritten)
* creates the first admin from FIRST_ADMIN_EMAIL / FIRST_ADMIN_PASSWORD if no admin exists
"""
import asyncio

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.database import SessionLocal
from app.core.security import hash_password, password_problems
from app.core.utils import now_ist
from app.shared.rbac.defaults import DEFAULT_DEPARTMENTS, DEFAULT_ROLES
from app.shared.rbac.models import Permission, Role
from app.shared.rbac.registry import PERMISSIONS, module_of
from app.shared.users.models import Department, User


# --- Deal Permissions (add these codes to app/shared/rbac/registry.py too) ---
DEAL_PERMISSIONS = {
    "crm.deal.view": "View deals",
    "crm.deal.create": "Create deals",
    "crm.deal.update": "Update deals",
    "crm.deal.delete": "Delete deals",
    "crm.deal.assign": "Assign deals to other users",
}

# --- Customer Permissions ---
CUSTOMER_PERMISSIONS = {
    "crm.customer.view": "View customers",
    "crm.customer.create": "Create customers",
    "crm.customer.update": "Update customers",
    "crm.customer.delete": "Delete customers",
    "crm.customer.assign": "Assign customers to other users",
}

# --- Quote Permissions ---
QUOTE_PERMISSIONS = {
    "crm.quote.view": "View quotes",
    "crm.quote.create": "Create quotes",
    "crm.quote.update": "Update quotes",
    "crm.quote.delete": "Delete quotes",
    "crm.quote.assign": "Assign quotes to other users",
}

# --- Sales Order Permissions ---
SALES_ORDER_PERMISSIONS = {
    "crm.sales_order.view": "View sales orders",
    "crm.sales_order.create": "Create sales orders",
    "crm.sales_order.update": "Update sales orders",
    "crm.sales_order.delete": "Delete sales orders",
    "crm.sales_order.assign": "Assign sales orders to other users",
}


async def seed_all(
    db: AsyncSession,
    admin_email: str | None = None,
    admin_password: str | None = None,
    admin_name: str = "System Admin",
) -> None:
    # 1) permissions
    existing = {p.code: p for p in (await db.scalars(select(Permission))).all()}
    all_permissions = {
        **PERMISSIONS,
        **DEAL_PERMISSIONS,
        **CUSTOMER_PERMISSIONS,
        **QUOTE_PERMISSIONS,
        **SALES_ORDER_PERMISSIONS,
    }
    for code, description in all_permissions.items():
        if code in existing:
            existing[code].description = description
        else:
            db.add(Permission(code=code, module=module_of(code), description=description))
    await db.flush()
    perms = {p.code: p for p in (await db.scalars(select(Permission))).all()}

    # 2) departments
    have = {d.code for d in (await db.scalars(select(Department))).all()}
    for name, code in DEFAULT_DEPARTMENTS:
        if code not in have:
            db.add(Department(name=name, code=code))

    # 3) roles (only created, never overwritten, so admin edits survive deploys)
    role_names = {r.name for r in (await db.scalars(select(Role))).all()}
    for name, (description, codes) in DEFAULT_ROLES.items():
        if name not in role_names:
            db.add(Role(name=name, description=description, is_system=True,
                        permissions=[perms[c] for c in codes]))

    # Keep the standard broad sales bundles from granting lead creation implicitly.
    # Admins grant that action through the dedicated Lead Creator role (or another
    # explicitly configured role) to the users who should have it.
    standard_sales_roles = (await db.scalars(
        select(Role).where(Role.name.in_(["Sales Staff", "Tender Staff"]))
    )).all()
    for role in standard_sales_roles:
        role.permissions = [permission for permission in role.permissions
                            if permission.code != "crm.lead.create"]

    # 3b) attach Deal permissions to the standard sales roles (add-only, never revoke)
    for role in standard_sales_roles:
        current_codes = {p.code for p in role.permissions}
        for code in {"crm.deal.view", "crm.deal.create", "crm.deal.update"}:
            if code not in current_codes:
                role.permissions.append(perms[code])

    # 3c) attach Customer permissions to the standard sales roles (add-only, never revoke)
    for role in standard_sales_roles:
        current_codes = {p.code for p in role.permissions}
        for code in {"crm.customer.view", "crm.customer.create", "crm.customer.update"}:
            if code not in current_codes:
                role.permissions.append(perms[code])

    # 3d) attach Quote permissions to the standard sales roles (add-only, never revoke)
    for role in standard_sales_roles:
        current_codes = {p.code for p in role.permissions}
        for code in {"crm.quote.view", "crm.quote.create", "crm.quote.update"}:
            if code not in current_codes:
                role.permissions.append(perms[code])

    # 3e) attach Sales Order permissions to the standard sales roles (add-only, never revoke)
    for role in standard_sales_roles:
        current_codes = {p.code for p in role.permissions}
        for code in {"crm.sales_order.view", "crm.sales_order.create", "crm.sales_order.update"}:
            if code not in current_codes:
                role.permissions.append(perms[code])

    # 4) first admin
    has_admin = await db.scalar(select(User.id).where(User.user_type == "admin").limit(1))
    if not has_admin:
        if admin_email and admin_password:
            settings = get_settings()
            problems = password_problems(admin_password, settings.min_password_length, admin_email)
            if problems:
                raise SystemExit(f"FIRST_ADMIN_PASSWORD is too weak: {', '.join(problems)}")
            db.add(User(
                email=admin_email.strip().lower(), full_name=admin_name,
                password_hash=hash_password(admin_password), user_type="admin",
                password_changed_at=now_ist(),
            ))
            print(f"Created first admin: {admin_email}")
        else:
            print("No admin exists. Set FIRST_ADMIN_EMAIL and FIRST_ADMIN_PASSWORD and run again.")
    await db.commit()


async def main() -> None:
    s = get_settings()
    async with SessionLocal() as db:
        await seed_all(db, s.first_admin_email, s.first_admin_password, s.first_admin_name)
    print("Seed complete.")


if __name__ == "__main__":
    asyncio.run(main())
