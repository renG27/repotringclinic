from odoo import models, fields, tools

class ReportFinancialView(models.Model):
    _name = 'report.financial.view'
    _description = 'Analisa Pendapatan & Produk'
    _auto = False
    _rec_name = 'product_id'

    date = fields.Date(string="Tanggal")
    product_id = fields.Many2one('clinic.product', string="Produk/Layanan")
    product_type = fields.Selection([('product', 'Obat'), ('service', 'Jasa')], string="Tipe")
    qty = fields.Float(string="Terjual")
    total_amount = fields.Float(string="Total Omzet")

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW report_financial_view AS (
                SELECT
                    min(mpl.id) as id,
                    date(mv.date_visit) as date,
                    mpl.product_id,
                    cp.type as product_type,
                    sum(mpl.qty) as qty,
                    sum(mpl.subtotal) as total_amount
                FROM
                    medical_prescription_line mpl
                    JOIN medical_visit mv ON mpl.visit_id = mv.id
                    JOIN clinic_product cp ON mpl.product_id = cp.id
                WHERE
                    mv.state = 'done'
                GROUP BY
                    date(mv.date_visit), mpl.product_id, cp.type
            )
        """)