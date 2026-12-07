# ADR 8: Shared database for multiple organisations

Status: accepted

## Context
PolicyDesk is used by multiple organisations. Each organisation must access only its own data. We need a simple and cost-effective database design.

## Options
1. Separate database for each organisation.
2. One shared database for all organisations.
3. Separate database server for each organisation.

## Decision
Use one shared database with organisation-level access control. Every record must be linked to an organisation ID. Users can access only the data they are authorised to view.

## Consequences
- Easy to manage one database.
- Lower infrastructure cost.
- Easier to maintain and update.
- Incorrect access-control rules may expose another organisation's data.
- Access-control tests are important.

## Revisit
Revisit this decision when organisations require separate infrastructure, stronger data isolation, or different database configurations.


## Review Challenge

Objection: If all organisations use one shared database, one organisation may access another organisation's data.

Response: Every record is linked to an organisation ID. The backend checks organisation-level permissions before showing data. Automated access-control tests help prevent unauthorised access.