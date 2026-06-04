from odoo import models, fields


class BewerbungLead(models.Model):
    _name = "bewerbung.lead"
    _description = "Bewerbung oder CRM Lead"
    _order = "create_date desc"

    # Grunddaten der Bewerbung oder des Leads
    name = fields.Char(string="Name", required=True)
    email = fields.Char(string="E-Mail")
    phone = fields.Char(string="Telefon")
    company = fields.Char(string="Firma")
    position = fields.Char(string="Position")

    # Datum der Bewerbung
    application_date = fields.Date(
        string="Bewerbungsdatum",
        default=fields.Date.today
    )

    # Einfacher Status-Workflow
    status = fields.Selection(
        [
            ("new", "Neu"),
            ("in_progress", "In Bearbeitung"),
            ("interview", "Interview"),
            ("offer", "Angebot"),
            ("accepted", "Angenommen"),
            ("rejected", "Abgelehnt"),
        ],
        string="Status",
        default="new",
        required=True
    )

    # Freitext für Notizen
    notes = fields.Text(string="Notizen")

    def action_set_in_progress(self):
        # Status auf "In Bearbeitung" setzen
        self.status = "in_progress"

    def action_set_interview(self):
        # Status auf "Interview" setzen
        self.status = "interview"

    def action_set_offer(self):
        # Status auf "Angebot" setzen
        self.status = "offer"

    def action_set_accepted(self):
        # Status auf "Angenommen" setzen
        self.status = "accepted"

    def action_set_rejected(self):
        # Status auf "Abgelehnt" setzen
        self.status = "rejected"