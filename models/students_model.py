from odoo import models, fields


class Student(models.Model):
    _name = 'school.student'
    _description = 'Student information'

    cedula = fields.Char(string='Cedula', required=True)
    name = fields.Char(string='Name', required=True)
    age = fields.Integer(string='Age')
    grade = fields.Selection(
        selection=[
        ('First grade', '1° Grado'),
        ('Second grade', '2° Grado'),
        ('Third grade', '3° Grado'),
        ('Fourth grade', '4° Grado'),
        ('Fifth grade', '5° Grado'),
        ('Sixth grade', '6° Grado'),
        ('Seventh grade', '1° Año'),
        ('Eighth grade', '2° Año'),
        ('Ninth grade', '3° Año'),
        ('Tenth grade', '4° Año'),
        ('Eleventh grade', '5° Año')
    ],
    string="Grade",
    default='First grade'
    )
    address = fields.Text(string='Address')
    phone = fields.Char(string='Phone')