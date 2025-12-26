from odoo import models, fields,api


class TotalCalification(models.Model):
    _inherit = 'school.student'
    _description = 'Total Califications for Student'

    calification_ids = fields.One2many(
        comodel_name='school.calification',
        inverse_name='student_id',
        string='Califications',
        
    )
    total_calification = fields.Float(string='Total Calification', compute='_compute_total_calification')

    @api.depends('calification_ids.calification')
    def _compute_total_calification(self):
        for student in self:
            califications = student.calification_ids.mapped('calification')
            if califications:
                student.total_calification = sum(califications) / len(califications)
            else:
                student.total_calification = 0.0
