from odoo import models, fields

class Calification(models.Model):
    _name = 'school.calification'
    _description = 'Calification information'

    student_id = fields.Many2one(
        comodel_name='school.student',
        string='Student',
        required=True,
        ondelete='cascade'
    )
    subject_id = fields.Many2one(
        comodel_name='school.study_subject',
        string='Subject',
        required=True,
        ondelete='cascade'
    )
    calification = fields.Float(string='Calification', required=True)
    date = fields.Date(string='Date', default=fields.Date.context_today)