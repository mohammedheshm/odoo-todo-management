from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError


class TodoTasks(models.Model):
    _name = 'todo'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Task'

    ref = fields.Char(default='New', readonly=1)
    task_name = fields.Char(required=1, translate=True)
    description = fields.Char()
    estimated_time = fields.Float(string="Estimated Time (hours)")
    total_time = fields.Float(string="Total Time (hours)", compute="_compute_total_time", store=True)
    is_late = fields.Boolean(string="Is Late?", default=False)
    assign_to = fields.Many2one('res.partner')
    due_date = fields.Date()
    state = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('closed', 'Closed'),
    ], default='new', required=1)

    lines_ids = fields.One2many('todo.task.line', 'tasks_id')
    active = fields.Boolean(default=True)

    @api.constrains('due_date')
    def _check_due_date(self):
        for rec in self:
            if rec.due_date and rec.due_date < fields.Date.context_today(rec):
                raise ValidationError("Due Date cannot be set in the past.")

    def action_set_new(self):
        for rec in self:
            rec.state = 'new'

    def action_set_in_progress(self):
        for rec in self:
            rec.state = 'in_progress'

    def action_set_done(self):
        for rec in self:
            rec.state = 'completed'

    @api.depends('lines_ids.spent_time')
    def _compute_total_time(self):
        for rec in self:
            rec.total_time = sum(rec.lines_ids.mapped('spent_time'))

    @api.constrains('total_time', 'estimated_time')
    def _check_total_vs_estimated(self):
        for rec in self:
            if rec.estimated_time and rec.total_time > rec.estimated_time:
                raise ValidationError(
                    f"⚠️ Total time ({rec.total_time}h) exceeds the estimated time ({rec.estimated_time}h)!"
                )

    def action_closed(self):
        for rec in self:
            print("inside closed action")
            rec.state = 'closed'

    def cron_check_late_tasks(self):
        print("Inside Automated Action")
        today = fields.Date.today()
        tasks = self.search([('state', '!=', 'closed')])
        for task in tasks:
            if task.due_date and task.due_date < today:
                task.is_late = True
            else:
                task.is_late = False

    @api.model
    def create(self, vals):
        res = super(TodoTasks, self).create(vals)
        if res.ref == 'New':
            res.ref = self.env['ir.sequence'].next_by_code('todo_seq')
        return res

    def action_open_assign_task_wizard(self):
        action = self.env['ir.actions.actions']._for_xml_id('todo_magnement.assign_task_wizard_action')
        action['context'] = {'default_tasks_id': [(6, 0, self.ids)]}
        return action

    def write(self, vals):
        for rec in self:
            # if rec.state in ['completed', 'closed']:
            if rec.state == 'completed' or rec.state == 'closed':
                raise ValidationError('You cannot modify completed or closed tasks!')
        return super(TodoTasks, self).write(vals)


class TasksLine(models.Model):
    _name = 'todo.task.line'
    _description = 'Task Timesheet Line'

    tasks_id = fields.Many2one('todo')
    date = fields.Date()
    description = fields.Char(string="Description")
    spent_time = fields.Float(string="Spent Time (hours)")
