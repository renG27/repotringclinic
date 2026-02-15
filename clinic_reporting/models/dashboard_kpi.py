from odoo import models, fields, api
from datetime import date, timedelta

class ClinicDashboardKPI(models.TransientModel):
    _name = 'clinic.dashboard.kpi'
    _description = 'Kartu Indikator Kinerja Utama'

    name = fields.Char(default="Executive Summary")

    # --- KPI 1: PASIEN ---
    total_patient_today = fields.Integer(compute='_compute_kpi', string="Pasien Hari Ini")
    total_patient_month = fields.Integer(compute='_compute_kpi', string="Pasien Bulan Ini")
    
    # --- KPI 2: ANTRIAN ---
    current_queue = fields.Integer(compute='_compute_kpi', string="Antrian Menunggu")
    
    # --- KPI 3: KEUANGAN ---
    revenue_today = fields.Float(compute='_compute_kpi', string="Omzet Hari Ini")
    
    # --- KPI 4: COMPLIANCE ---
    satusehat_score = fields.Float(compute='_compute_kpi', string="SatuSehat Success Rate")

    def _compute_kpi(self):
        today = date.today()
        first_day = today.replace(day=1)
        next_day = today + timedelta(days=1)

        for rec in self:
            # 1. Pasien (Count Visit Done/In Progress)
            rec.total_patient_today = self.env['medical.visit'].search_count([
                ('date_visit', '>=', today), ('date_visit', '<', next_day)
            ])
            rec.total_patient_month = self.env['medical.visit'].search_count([
                ('date_visit', '>=', first_day)
            ])

            # 2. Antrian (Count Draft/Called)
            rec.current_queue = self.env['clinic.queue'].search_count([
                ('state', 'in', ['draft', 'called'])
            ])

            # 3. Revenue (Sum Prescription Lines)
            # Asumsi: medical.prescription.line memiliki field 'subtotal'
            lines = self.env['medical.prescription.line'].search([
                ('visit_id.date_visit', '>=', today),
                ('visit_id.date_visit', '<', next_day),
                ('visit_id.state', '=', 'done') # Hanya yang sudah selesai
            ])
            rec.revenue_today = sum(line.subtotal for line in lines)

            # 4. SatuSehat Score (Success / Total * 100)
            outbox_domain = [('create_date', '>=', first_day)]
            total_outbox = self.env['satusehat.outbox'].search_count(outbox_domain)
            success_outbox = self.env['satusehat.outbox'].search_count(outbox_domain + [('state', '=', 'success')])
            
            rec.satusehat_score = (success_outbox / total_outbox * 100) if total_outbox > 0 else 0.0

    def action_refresh(self):
        """Tombol refresh manual"""
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }