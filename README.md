# Mini Odoo Bewerbung CRM

A small Odoo Community portfolio project for managing job applications and CRM leads.

## Project Goal

This project demonstrates basic Odoo / ERP development skills for a Junior Developer role in the area of Odoo Development or ERP Consulting.

The module includes a custom Odoo model, XML list and form views, a menu entry, a simple status workflow, demo data, PostgreSQL verification, migration documentation and an XML-RPC API example.

## Tech Stack

- Odoo Community 18
- Python
- XML Views
- PostgreSQL
- Docker
- Docker Compose
- Odoo ORM
- XML-RPC API
- Demo Data
- ERP / CRM Workflow

## Features

- Custom Odoo module: mini_bewerbung_crm
- Model for applications and CRM leads
- List view and form view
- Odoo menu integration
- Basic status workflow with action buttons
- Demo records for testing
- PostgreSQL database verification
- CSV migration example
- XML-RPC script for external lead creation
- OWL / JavaScript notes for future improvements

## ERP Scenario

The module simulates a small CRM process for applications or business leads.

Possible statuses:

- New
- In Progress
- Interview
- Offer
- Accepted
- Rejected

## Project Structure

mini-odoo-bewerbung-crm
- custom_addons
  - mini_bewerbung_crm
    - models
      - __init__.py
      - bewerbung_lead.py
    - views
      - bewerbung_lead_views.xml
    - security
      - ir.model.access.csv
    - data
      - bewerbung_demo.xml
    - __init__.py
    - __manifest__.py
- docs
  - API.md
  - MIGRATION.md
  - OWL_NOTES.md
- scripts
  - migration_sample.csv
  - xmlrpc_create_lead.py
- docker-compose.yml
- README.md
- LICENSE
- .gitignore

## Run Project

Start Odoo and PostgreSQL:

docker compose up -d

Open Odoo in the browser:

http://localhost:8069

Create a database, for example:

Database Name: odoo_bewerbung
Email: admin@example.com
Password: admin

Then install the module from the Odoo Apps menu:

Mini Bewerbung CRM

## Database

The project uses PostgreSQL as the database backend through the Odoo Docker setup.

The custom Odoo model:

bewerbung.lead

is stored by Odoo ORM in the PostgreSQL table:

bewerbung_lead

Example SQL check inside the PostgreSQL Docker container:

docker compose exec db psql -U odoo -d odoo_bewerbung

Inside PostgreSQL:

\dt *bewerbung*

Result:

public | bewerbung_lead | table | odoo

Example query:

SELECT id, name, email, company, position, status
FROM bewerbung_lead;

This confirms that records created through the Odoo UI and the XML-RPC API are stored in PostgreSQL.

## XML-RPC API Example

The project includes a simple Python XML-RPC script:

scripts/xmlrpc_create_lead.py

It creates a new Bewerbung / Lead record from outside the Odoo UI.

Run the script inside the Odoo Docker container:

docker compose cp scripts\xmlrpc_create_lead.py odoo:/tmp/xmlrpc_create_lead.py
docker compose exec odoo python3 /tmp/xmlrpc_create_lead.py

Expected result:

Neuer Lead wurde erstellt. ID: 4

## Data Migration

The project includes a small CSV example for migration documentation:

scripts/migration_sample.csv

The migration idea is documented in:

docs/MIGRATION.md

## OWL / JavaScript Notes

The current version focuses on backend Odoo development with Python models and XML views.

OWL / JavaScript is documented as a future improvement in:

docs/OWL_NOTES.md

A possible future feature could be a small dashboard widget showing lead statistics.

## Learning Goals

This project was created to practice:

- Odoo module development
- Python models with Odoo ORM
- XML views
- PostgreSQL usage through Odoo
- ERP / CRM workflows
- Data migration basics
- API integration with XML-RPC
- Technical documentation

## Portfolio Relevance

This project is suitable for Junior Developer applications in areas such as:

- Odoo Development
- ERP Consulting
- CRM Systems
- Python Backend Development
- Business Software Development

## License

All Rights Reserved.

This project is published for portfolio and demonstration purposes only.

Copying, modifying, redistributing or using the source code without permission is not allowed.
