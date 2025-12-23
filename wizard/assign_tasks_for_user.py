from odoo import models, fields
from odoo.exceptions import ValidationError


class AssignTaskUser(models.TransientModel):
    _name = 'assign.tasks.user'
    _description = 'Assign Tasks to User'

    tasks_id = fields.Many2many('todo', string="Tasks")
    partner_id = fields.Many2one('res.partner', string="Assign to User")

    def assign_tasks(self):
        for task in self.tasks_id:
            if task.state == 'completed':
                raise ValidationError(f'{task.task_name}: already completed')
        if self.partner_id:
            self.tasks_id.write({'assign_to': self.partner_id.id})
