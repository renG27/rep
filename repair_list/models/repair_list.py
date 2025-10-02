# repair_list/models/repair_list.py

from odoo import models, fields, api

class RepairList(models.Model):
    _name = 'repair.list'
    _description = 'Repair List Template'

    name = fields.Char(string='Template Name', required=True)
    line_ids = fields.One2many('repair.list.line', 'repair_list_id', string='Repair Lines')

    # --- PERUBAHAN 1: Tambah field di sini ---
    project_identifier = fields.Char(
        string='Project Name/Ref',
        help="Isi nama proyek di sini untuk menerapkannya ke semua baris di bawah secara otomatis."
    )

    # --- PERUBAHAN 2: Tambah fungsi onchange ---
    @api.onchange('project_identifier')
    def _onchange_project_identifier(self):
        # Fungsi ini akan berjalan setiap kali Anda mengubah field 'Project Name/Ref'
        if self.project_identifier:
            # Loop melalui semua baris yang SUDAH ADA dan update nilainya
            for line in self.line_ids:
                line.project_identifier = self.project_identifier
        
        # Mengembalikan domain warning (opsional, tapi best practice)
        return {'warning': {
            'title': "Peringatan",
            'message': "Perubahan ini hanya berlaku untuk baris yang sudah ada. Baris baru akan otomatis mengikuti."
        }}

    @api.model
    def create(self, vals):
        record = super(RepairList, self).create(vals)
        # Panggil method untuk membuat produk setelah record utama dibuat
        record.line_ids._create_or_find_product()
        return record

    def write(self, vals):
        res = super(RepairList, self).write(vals)
        # Panggil method jika ada perubahan pada baris-barisnya
        if 'line_ids' in vals:
            self.line_ids._create_or_find_product()
        return res