from odoo import models, fields

class StudySubject(models.Model):
    _name = 'school.study_subject'
    _description = 'Study Subject information'

    name = fields.Char(string='Subject Name', required=True)
    description = fields.Text(string='Description')
    teacher_id = fields.Many2one(
        comodel_name='school.teacher',
        string='Teacher',
        ondelete='set null'
    )