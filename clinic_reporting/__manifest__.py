{
    'name': 'Clinic Reporting & Dashboard',
    'version': '1.0',
    'category': 'Medical',
    'summary': 'Executive Dashboard, KPI, and Business Intelligence',
    'description': """
        Module ini menyatukan data dari Operasional, Medis, Logistik, dan SatuSehat
        menjadi Insight Bisnis bagi Owner.
        Fitur:
        - Dashboard KPI Realtime (Pasien, Omzet, Antrian)
        - Analisa SQL View (Pasien, Keuangan, Compliance)
        - Laporan PDF (Harian & Kinerja Dokter)
        - Email Otomatis
    """,
    'author': 'MH',
    'depends': [
        'base', 
        'web', 
        'clinic_core', 
        'clinic_queue', 
        'clinic_ops', 
        'clinic_medical', 
        'clinic_satusehat_integration'
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/dashboard_main_view.xml',
        'views/report_patient_views.xml',
        'views/report_financial_views.xml',
        'views/report_satusehat_views.xml',
        'views/menu_items.xml',
        'report/report_actions.xml',
        'report/daily_recap_template.xml',
        'report/doctor_performance_template.xml',
        'data/mail_schedule_data.xml',
    ],
    'installable': True,
    'application': True,
}