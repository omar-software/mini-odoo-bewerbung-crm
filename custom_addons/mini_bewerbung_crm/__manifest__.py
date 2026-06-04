{
    "name": "Mini Bewerbung CRM",
    "version": "1.0.0",
    "summary": "Ein kleines Odoo CRM Modul für Bewerbungen und Leads",
    "description": """
Mini Bewerbung CRM

Dieses Modul verwaltet einfache Bewerbungen und CRM-Leads.
Es zeigt Grundlagen von Odoo Development mit Python Models,
XML Views, Menüs, Security und Demo-Daten.
    """,
    "author": "Omar Software",
    "category": "Sales/CRM",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/bewerbung_lead_views.xml",
        "data/bewerbung_demo.xml",
    ],
    "installable": True,
    "application": True,
    "license": "Other proprietary",
}