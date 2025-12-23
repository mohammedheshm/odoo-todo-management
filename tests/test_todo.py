import json

from odoo.tests.common import HttpCase


class TestTodo(HttpCase):

    def setUp(self):
        super().setUp()
        self.todo_01_test = self.env['todo'].create({
            "task_name": "Task name one",
            "description": "Description one",
            "estimated_time": 5.3,
            "is_late": False,
        })

    def test_01_todo_values(self):
        self.assertRecordValues(self.todo_01_test, [{
            "task_name": "Task name one",
            "description": "Description one",
            "estimated_time": 5.3,
            "is_late": False,
        }])

    def test_get_task(self):
        tasks = self.env['todo'].sudo().create({
            "task_name": "Test Task",
            "description": "Task for API test",
            "estimated_time": 2.0,
            "total_time": 0.0,
            "is_late": False, })

        response = self.url_open(f'/api/tasks/{tasks.id}')
        data = json.loads(response.text)

        self.assertEqual(data['id'], tasks.id)
        self.assertEqual(data['task_name'], "Test Task")
        self.assertEqual(data['description'], "Task for API test")
        self.assertEqual(data['estimated_time'], 2.0)
        self.assertEqual(data['total_time'], 0.0)
        self.assertFalse(data['is_late'])

    def test_create_task(self):
        task_data = {
            "task_name": "New Task via POST",
            "description": "Description via POST",
            "estimated_time": 2.5,
            "total_time": 1.0,
            "is_late": False,
        }
        task_json = json.dumps(task_data)

        response = self.url_open('/api/tasks/', task_json, headers={'Content-Type': 'application/json'}, )
        data = json.loads(response.text)

        self.assertEqual(data['task_name'], "New Task via POST")
        self.assertTrue('id' in data)
        self.assertTrue('message' in data)

        created_task = self.env['todo'].browse(data['id'])
        self.assertTrue(created_task.exists())

    def test_update_task(self):
        task = self.env['todo'].sudo().create({
            "task_name": "New Task via POST",
            "description": "Description via POST",
            "estimated_time": 2.5,
            "total_time": 1.0,
            "is_late": False,
        })

        updated_task = {
            "task_name": "Updated Task Name",
            "description": "Updated Description",
            "estimated_time": 3.5,
            "total_time": 1.0,
            "is_late": True,
        }

        updated_task_json = json.dumps(updated_task)

        response = self.url_open(
            f'/api/tasks/{task.id}', updated_task_json, headers={'Content-Type': 'application/json'},
        )
        print(response.content)
        data = json.loads(response.text)

        self.assertEqual(data['task_name'], "Updated Task Name")
        self.assertEqual(data['message'], "Property has been updated successfully")
        self.assertEqual(data['id'], task.id)

        task.refresh()
        self.assertEqual(task.task_name, "Updated Task Name")
        self.assertEqual(task.description, "Updated Description")
        self.assertEqual(task.estimated_time, 3.5)
        self.assertEqual(task.total_time, 1.0)
        self.assertTrue(task.is_late)

    def test_delete_task(self):
        task = self.env['todo'].sudo().create({
            "task_name": "Task to Delete",
            "description": "This task will be deleted",
            "estimated_time": 2.0,
            "total_time": 0.0,
            "is_late": False,
        })

        response = self.url_open(
            f'/api/tasks/{task.id}?_method=DELETE',
            headers={'Content-Type': 'application/json'}
        )

        data = json.loads(response.content.decode('utf-8'))

        self.assertEqual(data['message'], "Property has been deleted successfully")
        self.assertFalse(self.env['todo'].browse(task.id).exists())
