\# API Documentation



This document describes a simple XML-RPC API example for the Mini Odoo Bewerbung CRM module.



\## Goal



The goal is to show how an external Python script can connect to Odoo and create a new Bewerbung / Lead record.



This demonstrates basic ERP integration knowledge.



\## Technology



\* Odoo External API

\* XML-RPC

\* Python

\* Custom Odoo Model: `bewerbung.lead`



\## Local Odoo Connection



Default local URL:



```text

http://localhost:8069

```



Example database:



```text

odoo\_bewerbung

```



Example user:



```text

admin@example.com

```



Example password:



```text

admin

```



\## Custom Model



The API script works with the custom model:



```text

bewerbung.lead

```



\## Example Use Case



An external system, website or migration script can create a new lead in Odoo.



Example data:



```text

Name: API Demo Lead

Company: External System GmbH

Position: Odoo Entwickler

Status: New

```



\## Script



The example script is located here:



```text

scripts/xmlrpc\_create\_lead.py

```



\## Important Note



This script is only for local development and portfolio demonstration.

For real projects, credentials should be stored in environment variables and not directly inside the script.



