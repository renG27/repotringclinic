from odoo import models, fields, tools

class ReportSatusehatView(models.Model):
    _name = 'report.satusehat.view'
    _description = 'Analisa Kepatuhan SatuSehat'
    _auto = False
    _rec_name = 'resource_type'

    date = fields.Date(string="Tanggal Kirim")
    resource_type = fields.Selection([
        ('Encounter', 'Encounter'), ('Condition', 'Diagnosa'),
        ('Immunization', 'Vaksin'), ('Observation', 'TTV'), ('Procedure', 'Tindakan'), ('MedicationRequest', 'Resep')
    ], string="Tipe Data")
    state = fields.Selection([('success', 'Sukses'), ('failed', 'Gagal'), ('draft', 'Pending')], string="Status")
    count = fields.Integer(string="Jumlah Data")

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW report_satusehat_view AS (
                SELECT
                    row_number() OVER () as id,
                    date(create_date) as date,
                    resource_type,
                    state,
                    count(*) as count
                FROM
                    satusehat_outbox
                GROUP BY
                    date(create_date), resource_type, state
            )
        """)