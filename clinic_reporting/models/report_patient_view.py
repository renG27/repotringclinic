from odoo import models, fields, tools

class ReportPatientView(models.Model):
    _name = 'report.patient.view'
    _description = 'Analisa Kunjungan Pasien'
    _auto = False 
    _rec_name = 'date'

    date = fields.Date(string="Tanggal Kunjungan")
    doctor_id = fields.Many2one('res.users', string="Dokter")
    patient_gender = fields.Selection([('male', 'Laki-laki'), ('female', 'Perempuan')], string="Gender")
    patient_age_year = fields.Integer(string="Usia (Tahun)")
    diagnosis_id = fields.Many2one('medical.diagnosis', string="Diagnosa Utama")
    visit_count = fields.Integer(string="Jumlah Kunjungan")

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW report_patient_view AS (
                SELECT
                    row_number() OVER () as id, -- Generate ID unik
                    date(mv.date_visit) as date,
                    mv.doctor_id,
                    mp.gender as patient_gender,
                    mp.age_year as patient_age_year,
                    mv.diagnosis_id,
                    count(*) as visit_count
                FROM
                    medical_visit mv
                    JOIN medical_patient mp ON mv.patient_id = mp.id
                WHERE
                    mv.state = 'done'
                GROUP BY
                    date(mv.date_visit), mv.doctor_id, mp.gender, mp.age_year, mv.diagnosis_id
            )
        """)