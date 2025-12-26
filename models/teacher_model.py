from odoo import models, fields

class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher information'

    name = fields.Char(string='Name', required=True)
    subject_ids = fields.Many2many(
        required=False,
        comodel_name='school.study_subject',
        string='Subjects Taught'
    )
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    title = fields.Char(string='Title')