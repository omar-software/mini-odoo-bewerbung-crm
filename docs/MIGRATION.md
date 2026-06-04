\# Data Migration Documentation



This document describes a simple migration idea for the Mini Odoo Bewerbung CRM module.



\## Goal



The goal is to show how existing application or CRM lead data could be imported into Odoo.



This is a common ERP task when a company moves from Excel, CSV files or another system to Odoo.



\## Example Migration Source



The example source file is:



```text

scripts/migration\_sample.csv

```



\## Example Columns



```text

name,email,phone,company,position,status,notes

```



\## Migration Idea



A simple migration process could work like this:



1\. Read records from a CSV file.

2\. Validate required fields.

3\. Connect to Odoo through XML-RPC.

4\. Create records in the custom model `bewerbung.lead`.

5\. Check imported records inside the Odoo list view.



\## Example Status Mapping



| CSV Status  | Odoo Status    |

| ----------- | -------------- |

| new         | Neu            |

| in\_progress | In Bearbeitung |

| interview   | Interview      |

| offer       | Angebot        |

| accepted    | Angenommen     |

| rejected    | Abgelehnt      |



\## Why This Is Useful



This shows basic understanding of ERP data migration:



\* Data preparation

\* Field mapping

\* Import logic

\* Validation

\* Odoo model integration



\## Future Improvement



A future version could include a Python migration script that reads the CSV file and creates all records automatically in Odoo.



